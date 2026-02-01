import re
from agents.base_agents import BaseAgent

class PercentageOfTotalAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="PERCENTAGE_OF_TOTAL",
            description="""
            Calculates what percentage a given value represents
            out of a specified total.

            The result expresses contribution or proportion
            as a percentage of the whole.

            Use this agent when the user explicitly asks:
            - What percent one value is of another
            - Contribution percentage
            - Proportion of a total

            This agent ONLY calculates percentage of total.

            This agent does NOT:
            - Compare two values symmetrically
            - Calculate percentage difference
            - Perform financial analysis
            - Handle multiple totals

            Example queries:
            - "What percent is 25 of 200?"
            - "Calculate percentage contribution"
            - "What percentage of the total is this?"
            - "Find percent of total"
            - "Contribution percentage calculation"
            - "What share of the total is this value?"
            - "Percent of whole"
            - "Calculate portion percentage"
            - "Percentage of total value"
            - "How much percent does this represent?"
            """
        )


    def query(self, query: str) -> str:
        nums = list(map(float, re.findall(r"\d+\.?\d*", query)))
        if len(nums) < 2:
            return "Please provide value and total."
        return f"{(nums[0] / nums[1]) * 100:.2f}%"

percentage_of_total_agent = PercentageOfTotalAgent()
