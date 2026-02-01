from agents.base_agents import BaseAgent
from utils.text_extractor import extract_target_text

class VowelConsonantCountAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="VOWEL_CONSONANT_COUNT",
            description="""
            Counts the number of vowels and consonants
            in a given text input.

            Vowels are defined as A, E, I, O, and U.
            All other alphabetic characters are treated
            as consonants.

            Use this agent when the user explicitly asks:
            - Vowel and consonant count
            - Letter composition analysis

            This agent ONLY counts vowels and consonants.

            This agent does NOT:
            - Analyze words or grammar
            - Modify text
            - Interpret meaning

            Example queries:
            - "Count vowels and consonants in this text"
            - "How many vowels are in 'education'?"
            - "Tell me vowel and consonant count"
            - "Vowel consonant analysis"
            - "Letter composition"
            - "Vowel frequency"
            - "Consonant count"
            - "Count vowels only"
            - "Alphabet breakdown"
            - "Vowel vs consonant count"
            """
        )


    def query(self, query: str) -> str:
        text = extract_target_text(query)

        vowels = "aeiouAEIOU"
        v = sum(1 for c in text if c in vowels)
        c = sum(1 for c in text if c.isalpha() and c not in vowels)

        return f"Vowels: {v}, Consonants: {c}"

vowel_consonant_count_agent = VowelConsonantCountAgent()
