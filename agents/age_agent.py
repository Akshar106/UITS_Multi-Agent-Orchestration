import re
from datetime import datetime
from agents.base_agents import BaseAgent

class AgeAgent(BaseAgent):
    # ✅ ROUTER METADATA (CLASS-LEVEL — THIS IS THE KEY)
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3

    def __init__(self):
        super().__init__(
            name="AGE",
            description="""
            Calculates a person's age based on a provided birth year or birth date.
            Use this agent when the user wants to know how old someone is or calculate
            age from a year, date of birth, or year reference.

            This agent focuses ONLY on age calculation and year-based age estimation.
            It does not provide health advice, predictions, or life expectancy.

            Example queries:
            - "I was born in 1995, how old am I?"
            - "Calculate age if birth year is 2001"
            - "What is my age born in 1987?"
            - "Someone born in 1970 is how old now?"
            - "Age of a person born in 2000"
            - "How old is a person born in 1999?"
            - "Born in 1985, current age?"
            - "Tell me the age for birth year 1992"
            """
        )

    def query(self, query: str) -> str:
        match = re.search(r"(19\d{2}|20\d{2})", query)
        if not match:
            return "Please provide a birth year."

        birth_year = int(match.group(1))
        current_year = datetime.now().year
        age = current_year - birth_year

        return f"The age is approximately {age} years."

age_agent = AgeAgent()
