from agents.base_agents import BaseAgent
from llm_client import call_reallm

class TextSummarizerAgent(BaseAgent):
    is_llm_based = True  
    is_intent_agent = True

    def __init__(self):
        super().__init__(
            name="TEXT_SUMMARIZER",
            description=(
                "Summarizes long text into a short summary. "
                "Examples: summarize this text, give me a brief summary, "
                "what is this text about"
            )
        )

    def query(self, query: str) -> str:
        return call_reallm(
            systemPrompt=(
                "You summarize text concisely. "
                "The summary must be at least two sentences "
                "and more than twenty words."
            ),
            prompt=query
        )

text_summarizer_agent = TextSummarizerAgent()
