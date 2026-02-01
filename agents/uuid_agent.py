import uuid
from agents.base_agents import BaseAgent

class UUIDAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="UUID",
            description="""
            Generates universally unique identifiers (UUIDs).
            Use this agent when the user needs a unique ID
            for identifiers, records, or references.

            This agent only generates UUIDs.

            Example queries:
            - "Generate a UUID"
            - "Create a unique identifier"
            - "Give me a UUID"
            - "Generate a random UUID"
            - "Create a unique ID"
            - "Produce a UUID"
            - "Generate an identifier"
            - "Give me a unique ID"
            """
        )

    def query(self, query: str) -> str:
        return str(uuid.uuid4())

uuid_agent = UUIDAgent()
