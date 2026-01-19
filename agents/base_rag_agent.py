import os
import faiss
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer
from llm_client import call_reallm
from PyPDF2 import PdfReader
from docx import Document
from pptx import Presentation
from agents.base_agents import BaseAgent



class BaseRAGAgent(BaseAgent):
    """
    Proper RAG Agent with:
    - Multi-format loaders
    - Chunking
    - Normalized embeddings
    - Cosine similarity (FAISS IP)
    - Safe scoring (no -inf)
    """
    is_llm_based = True

    def __init__(
        self,
        name: str,
        data_path: str,
        system_prompt: str,
        chunk_size: int = 500,
        chunk_overlap: int = 100,
    ):
        self.name = name
        self.system_prompt = system_prompt
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

        self.embedder = SentenceTransformer("all-MiniLM-L6-v2")

        self.chunks: list[str] = []
        self.index: faiss.Index = None

        self._load_and_chunk_documents(data_path)
        self._build_index()
        

        print(f"[DEBUG] {self.name}: chunks={len(self.chunks)}, vectors={self.index.ntotal}")

    def _read_txt(self, path: str) -> str:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()

    def _read_pdf(self, path: str) -> str:
        reader = PdfReader(path)
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    def _read_docx(self, path: str) -> str:
        doc = Document(path)
        return "\n".join(p.text for p in doc.paragraphs)

    def _read_csv(self, path: str) -> str:
        df = pd.read_csv(path)
        return df.to_string(index=False)

    def _read_xlsx(self, path: str) -> str:
        df = pd.read_excel(path)
        return df.to_string(index=False)

    def _read_pptx(self, path: str) -> str:
        prs = Presentation(path)
        texts = []
        for slide in prs.slides:
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    texts.append(shape.text)
        return "\n".join(texts)

    def _chunk_text(self, text: str) -> list[str]:
        """
        Character-based chunking with overlap.
        """
        chunks = []
        start = 0
        length = len(text)

        while start < length:
            end = start + self.chunk_size
            chunk = text[start:end].strip()

            if len(chunk) >= 30:
                chunks.append(chunk)

            start += self.chunk_size - self.chunk_overlap

        return chunks

    def _load_and_chunk_documents(self, path: str):
        if not os.path.isdir(path):
            raise ValueError(f"Invalid data path: {path}")

        for file in os.listdir(path):
            full_path = os.path.join(path, file)
            text = ""

            try:
                f = file.lower()

                if f.endswith(".txt"):
                    text = self._read_txt(full_path)
                elif f.endswith(".pdf"):
                    text = self._read_pdf(full_path)
                elif f.endswith(".docx"):
                    text = self._read_docx(full_path)
                elif f.endswith(".csv"):
                    text = self._read_csv(full_path)
                elif f.endswith(".xlsx"):
                    text = self._read_xlsx(full_path)
                elif f.endswith(".pptx"):
                    text = self._read_pptx(full_path)
                else:
                    continue

                if text.strip():
                    self.chunks.extend(self._chunk_text(text))

            except Exception as e:
                print(f"[WARN] [{self.name}] Failed to load {file}: {e}")

        if not self.chunks:
            raise ValueError(f"[{self.name}] No valid chunks found in {path}")

    def _build_index(self):
        embeddings = self.embedder.encode(
            self.chunks,
            normalize_embeddings=True
        )

        if np.isnan(embeddings).any():
            raise ValueError(f"[{self.name}] NaN detected in embeddings")

        dim = embeddings.shape[1]
        self.index = faiss.IndexFlatIP(dim)
        self.index.add(embeddings)

    def score(self, query: str, k: int = 5) -> float:
        if self.index.ntotal == 0:
            return 0.0

        k = min(k, self.index.ntotal)  

        query_emb = self.embedder.encode(
            [query],
            normalize_embeddings=True
        )

        scores, _ = self.index.search(query_emb, k)
        scores = scores[np.isfinite(scores)]

        if len(scores) == 0:
            return 0.0

        return float(np.mean(scores))

    def query(self, question: str, k: int = 5) -> str:
        if self.index.ntotal == 0:
            return "I don't know"

        k = min(k, self.index.ntotal)

        query_emb = self.embedder.encode(
            [question],
            normalize_embeddings=True
        )

        _, indices = self.index.search(query_emb, k)

        top_chunks = [
            self.chunks[i]
            for i in indices[0]
            if i >= 0
        ]

        if not top_chunks:
            return "I don't know"

        context = "\n\n".join(top_chunks)

        if len(context.strip()) < 50:
            return "I don't know"

        context = context[:6000]

        user_prompt = f"""Answer the question using ONLY the context below.
    If the answer is not present, say exactly: "I don't know".

    Context:
    {context}

    Question:
    {question}
    """

        response = call_reallm(
            systemPrompt=self.system_prompt,
            prompt=user_prompt
        )

        return response.strip() if response else "I don't know"
