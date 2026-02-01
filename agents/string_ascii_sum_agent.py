from agents.base_agents import BaseAgent
from utils.text_extractor import extract_target_text

class StringAsciiSumAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    
    def __init__(self):
        super().__init__(
            name="STRING_ASCII_SUM",
            description="""
            Calculates the total sum of ASCII character codes
            for all characters in a given string.

            Each character in the string is converted to its
            ASCII numeric value, and all values are summed.

            Use this agent when the user explicitly asks:
            - ASCII value sum
            - Character code aggregation
            - ASCII numeric total

            This agent ONLY sums ASCII character values.

            This agent does NOT:
            - Encode text
            - Convert text formats
            - Perform Base64 or binary transformations
            - Analyze text meaning

            Example queries:
            - "ASCII sum of this string"
            - "Total ASCII value"
            - "Sum character codes"
            - "ASCII calculation"
            - "Character numeric sum"
            - "Compute ASCII total"
            - "ASCII value analysis"
            - "Calculate ASCII sum"
            - "Add up ASCII values"
            - "ASCII code aggregation"
            """
        )


    def query(self, query: str) -> str:
        text = extract_target_text(query)

        vowels = "aeiouAEIOU"
        v = sum(1 for c in text if c in vowels)
        c = sum(1 for c in text if c.isalpha() and c not in vowels)

        return f"Vowels: {v}, Consonants: {c}"


string_ascii_sum_agent = StringAsciiSumAgent()
