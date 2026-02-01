import json
from agents.base_agents import BaseAgent

class JSONAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="JSON",
            description="""
            Validates whether a given string is valid JSON format.
            Use this agent when the user wants to check JSON syntax,
            verify correctness, or detect formatting errors.

            This agent does NOT modify or fix JSON — it only validates.

            Example queries:
            - "Is this valid JSON?"
            - "Check if this JSON is correct"
            - "Validate the following JSON string"
            - "Does this text follow JSON format?"
            - "Find errors in this JSON"
            - "Is my JSON syntax valid?"
            - "Verify JSON structure"
            - "Tell me if this is proper JSON"
            """
        )

    def query(self, query: str) -> str:
        try:
            json.loads(query)
            return "Valid JSON."
        except Exception as e:
            return f"Invalid JSON: {str(e)}"

json_agent = JSONAgent()
