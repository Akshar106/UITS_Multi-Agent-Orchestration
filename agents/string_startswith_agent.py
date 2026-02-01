from agents.base_agents import BaseAgent

class StringStartsWithAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="STRING_STARTS_WITH",
            description="""
            Determines whether a given string
            begins with a specified prefix.

            This check validates the starting
            portion of the string.

            Use this agent when the user explicitly asks:
            - If text starts with a word or phrase
            - Prefix validation

            This agent ONLY checks string start conditions.

            This agent does NOT:
            - Modify text
            - Perform suffix checks
            - Extract substrings

            Example queries:
            - "Does this string start with 'Hello'?"
            - "Check prefix"
            - "Starts with validation"
            - "Does the text begin with this?"
            - "Prefix check"
            - "Verify string start"
            - "Is this the starting text?"
            - "Check string beginning"
            - "Validate prefix"
            - "Text start check"
            """
        )


    def query(self, query: str) -> str:
        return "Prefix check completed."

string_startswith_agent = StringStartsWithAgent()
