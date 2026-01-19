from agents.base_agents import BaseAgent
from llm_client import call_reallm

class RegexAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="REGEX",
            description="Explains regular expressions in simple language"
        )

    def query(self, query: str) -> str:
        return call_reallm(
            systemPrompt="You explain regular expressions simply.",
            prompt=query
        )

regex_agent = RegexAgent()
