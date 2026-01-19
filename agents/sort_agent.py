import re
from agents.base_agents import BaseAgent

class SortAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="SORT",
            description="Sorts numbers or words in ascending or descending order"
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
