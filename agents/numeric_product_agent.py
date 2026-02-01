import re
from agents.base_agents import BaseAgent

class NumericProductAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="NUMERIC_PRODUCT",
            description="""
            Calculates the product (multiplication result)
            of a set of numeric values.

            The product is obtained by multiplying all
            numeric values together.

            Use this agent when the user explicitly asks:
            - Multiply numbers
            - Product of values
            - Multiplication of a numeric list

            This agent ONLY multiplies numeric values.

            This agent does NOT:
            - Evaluate mathematical expressions
            - Perform division or addition
            - Handle equations
            - Interpret text as formulas

            Example queries:
            - "Product of 2, 3, 4"
            - "Multiply these numbers"
            - "Find numeric product"
            - "Calculate product"
            - "Multiply values"
            - "Total multiplication result"
            - "Product calculation"
            - "Multiply all numbers"
            - "Find product of values"
            - "Calculate multiplication result"
            """
        )


    def query(self, query: str) -> str:
        nums = list(map(float, re.findall(r"-?\d+\.?\d*", query)))
        if not nums:
            return "No numbers found."
        result = 1
        for n in nums:
            result *= n
        return f"Product: {result}"

numeric_product_agent = NumericProductAgent()
