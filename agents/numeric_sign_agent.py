import re
from agents.base_agents import BaseAgent

class NumericSignAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="NUMERIC_SIGN",
            description="""
            Determines whether a numeric value is positive,
            negative, or zero.

            A number is:
            - Positive if greater than zero
            - Negative if less than zero
            - Zero if equal to zero

            Use this agent when the user explicitly asks:
            - Sign classification of a number
            - Whether a number is positive or negative

            This agent ONLY checks numeric sign.

            This agent does NOT:
            - Perform arithmetic calculations
            - Compare multiple numbers
            - Analyze numeric ranges

            Example queries:
            - "Is -10 positive or negative?"
            - "Check number sign"
            - "Is this number positive?"
            - "Is this value negative?"
            - "Determine sign of number"
            - "Positive or negative check"
            - "Is zero positive or negative?"
            - "Check numeric sign"
            - "Number sign classification"
            - "Sign of this number"
            """
        )


    def query(self, query: str) -> str:
        try:
            n = float(re.findall(r"-?\d+\.?\d*", query)[0])
        except:
            return "Please provide a valid number."

        if n > 0:
            return "Positive number."
        if n < 0:
            return "Negative number."
        return "Zero."

numeric_sign_agent = NumericSignAgent()
