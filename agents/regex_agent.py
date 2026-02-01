from agents.base_agents import BaseAgent
from llm_client import call_reallm

class RegexAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="REGEX",
            description="""
            Explains regular expressions (regex) in simple, easy-to-understand language.
            Use this agent when the user wants help understanding,
            breaking down, or learning a regex pattern.

            This agent explains — it does not execute regex.

            Example queries:
            - "Explain this regular expression"
            - "What does this regex mean?"
            - "Break down this regex step by step"
            - "Help me understand this pattern"
            - "Explain regex symbols"
            - "What does this regex match?"
            - "Simplify this regex explanation"
            - "Explain regex in plain English"
            """
        )

    def query(self, query: str) -> str:
        return call_reallm(
            systemPrompt="You explain regular expressions simply.",
            prompt=query
        )

regex_agent = RegexAgent()
