import re
from agents.base_agents import BaseAgent

class NumericMinAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="NUMERIC_MIN",
            description="""
            Identifies the smallest numeric value from a provided set of numbers.

            The minimum value is the lowest number in the dataset.

            Use this agent when the user explicitly asks:
            - Minimum value
            - Smallest number
            - Lowest numeric value

            This agent ONLY finds the minimum value.

            This agent does NOT:
            - Sort values
            - Calculate averages or ranges
            - Find maximum values
            - Analyze distributions

            Example queries:
            - "Minimum of 5, 10, 3"
            - "Smallest number here"
            - "Find lowest value"
            - "What is the minimum?"
            - "Min of these numbers"
            - "Lowest number"
            - "Find smallest value"
            - "Which number is the smallest?"
            - "Minimum numeric value"
            - "Find the lowest number"
            """
        )


    def query(self, query: str) -> str:
        nums = list(map(float, re.findall(r"-?\d+\.?\d*", query)))
        if not nums:
            return "No numbers found."
        return f"Minimum value: {min(nums)}"

numeric_min_agent = NumericMinAgent()
