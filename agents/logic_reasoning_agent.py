from agents.base_agents import BaseAgent
from llm_client import call_reallm

class LogicReasoningAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="LOGIC",
            description=(
                "Solves logical reasoning questions and puzzles. "
                "Examples: logic puzzles, if-then reasoning, deductions"
            )
        )

    def query(self, query: str) -> str:
        return call_reallm(
            systemPrompt="You solve logical reasoning problems step by step.",
            prompt=query
        )

logic_reasoning_agent = LogicReasoningAgent()
