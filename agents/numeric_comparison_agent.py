import re
from agents.base_agents import BaseAgent

class NumericComparisonAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="NUMERIC_COMPARISON",
            description="""
            Compares two numeric values and determines
            whether one is greater than, less than,
            or equal to the other.

            Use this agent when the user explicitly asks:
            - Which number is larger
            - Numeric comparison
            - Greater-than / less-than evaluation

            This agent ONLY compares two numbers.

            This agent does NOT:
            - Calculate differences
            - Perform arithmetic operations
            - Handle more than two values

            Example queries:
            - "Which is bigger, 10 or 20?"
            - "Compare 5 and 5"
            - "Which number is greater?"
            - "Compare these two values"
            - "Numeric comparison"
            - "Is 7 greater than 3?"
            - "Check which value is larger"
            - "Compare two numbers"
            - "Greater or smaller?"
            - "Which is larger?"
            """
        )


    def query(self, query: str) -> str:
        nums = list(map(int, re.findall(r"\d+", query)))
        if len(nums) < 2:
            return "Please provide two numbers."
        a, b = nums[0], nums[1]
        if a > b:
            return f"{a} is greater than {b}."
        if a < b:
            return f"{b} is greater than {a}."
        return "Both numbers are equal."

numeric_comparison_agent = NumericComparisonAgent()
