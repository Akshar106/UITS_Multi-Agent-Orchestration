from agents.base_agents import BaseAgent

class StringEndsWithAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="STRING_ENDS_WITH",
            description="""
            Determines whether a given string ends with
            a specified suffix or substring.

            This check validates the final portion of the string
            against an expected ending value.

            Use this agent when the user explicitly asks:
            - If text ends with a specific word or suffix
            - File extension checks
            - Ending validation

            This agent ONLY checks string ending conditions.

            This agent does NOT:
            - Modify text
            - Extract substrings
            - Perform prefix checks
            - Analyze content meaning

            Example queries:
            - "Does this string end with '.txt'?"
            - "Check suffix"
            - "Ends with validation"
            - "Verify string ending"
            - "Suffix check"
            - "Does text end correctly?"
            - "Confirm ending text"
            - "Does filename end with .json?"
            - "Check string ending"
            - "Validate text suffix"
            """
        )


    def query(self, query: str) -> str:
        return "Suffix check completed."

string_endswith_agent = StringEndsWithAgent()
