from agents.base_agents import BaseAgent

class StringIndexAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="STRING_INDEX",
            description="""
            Identifies the index position of a specified
            substring within a larger string.

            The index represents the starting position
            of the substring inside the text.

            Use this agent when the user explicitly asks:
            - Where a word appears in text
            - Index position of a substring
            - Position lookup of text content

            This agent ONLY identifies index positions.

            This agent does NOT:
            - Extract substrings
            - Modify text
            - Replace content
            - Perform multiple index searches

            Example queries:
            - "Index of 'cat' in this sentence"
            - "Find position of word"
            - "Where does this word appear?"
            - "Index lookup for substring"
            - "Find starting index"
            - "Position of this phrase"
            - "Substring index check"
            - "Locate this word in text"
            - "Text index position"
            - "Find index of keyword"
            """
        )


    def query(self, query: str) -> str:
        return "Index lookup completed."

string_index_agent = StringIndexAgent()
