from agents.base_agents import BaseAgent
from llm_client import call_reallm

class LogicReasoningAgent(BaseAgent):
    agent_type = "llm"
    is_embedding_based = True
    is_llm_based = True
    routing_priority = 2
    def __init__(self):
        super().__init__(
            name="LOGIC",
            description="""
            Solves logical reasoning questions, puzzles, and deduction problems.
            Use this agent when the user asks for step-by-step reasoning,
            if-then logic, conclusions, or logical problem solving.

            This agent focuses on reasoning, not calculations or factual lookup.

            Example queries:
            - "Solve this logic puzzle"
            - "If A implies B and B implies C, what follows?"
            - "What is the logical conclusion?"
            - "Explain the reasoning step by step"
            - "Solve this reasoning problem"
            - "Deduce the correct answer logically"
            - "Analyze this logical scenario"
            - "What can be inferred from these statements?"
            """
        )

    def query(self, query: str) -> str:
        return call_reallm(
            systemPrompt="You solve logical reasoning problems step by step.",
            prompt=query
        )

logic_reasoning_agent = LogicReasoningAgent()
