from agents.base_agents import BaseAgent
import re

class WhitespaceNormalizerAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="WHITESPACE_NORMALIZER",
            description="""
            Normalizes whitespace in a text input
            by collapsing multiple whitespace characters
            into a single space.

            This process removes excess spaces,
            tabs, and line breaks without changing
            the wording.

            Use this agent when the user explicitly asks:
            - To remove extra spaces
            - To normalize whitespace
            - To clean up spacing

            This agent ONLY normalizes whitespace.

            This agent does NOT:
            - Rewrite text
            - Summarize content
            - Change wording or tone

            Example queries:
            - "Remove extra spaces from this text"
            - "Normalize whitespace"
            - "Fix spacing issues"
            - "Clean up spacing"
            - "Remove multiple spaces"
            - "Whitespace cleanup"
            - "Normalize text spacing"
            - "Fix text formatting"
            - "Condense whitespace"
            - "Whitespace normalization"
            """
        )


    def query(self, query: str) -> str:
        return re.sub(r"\s+", " ", query).strip()

whitespace_normalizer_agent = WhitespaceNormalizerAgent()
