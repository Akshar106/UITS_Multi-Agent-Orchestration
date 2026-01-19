from sentence_transformers import SentenceTransformer
import numpy as np

class BaseAgent:
    """
    Common interface for ALL agents (RAG or tool-based)
    """
    is_llm_based = False
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
        self.embedder = SentenceTransformer("all-MiniLM-L6-v2")

        self.desc_embedding = self.embedder.encode(
            [description],
            normalize_embeddings=True
        )
        

    def score(self, query: str) -> float:
        query_emb = self.embedder.encode(
            [query],
            normalize_embeddings=True
        )

        score = np.dot(query_emb, self.desc_embedding.T)[0][0]
        return float(score)


    def query(self, query: str) -> str:
        raise NotImplementedError
