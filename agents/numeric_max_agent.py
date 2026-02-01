import re
from agents.base_agents import BaseAgent

class NumericMaxAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="NUMERIC_MAX",
            description="""
            Identifies the largest numeric value
            from a provided set of numbers.

            Use this agent when the user explicitly asks:
            - Maximum number
            - Largest value
            - Highest numeric value

            This agent ONLY finds the maximum value.

            This agent does NOT:
            - Sort values
            - Calculate averages
            - Find minimums
            - Analyze ranges

            Example queries:
            - "Maximum of 5, 10, 3"
            - "Largest number"
            - "Find highest value"
            - "What is the max?"
            - "Max of these values"
            - "Highest number"
            - "Find largest value"
            - "Maximum numeric value"
            - "Which number is highest?"
            - "Max value calculation"
            """
        )


    def query(self, query: str) -> str:
        nums = list(map(float, re.findall(r"-?\d+\.?\d*", query)))
        if not nums:
            return "No numbers found."
        return f"Maximum value: {max(nums)}"

numeric_max_agent = NumericMaxAgent()
