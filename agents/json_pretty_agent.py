import json
from agents.base_agents import BaseAgent

class JsonPrettyAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="JSON_PRETTY",
            description="""
            Formats raw JSON text into a clean, human-readable,
            properly indented JSON structure.

            This agent parses valid JSON input and outputs
            the same data with consistent indentation and spacing.

            Use this agent when the user explicitly asks:
            - To pretty print JSON
            - To format JSON for readability
            - To clean up JSON indentation
            - To make JSON easier to read

            This agent ONLY formats JSON syntax.

            This agent does NOT:
            - Modify JSON values
            - Validate JSON schemas
            - Repair malformed JSON
            - Convert JSON to other formats
            - Analyze JSON content

            Example queries:
            - "Pretty print this JSON"
            - "Format JSON"
            - "Beautify this JSON"
            - "Clean up JSON formatting"
            - "Indent this JSON properly"
            - "Make this JSON readable"
            - "Pretty format JSON data"
            - "Format this JSON string"
            - "Reformat JSON output"
            - "Display JSON nicely"
            """
        )


    def query(self, query: str) -> str:
        try:
            return json.dumps(json.loads(query), indent=2)
        except:
            return "Invalid JSON input."

json_pretty_agent = JsonPrettyAgent()
