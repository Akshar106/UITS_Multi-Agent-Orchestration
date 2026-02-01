import re
from agents.base_agents import BaseAgent

class NumericAverageAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="NUMERIC_AVERAGE",
            description="""
            Calculates the arithmetic mean (average)
            of a set of numeric values.

            The arithmetic mean is computed as the
            sum of values divided by the number of values.

            Use this agent when the user explicitly asks:
            - Average of numbers
            - Mean value calculation

            This agent ONLY calculates arithmetic mean.

            This agent does NOT:
            - Calculate median or mode
            - Perform weighted averages
            - Analyze distributions

            Example queries:
            - "Average of 10, 20, 30"
            - "Mean of these numbers"
            - "Calculate numeric average"
            - "What is the average value?"
            - "Find the mean"
            - "Average calculation"
            - "Compute arithmetic mean"
            - "Mean of numeric list"
            - "Find average number"
            - "Calculate mean value"
            """
        )


    def query(self, query: str) -> str:
        nums = list(map(float, re.findall(r"\d+\.?\d*", query)))
        if not nums:
            return "Please provide numbers."
        return f"Average: {sum(nums) / len(nums)}"

numeric_average_agent = NumericAverageAgent()
