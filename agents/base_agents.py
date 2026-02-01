from sentence_transformers import SentenceTransformer
import numpy as np

# GLOBAL embedder (VERY IMPORTANT)
_EMBEDDER = SentenceTransformer("all-MiniLM-L6-v2")

class BaseAgent:
    """
    Common interface for ALL agents (tool, RAG, LLM)
    """
    # tool | rag | llm
    agent_type = "tool"

    # higher = earlier preference (used only within same category)
    routing_priority = 1

    # only llm-based agents require validation
    is_llm_based = False

    # only agents with semantic intent should be embedded
    is_embedding_based = True

    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description

        if self.is_embedding_based:
            self.desc_embedding = _EMBEDDER.encode(
                [description],
                normalize_embeddings=True
            )
        else:
            self.desc_embedding = None

    def score(self, query: str) -> float:
        if not self.is_embedding_based:
            return -1.0

        query_emb = _EMBEDDER.encode(
            [query],
            normalize_embeddings=True
        )

        score = np.dot(query_emb, self.desc_embedding.T)[0][0]
        return float(score)

    def query(self, query: str) -> str:
        raise NotImplementedError
