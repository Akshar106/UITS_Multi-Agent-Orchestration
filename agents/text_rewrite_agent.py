# agents/text_rewrite_agent.py
from agents.base_agents import BaseAgent
from llm_client import call_reallm

class TextRewriteAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="TEXT_REWRITE",
            description="""
            Rewrites text to improve clarity, readability, or tone.
            Use this agent when the user wants the same meaning
            expressed more clearly or differently.

            This agent rewrites text without summarizing.

            Example queries:
            - "Rewrite this text clearly"
            - "Rephrase this sentence"
            - "Improve the wording"
            - "Make this text sound better"
            - "Rewrite in simple language"
            - "Rewrite professionally"
            - "Rewrite for clarity"
            - "Reword this paragraph"
            """
        )

    def query(self, query: str) -> str:
        return call_reallm(
            systemPrompt="You rewrite text clearly.",
            prompt=query
        )

text_rewrite_agent = TextRewriteAgent()