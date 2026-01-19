from agents.base_agents import BaseAgent
from llm_client import call_reallm

class ListExtractorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="LIST_EXTRACTOR",
            description=(
                "Extracts key points or lists from text. "
                "Examples: extract bullet points, list key items"
            )
        )

    def query(self, query: str) -> str:
        return call_reallm(
            systemPrompt="You extract key points as a list.",
            prompt=query
        )

list_extractor_agent = ListExtractorAgent()
