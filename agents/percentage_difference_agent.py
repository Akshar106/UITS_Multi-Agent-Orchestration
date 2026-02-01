import re
from agents.base_agents import BaseAgent

class PercentageDifferenceAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="PERCENTAGE_DIFFERENCE",
            description="""
            Calculates the percentage difference between two numeric values.

            Percentage difference measures how far apart two values are
            relative to their average, expressed as a percentage.

            Use this agent when the user explicitly asks:
            - Percentage difference between two numbers
            - How much two values differ in percentage terms
            - Relative difference between values

            This agent ONLY calculates percentage difference.

            This agent does NOT:
            - Calculate percentage increase or decrease
            - Perform financial or statistical analysis
            - Compare more than two values
            - Interpret trends or changes over time

            Example queries:
            - "Percentage difference between 40 and 50"
            - "How much percent difference is there?"
            - "Calculate percentage difference"
            - "Find percentage difference between two values"
            - "What is the percent difference?"
            - "Relative difference in percentage"
            - "Compare values by percentage difference"
            - "Percent difference calculation"
            - "How different are these numbers in percent?"
            - "Percentage difference formula result"
            """
        )


    def query(self, query: str) -> str:
        nums = list(map(float, re.findall(r"\d+\.?\d*", query)))
        if len(nums) < 2:
            return "Please provide two numbers."
        a, b = nums
        diff = abs(a - b) / ((a + b) / 2) * 100
        return f"Percentage difference: {diff:.2f}%"

percentage_difference_agent = PercentageDifferenceAgent()
