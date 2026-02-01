# agents/password_agent.py
from agents.base_agents import BaseAgent

class PasswordAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="PASSWORD",
            description="""
            Checks the strength of a password based on length,
            uppercase letters, lowercase letters, and digits.
            Use this agent when the user wants to evaluate
            how strong or weak a password is.

            This agent does NOT store or generate passwords.

            Example queries:
            - "Check password strength"
            - "Is this password strong?"
            - "Evaluate my password"
            - "How secure is this password?"
            - "Rate the strength of my password"
            - "Is this a weak password?"
            - "Analyze password security"
            - "Tell me password strength level"
            """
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