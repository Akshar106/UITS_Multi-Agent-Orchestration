import re
from agents.base_agents import BaseAgent

class StringTruncateAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="STRING_TRUNCATE",
            description="""
            Truncates a string to a specified
            maximum number of characters.

            The output contains only the initial
            portion of the text up to the limit.

            Use this agent when the user explicitly asks:
            - To shorten text to a character limit
            - To cut off text at a specific length

            This agent ONLY truncates text.

            This agent does NOT:
            - Summarize content
            - Rewrite text
            - Add ellipses automatically

            Example queries:
            - "Truncate this text to 50 characters"
            - "Cut this string to 10 chars"
            - "Shorten this text"
            - "Limit text length"
            - "Reduce text size"
            - "Trim this string"
            - "Truncate characters"
            - "Shorten text"
            - "Text truncation"
            - "Cut text length"
            """
        )


    def query(self, query: str) -> str:
        nums = re.findall(r"\d+", query)
        limit = int(nums[0]) if nums else 20
        return query[:limit]

string_truncate_agent = StringTruncateAgent()
