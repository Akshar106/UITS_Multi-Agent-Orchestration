import re
from agents.base_agents import BaseAgent

class UUIDValidatorAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="UUID_VALIDATOR",
            description="""
            Validates whether a given string
            conforms to a valid UUID format
            (versions 1 through 5).

            A valid UUID consists of 32 hexadecimal
            characters displayed in five groups
            separated by hyphens.

            Use this agent when the user explicitly asks:
            - If a UUID is valid
            - To validate UUID formatting

            This agent ONLY validates UUID syntax.

            This agent does NOT:
            - Generate UUIDs
            - Identify UUID versions
            - Validate uniqueness or existence

            Example queries:
            - "Is this a valid UUID?"
            - "Check UUID format"
            - "Validate this UUID"
            - "UUID format validation"
            - "Is this UUID correct?"
            - "Check UUID string"
            - "Verify UUID syntax"
            - "UUID structure check"
            - "Confirm UUID validity"
            - "UUID validation"
            """
        )


    def query(self, query: str) -> str:
        pattern = r"^[a-f0-9]{8}-[a-f0-9]{4}-[1-5][a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$"
        return "Valid UUID." if re.search(pattern, query.lower()) else "Invalid UUID."

uuid_validator_agent = UUIDValidatorAgent()
