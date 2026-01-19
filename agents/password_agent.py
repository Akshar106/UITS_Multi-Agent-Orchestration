# agents/password_agent.py
from agents.base_agents import BaseAgent

class PasswordAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="PASSWORD",
            description="Checks password strength"
        )

    def query(self, query: str) -> str:
        score = sum([
            any(c.islower() for c in query),
            any(c.isupper() for c in query),
            any(c.isdigit() for c in query),
            len(query) >= 8
        ])
        levels = ["Very Weak", "Weak", "Medium", "Strong", "Very Strong"]
        return levels[score]

password_agent = PasswordAgent()