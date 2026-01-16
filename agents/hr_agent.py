from agents.base_rag_agent import BaseRAGAgent

hr_agent = BaseRAGAgent(
    name="HR",
    data_path="data/hr",
    system_prompt="You are an HR RAG agent."
)
