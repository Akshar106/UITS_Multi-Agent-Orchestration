from agents.base_agents import BaseAgent

class PalindromeAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="PALINDROME",
            description="""
            Determines whether a given word or phrase is a palindrome.

            A palindrome reads the same forwards and backwards
            when letter casing, spacing, and non-alphanumeric
            characters are ignored.

            Use this agent when the user explicitly asks:
            - Whether a word is a palindrome
            - Whether a phrase reads the same backwards
            - Palindrome validation

            This agent ONLY checks palindrome equality.

            This agent does NOT:
            - Generate palindromes
            - Modify or rewrite text
            - Explain linguistic concepts
            - Analyze text meaning

            Example queries:
            - "Is racecar a palindrome?"
            - "Check if this is a palindrome"
            - "Is Never odd or even a palindrome?"
            - "Palindrome check"
            - "Does this text read the same backwards?"
            - "Validate palindrome"
            - "Is this word a palindrome?"
            - "Check palindrome string"
            - "Palindrome validation"
            - "Does this phrase form a palindrome?"
            """
        )


    def query(self, query: str) -> str:
        cleaned = "".join(c.lower() for c in query if c.isalnum())
        return "Yes, it is a palindrome." if cleaned == cleaned[::-1] else "No, it is not a palindrome."

palindrome_agent = PalindromeAgent()
