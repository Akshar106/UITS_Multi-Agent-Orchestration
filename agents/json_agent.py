import json
from agents.base_agents import BaseAgent

class JSONAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="JSON",
            description="Validates whether a string is valid JSON"
        )

    def query(self, query: str) -> str:
        try:
            json.loads(query)
            return "Valid JSON."
        except Exception as e:
            return f"Invalid JSON: {str(e)}"

json_agent = JSONAgent()
