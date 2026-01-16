from agents.base_rag_agent import BaseRAGAgent

finance_agent = BaseRAGAgent(
    name="FINANCE",
    data_path="data/finance",
    system_prompt="You are a finance RAG agent."
)
