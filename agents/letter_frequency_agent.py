from agents.base_agents import BaseAgent
from collections import Counter

class LetterFrequencyAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="LETTER_FREQUENCY",
            description="""
            Calculates how many times each alphabet letter (A–Z)
            appears in a given text input.

            The analysis is case-insensitive and ignores
            numbers, symbols, punctuation, and whitespace.

            Use this agent when the user explicitly asks:
            - Letter frequency analysis
            - Character distribution counts
            - How often each letter appears

            This agent ONLY counts alphabetic letters.

            This agent does NOT:
            - Count words or digits
            - Analyze meaning or language
            - Normalize spelling
            - Perform cryptographic analysis

            Example queries:
            - "Letter frequency of this text"
            - "How many times does each letter appear?"
            - "Count letter occurrences"
            - "Character frequency analysis"
            - "Alphabet distribution"
            - "Letter count breakdown"
            - "Frequency of letters"
            - "Analyze letter usage"
            - "Count alphabet characters"
            - "Letter frequency statistics"
            """
        )


    def query(self, query: str) -> str:
        letters = [c.lower() for c in query if c.isalpha()]
        freq = Counter(letters)
        return dict(freq)

letter_frequency_agent = LetterFrequencyAgent()
