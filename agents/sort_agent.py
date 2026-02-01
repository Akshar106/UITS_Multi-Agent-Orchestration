import re
from agents.base_agents import BaseAgent

class SortAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="SORT",
            description="""
            Sorts numbers or words in ascending or descending order.
            Use this agent when the user wants ordered lists,
            numeric sorting, or alphabetic sorting.

            This agent does not analyze meaning — only order.

            Example queries:
            - "Sort these numbers"
            - "Arrange numbers in ascending order"
            - "Sort this list alphabetically"
            - "Order these values"
            - "Sort the following words"
            - "Arrange numbers from smallest to largest"
            - "Sort items in order"
            - "Put these in sorted order"
            """
        )

    def query(self, query: str) -> str:
        nums = re.findall(r"-?\d+\.?\d*", query)
        if nums:
            values = sorted(float(n) for n in nums)
            return f"Sorted values: {values}"

        words = re.findall(r"[a-zA-Z]+", query)
        if len(words) > 1:
            return f"Sorted words: {sorted(words)}"

        return "Nothing to sort."

sort_agent = SortAgent()
