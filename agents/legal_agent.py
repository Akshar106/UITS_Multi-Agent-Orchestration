from agents.base_rag_agent import BaseRAGAgent

legal_agent = BaseRAGAgent(
    name="LEGAL",
    data_path="data/legal",
    system_prompt="You are a legal RAG agent."
)
