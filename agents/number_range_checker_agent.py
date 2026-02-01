import re
from agents.base_agents import BaseAgent

class NumberRangeCheckerAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="NUMBER_RANGE_CHECKER",
            description="""
            Determines whether a numeric value falls within
            a specified inclusive numeric range.

            The agent compares a target value against
            a lower and upper bound.

            Use this agent when the user explicitly asks:
            - If a number is within a given range
            - Range validation checks
            - Boundary inclusion tests

            This agent ONLY performs numeric range checking.

            This agent does NOT:
            - Calculate ranges
            - Modify values
            - Perform statistical analysis
            - Handle multiple ranges

            Example queries:
            - "Is 15 between 10 and 20?"
            - "Check if 100 is in range 1 to 50"
            - "Is this number within the range?"
            - "Range validation"
            - "Check numeric boundaries"
            - "Does this value fall in range?"
            - "Is 7 within 5 and 10?"
            - "Range check this number"
            - "Validate number range"
            - "Check numeric interval"
            """
        )


    def query(self, query: str) -> str:
        nums = list(map(int, re.findall(r"\d+", query)))
        if len(nums) < 3:
            return "Please provide a number and a range."
        value, low, high = nums[0], nums[1], nums[2]
        return "Yes, it is within the range." if low <= value <= high else "No, it is outside the range."

number_range_checker_agent = NumberRangeCheckerAgent()
