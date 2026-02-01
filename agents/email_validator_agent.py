import re
from agents.base_agents import BaseAgent

class GmailValidatorAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="GMAIL_VALIDATOR",
            description="""
            Validates whether a string is a properly formatted Gmail
            email address.

            A valid Gmail address:
            - Ends with @gmail.com
            - Contains only allowed characters
            - Does NOT check inbox existence or account status

            Use this agent when the user explicitly asks:
            - If an email is a valid Gmail address
            - To verify Gmail formatting
            - To check @gmail.com email structure

            This agent ONLY validates Gmail address format.

            This agent does NOT:
            - Validate non-Gmail email providers
            - Send emails
            - Check account existence
            - Verify inbox availability
            - Authenticate Google accounts

            If the email domain is NOT gmail.com,
            this agent should NOT be selected.

            Example queries:
            - "Is this a valid Gmail address?"
            - "Check Gmail email format"
            - "Is test.user@gmail.com valid?"
            - "Validate my Gmail ID"
            - "Is this a proper @gmail.com email?"
            - "Check Gmail address syntax"
            - "Does this look like a real Gmail address?"
            - "Verify Gmail email formatting"
            - "Is hello123@gmail.com valid?"
            - "Validate Gmail username"
            """
        )

    def query(self, query: str) -> str:
        pattern = r"^[a-zA-Z0-9._%+-]+@gmail\\.com$"
        return "Valid Gmail address." if re.search(pattern, query) else "Invalid Gmail address."

gmail_validator_agent = GmailValidatorAgent()
