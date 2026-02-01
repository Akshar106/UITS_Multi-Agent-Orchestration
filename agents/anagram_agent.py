from agents.base_agents import BaseAgent

class AnagramAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="ANAGRAM",
            description="""
            Determines whether two given words or phrases are anagrams of each other.

            An anagram is defined as two separate textual inputs that contain
            the exact same letters with the same frequency, but arranged in
            a different order. Letter casing and spacing may be ignored when
            performing the comparison.

            Use this agent when the user explicitly asks:
            - Whether two words are anagrams
            - Whether two phrases use the same letters
            - To check anagram equality between two textual inputs
            - If one word can be rearranged to form another word

            This agent is STRICTLY limited to anagram verification.
            It ONLY answers yes/no style questions about anagram equality.

            This agent does NOT:
            - Generate anagrams
            - Suggest similar words
            - Explain linguistic rules
            - Perform spelling correction
            - Analyze meaning or semantics
            - Handle more than two inputs

            If the user intent is anything other than checking whether
            two provided strings are anagrams, this agent should NOT be used.

            Example queries:
            - "Are listen and silent anagrams?"
            - "Is 'evil' an anagram of 'vile'?"
            - "Check if these two words are anagrams"
            - "Can 'cinema' be rearranged to form 'iceman'?"
            - "Do these two phrases use the same letters?"
            - "Are dormitory and dirty room anagrams?"
            - "Is conversation an anagram of voices rant on?"
            - "Are these two strings anagrams of each other?"
            - "Check anagram equality between these words"
            - "Do these words have the same letters in a different order?"
            """
        )

    def query(self, query: str) -> str:
        parts = query.lower().split()
        if len(parts) < 2:
            return "Please provide two words or phrases."

        return (
            "Yes, they are anagrams."
            if sorted(parts[0]) == sorted(parts[1])
            else "No, they are not anagrams."
        )

anagram_agent = AnagramAgent()
