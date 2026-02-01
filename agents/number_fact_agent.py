import re
from agents.base_agents import BaseAgent

class NumberFactAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="NUMBER_FACT",
            description="""
            Provides mathematical properties and facts about numbers,
            such as whether a number is odd, even, prime, or composite.

            Use this agent when the user wants factual information
            about a specific number.

            Example queries:
            - "Tell me properties of number 7"
            - "Is 10 even or odd?"
            - "Check if 13 is a prime number"
            - "Give number facts for 21"
            - "What kind of number is 9?"
            - "Is this number prime?"
            - "Tell me about number 4"
            - "Analyze the number 17"
            """
        )

    def query(self, query: str) -> str:
        match = re.search(r"\d+", query)
        if not match:
            return "Please provide a number."

        n = int(match.group())

        facts = []
        if n % 2 == 0:
            facts.append("even")
        else:
            facts.append("odd")

        if n > 1 and all(n % i != 0 for i in range(2, int(n ** 0.5) + 1)):
            facts.append("prime")

        return f"{n} is {' and '.join(facts)}."

number_fact_agent = NumberFactAgent()
