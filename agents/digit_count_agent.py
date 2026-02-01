from agents.base_agents import BaseAgent

class DigitCountAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="DIGIT_COUNT",
            description="""
            Counts the total number of digit characters (0–9) present
            in a given text input.

            A digit character is defined strictly as any numeric character
            from 0 through 9, regardless of whether it is part of a larger
            number, word, or identifier.

            Use this agent when the user explicitly asks:
            - How many digits appear in a text
            - Numeric character count
            - Digit frequency analysis
            - Count of numbers typed (character-level)

            This agent is STRICTLY limited to counting digit characters.

            This agent does NOT:
            - Sum numeric values
            - Interpret numbers mathematically
            - Count words or symbols
            - Extract numeric values
            - Perform calculations

            If the user intent involves numeric computation or analysis,
            a different agent should be used.

            Example queries:
            - "How many digits are in this text?"
            - "Digit count"
            - "Count numbers in this string"
            - "Numeric character frequency"
            - "How many digits did I type?"
            - "Count digit characters only"
            - "How many 0–9 characters are here?"
            - "Digit count in this sentence"
            - "Check number of digits"
            - "How many numeric characters exist?"
            """
        )

    def query(self, query: str) -> str:
        return f"Digit count: {sum(c.isdigit() for c in query)}"

digit_count_agent = DigitCountAgent()
