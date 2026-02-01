import re
from agents.base_agents import BaseAgent

class NumericSumAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="NUMERIC_SUM",
            description="""
            Calculates the sum (total) of all numeric values
            present in the input.

            The sum is obtained by adding together all
            identified numeric values.

            Use this agent when the user explicitly asks:
            - Sum of numbers
            - Total of numeric values
            - Add multiple numbers together

            This agent ONLY performs numeric addition.

            This agent does NOT:
            - Evaluate mathematical expressions
            - Handle equations
            - Perform subtraction or multiplication

            Example queries:
            - "Sum of 10, 20, 30"
            - "Add these numbers"
            - "Total of all values"
            - "Calculate sum"
            - "Sum these values"
            - "What is the total?"
            - "Find numeric sum"
            - "Add all numbers"
            - "Calculate total value"
            - "Sum calculation"
            """
        )


    def query(self, query: str) -> str:
        nums = list(map(float, re.findall(r"-?\d+\.?\d*", query)))
        if not nums:
            return "No numbers found."
        return f"Sum: {sum(nums)}"

numeric_sum_agent = NumericSumAgent()
