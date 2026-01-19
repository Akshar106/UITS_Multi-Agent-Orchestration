from agents.base_agents import BaseAgent
from llm_client import call_reallm

class LanguageDetectorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="LANGUAGE_DETECTOR",
            description=(
                "Detects the language of a given text. "
                "Examples: what language is this, detect language of sentence"
            )
        )

    def query(self, query: str) -> str:
        return call_reallm(
            systemPrompt="You detect the language of the given text.",
            prompt=query
        )

language_detector_agent = LanguageDetectorAgent()
