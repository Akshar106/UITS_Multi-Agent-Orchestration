import re
from agents.base_agents import BaseAgent

class StringRepeatAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="STRING_REPEAT",
            description="""
            Repeats a given string a specified
            number of times.

            The repetition produces a new string
            consisting of the original text duplicated
            sequentially.

            Use this agent when the user explicitly asks:
            - To repeat text multiple times
            - String duplication tasks

            This agent ONLY repeats strings.

            This agent does NOT:
            - Modify text content
            - Apply formatting
            - Perform mathematical calculations

            Example queries:
            - "Repeat hello 5 times"
            - "Duplicate this word 3 times"
            - "Repeat this string"
            - "Repeat text multiple times"
            - "String repetition"
            - "Copy this text repeatedly"
            - "Repeat phrase"
            - "Duplicate text"
            - "Repeat string operation"
            - "Multiply this text"
            """
        )


    def query(self, query: str) -> str:
        nums = re.findall(r"\d+", query)
        count = int(nums[0]) if nums else 2
        text = re.sub(r"\d+", "", query).strip()
        return (text + " ") * count

string_repeat_agent = StringRepeatAgent()
