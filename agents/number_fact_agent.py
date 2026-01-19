import re
from agents.base_agents import BaseAgent

class NumberFactAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="NUMBER_FACT",
            description="Provides mathematical properties of numbers"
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
