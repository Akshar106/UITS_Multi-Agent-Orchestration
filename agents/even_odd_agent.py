from agents.base_agents import BaseAgent

class EvenOddAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="EVEN_ODD",
            description="""
            Determines whether a given integer number is even or odd.

            An even number is divisible by 2 with no remainder.
            An odd number is not divisible by 2.

            Use this agent when the user explicitly asks:
            - If a number is even or odd
            - To classify a number by parity
            - Even/odd validation

            This agent ONLY performs parity classification.

            This agent does NOT:
            - Perform arithmetic calculations
            - Handle multiple numbers
            - Analyze number ranges
            - Perform prime checks
            - Convert or format numbers

            If the user intent involves calculations or comparisons,
            a different agent should be selected.

            Example queries:
            - "Is 42 even or odd?"
            - "Check parity of 19"
            - "Is this number even?"
            - "Tell me if 100 is odd or even"
            - "Even or odd classification"
            - "Check number parity"
            - "Is 7 an odd number?"
            - "Determine if this is even"
            - "Parity check for 88"
            - "Is this integer odd?"
            """
        )

    def query(self, query: str) -> str:
        try:
            n = int("".join(c for c in query if c.isdigit()))
        except:
            return "Please provide a valid number."

        return "Even number." if n % 2 == 0 else "Odd number."

even_odd_agent = EvenOddAgent()
