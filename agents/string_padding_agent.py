from agents.base_agents import BaseAgent

class StringPaddingAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="STRING_PADDING",
            description="""
            Pads a string with whitespace characters
            to reach a specified fixed length.

            Padding is commonly used for fixed-width
            formatting and text alignment.

            Use this agent when the user explicitly asks:
            - To pad text to a certain length
            - Fixed-width string formatting
            - Add spaces for alignment

            This agent ONLY pads strings with spaces.

            This agent does NOT:
            - Truncate text
            - Align content visually
            - Add non-space characters
            - Modify text content

            Example queries:
            - "Pad this string to length 20"
            - "Add spaces to the left"
            - "Pad text with spaces"
            - "Make this string fixed width"
            - "Add padding to text"
            - "Whitespace padding"
            - "Pad this text"
            - "Increase string length with spaces"
            - "String padding operation"
            - "Pad string for formatting"
            """
        )


    def query(self, query: str) -> str:
        return query.ljust(20)

string_padding_agent = StringPaddingAgent()
