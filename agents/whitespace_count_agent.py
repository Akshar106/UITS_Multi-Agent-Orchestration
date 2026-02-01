from agents.base_agents import BaseAgent

class WhitespaceCountAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="WHITESPACE_COUNT",
            description="""
            Counts all whitespace characters
            in a text input.

            Whitespace includes spaces, tabs,
            and line breaks.

            Use this agent when the user explicitly asks:
            - Whitespace count
            - Spacing analysis

            This agent ONLY counts whitespace characters.

            This agent does NOT:
            - Modify text
            - Normalize spacing
            - Analyze formatting semantics

            Example queries:
            - "Count spaces in this text"
            - "Whitespace count"
            - "How many spaces are here?"
            - "Count tabs and spaces"
            - "Whitespace frequency"
            - "Text spacing analysis"
            - "Count blank characters"
            - "Whitespace total"
            - "Spacing count"
            - "Whitespace statistics"
            """
        )


    def query(self, query: str) -> str:
        return f"Whitespace count: {sum(c.isspace() for c in query)}"

whitespace_count_agent = WhitespaceCountAgent()
