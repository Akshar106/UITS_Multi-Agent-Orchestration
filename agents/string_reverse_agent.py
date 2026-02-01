from agents.base_agents import BaseAgent

class StringReverseAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="STRING_REVERSE",
            description="""
            Reverses the order of characters
            in a given string.

            The reversal preserves all characters
            but flips their sequence exactly.

            Use this agent when the user explicitly asks:
            - To reverse text
            - To flip a string backwards

            This agent ONLY reverses characters.

            This agent does NOT:
            - Analyze text meaning
            - Modify characters
            - Perform palindrome checks

            Example queries:
            - "Reverse this string"
            - "Flip this text backwards"
            - "Reverse the characters"
            - "Invert this string"
            - "Reverse text order"
            - "Backwards string"
            - "Reverse characters"
            - "Flip string"
            - "String reversal"
            - "Reverse input text"
            """
        )


    def query(self, query: str) -> str:
        return query[::-1]

string_reverse_agent = StringReverseAgent()
