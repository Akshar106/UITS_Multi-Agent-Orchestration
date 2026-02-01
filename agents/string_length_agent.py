from agents.base_agents import BaseAgent

class StringLengthAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="STRING_LENGTH",
            description="""
            Calculates the total number of characters
            in a given string.

            The length includes all characters exactly
            as provided, including letters, numbers,
            spaces, punctuation, and symbols.

            Use this agent when the user explicitly asks:
            - Length of a string
            - Total character count
            - Validation against character limits

            This agent ONLY calculates string length.

            This agent does NOT:
            - Count words or sentences
            - Exclude spaces or symbols
            - Analyze text content

            Example queries:
            - "What is the length of this string?"
            - "String length of this text"
            - "How long is this string?"
            - "Tell me the length of this input"
            - "Length of the given text"
            - "Check string size"
            - "How many characters long is this?"
            - "Total characters count"
            - "Measure string length"
            - "Character length of text"
            """
        )


    def query(self, query: str) -> str:
        return f"String length: {len(query)}"

string_length_agent = StringLengthAgent()
