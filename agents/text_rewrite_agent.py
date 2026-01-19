# agents/text_rewrite_agent.py
from agents.base_agents import BaseAgent
from llm_client import call_reallm

class TextRewriteAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="TEXT_REWRITE",
            description="Rewrites text to improve clarity or tone"
        )

    def query(self, query: str) -> str:
        return call_reallm(
            systemPrompt="You rewrite text clearly.",
            prompt=query
        )

text_rewrite_agent = TextRewriteAgent()