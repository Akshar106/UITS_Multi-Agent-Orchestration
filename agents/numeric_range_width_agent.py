import re
from agents.base_agents import BaseAgent

class NumericRangeWidthAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="NUMERIC_RANGE_WIDTH",
            description="""
            Calculates the numeric range width of a dataset.

            The range width is defined as the difference between
            the maximum and minimum values in a numeric set.

            Use this agent when the user explicitly asks:
            - Range width
            - Difference between maximum and minimum
            - Numeric spread

            This agent ONLY calculates range width.

            This agent does NOT:
            - Calculate variance or standard deviation
            - Analyze distributions
            - Perform statistical modeling

            Example queries:
            - "Range width of 1, 5, 9"
            - "Difference between max and min"
            - "Spread of numbers"
            - "Calculate range"
            - "Numeric range width"
            - "Find value spread"
            - "Range difference"
            - "How wide is this range?"
            - "Calculate numeric spread"
            - "Range width calculation"
            """
        )


    def query(self, query: str) -> str:
        nums = list(map(float, re.findall(r"-?\d+\.?\d*", query)))
        if len(nums) < 2:
            return "At least two numbers required."
        return f"Range width: {max(nums) - min(nums)}"

numeric_range_width_agent = NumericRangeWidthAgent()
