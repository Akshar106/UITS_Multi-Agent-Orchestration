import re
from agents.base_agents import BaseAgent

class NumericMedianAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="NUMERIC_MEDIAN",
            description="""
            Calculates the median (middle value) of a set of numeric values.

            The median represents the central value of a sorted list.
            If the number of values is even, the median is the average
            of the two middle values.

            Use this agent when the user explicitly asks:
            - Median calculation
            - Middle value of a numeric list
            - Central tendency using median

            This agent ONLY calculates the median.

            This agent does NOT:
            - Calculate mean (average)
            - Calculate mode
            - Perform statistical analysis
            - Sort data for display
            - Handle weighted medians

            Example queries:
            - "Median of 1, 3, 5"
            - "Find the median value"
            - "What is the median of these numbers?"
            - "Calculate median"
            - "Middle number of this list"
            - "Median calculation"
            - "Find central value"
            - "Median of numeric values"
            - "Compute median"
            - "Median for this dataset"
            """
        )


    def query(self, query: str) -> str:
        nums = sorted(map(float, re.findall(r"\d+\.?\d*", query)))
        if not nums:
            return "Please provide numbers."
        mid = len(nums) // 2
        return nums[mid] if len(nums) % 2 else (nums[mid - 1] + nums[mid]) / 2

numeric_median_agent = NumericMedianAgent()
