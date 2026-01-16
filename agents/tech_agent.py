from agents.base_rag_agent import BaseRAGAgent

tech_agent = BaseRAGAgent(
    name="TECH",
    data_path="data/tech",
    system_prompt="You are a technical RAG agent."
)
