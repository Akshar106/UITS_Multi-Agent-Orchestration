from agents.base_agents import BaseAgent

class PrimeNumberAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="PRIME_CHECK",
            description="""
            Determines whether a given integer is a prime number.

            A prime number is a positive integer greater than 1
            that has no positive divisors other than 1 and itself.

            Use this agent when the user explicitly asks:
            - If a number is prime
            - To check primality
            - Prime number validation

            This agent ONLY checks whether a number is prime.

            This agent does NOT:
            - Generate lists of prime numbers
            - Factor numbers
            - Perform divisibility analysis beyond primality
            - Handle multiple numbers

            Example queries:
            - "Is 17 a prime number?"
            - "Check if 100 is prime"
            - "Prime number check"
            - "Is this number prime?"
            - "Verify primality"
            - "Determine if this is a prime number"
            - "Prime or composite check"
            - "Check primality of a number"
            - "Is 29 a prime?"
            - "Prime number validation"
            """
        )


    def query(self, query: str) -> str:
        try:
            n = int("".join(c for c in query if c.isdigit()))
        except:
            return "Please provide a valid number."

        if n < 2:
            return "Not a prime number."

        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return "Not a prime number."
        return "Yes, it is a prime number."

prime_number_agent = PrimeNumberAgent()
