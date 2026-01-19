import uuid
from agents.base_agents import BaseAgent

class UUIDAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="UUID",
            description="Generates universally unique identifiers (UUIDs)"
        )

    def query(self, query: str) -> str:
        return str(uuid.uuid4())

uuid_agent = UUIDAgent()
