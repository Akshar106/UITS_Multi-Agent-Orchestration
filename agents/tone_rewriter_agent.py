from agents.base_agents import BaseAgent
from llm_client import call_reallm

class ToneRewriterAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="TONE_REWRITER",
            description=(
                "Rewrites text to change tone such as polite, professional, or friendly. "
                "Examples: rewrite politely, make this professional"
            )
        )

    def query(self, query: str) -> str:
        return call_reallm(
            systemPrompt="You rewrite text to match the requested tone.",
            prompt=query
        )

tone_rewriter_agent = ToneRewriterAgent()
