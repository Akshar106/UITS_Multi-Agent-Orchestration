import re
from datetime import datetime
from agents.base_agents import BaseAgent

class AgeAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="AGE",
            description="Calculates age from birth year or birth date"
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
