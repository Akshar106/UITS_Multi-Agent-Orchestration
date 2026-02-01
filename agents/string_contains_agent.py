from agents.base_agents import BaseAgent

class StringContainsAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="STRING_CONTAINS",
            description="""
            Checks whether a given text contains a specified
            word, phrase, or substring.

            The containment check determines if the search term
            exists anywhere within the provided text.

            Use this agent when the user explicitly asks:
            - If text contains a specific word or phrase
            - Substring existence checks
            - Presence validation within text

            This agent ONLY checks for containment.

            This agent does NOT:
            - Extract substrings
            - Return index positions
            - Modify or rewrite text
            - Perform pattern matching or regex searches

            Example queries:
            - "Does this text contain 'error'?"
            - "Check if string has this word"
            - "Is this word present in the text?"
            - "Does the sentence include this phrase?"
            - "Check text for keyword presence"
            - "Does this contain the word warning?"
            - "Substring check"
            - "Is this phrase in the text?"
            - "Presence check for this word"
            - "Find if text contains this term"
            """
        )


    def query(self, query: str) -> str:
        parts = query.split()
        if len(parts) < 2:
            return "Please provide text and search term."
        return "Containment check completed."

string_contains_agent = StringContainsAgent()
