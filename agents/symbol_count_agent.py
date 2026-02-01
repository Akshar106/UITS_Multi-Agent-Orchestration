from agents.base_agents import BaseAgent

class SymbolCountAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="SYMBOL_COUNT",
            description="""
            Counts the number of non-alphanumeric
            characters in a text input.

            Symbols include punctuation marks,
            special characters, and non-letter,
            non-digit characters.

            Use this agent when the user explicitly asks:
            - Symbol count
            - Special character frequency

            This agent ONLY counts symbols.

            This agent does NOT:
            - Count letters or digits
            - Modify text
            - Analyze meaning

            Example queries:
            - "How many symbols are in this text?"
            - "Count special characters"
            - "Symbol frequency"
            - "Special character count"
            - "How many non-alphanumeric characters?"
            - "Symbol analysis"
            - "Count punctuation"
            - "Symbol count in string"
            - "Special characters total"
            - "Non-alphanumeric count"
            """
        )


    def query(self, query: str) -> str:
        return f"Symbol count: {sum(not c.isalnum() for c in query)}"

symbol_count_agent = SymbolCountAgent()
