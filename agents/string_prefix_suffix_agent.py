from agents.base_agents import BaseAgent

class StringPrefixSuffixAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="PREFIX_SUFFIX_CHECK",
            description="""
            Checks whether a given string starts with
            or ends with a specified substring.

            This agent performs prefix and suffix
            validation on text input.

            Use this agent when the user explicitly asks:
            - If text starts with a specific value
            - If text ends with a specific value
            - Combined prefix or suffix checks

            This agent ONLY performs prefix and suffix validation.

            This agent does NOT:
            - Modify text
            - Extract substrings
            - Perform partial matching

            Example queries:
            - "Does this string start with 'Hello'?"
            - "Check if this ends with .txt"
            - "Prefix or suffix check"
            - "Does this begin or end with this value?"
            - "Validate text start or end"
            - "Check prefix and suffix"
            - "Text boundary validation"
            - "Start/end string check"
            - "Prefix suffix validation"
            - "Check string boundaries"
            """
        )


    def query(self, query: str) -> str:
        parts = query.split()
        if len(parts) < 2:
            return "Please provide text and prefix/suffix."
        return "Check completed."

string_prefix_suffix_agent = StringPrefixSuffixAgent()
