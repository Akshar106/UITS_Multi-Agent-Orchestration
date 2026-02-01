from agents.base_agents import BaseAgent

class RomanNumeralAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="ROMAN_NUMERAL",
            description="""
            Converts a positive integer into its Roman numeral representation.

            Roman numerals use combinations of letters (I, V, X, L, C, D, M)
            to represent numeric values.

            Use this agent when the user explicitly asks:
            - To convert a number to Roman numerals
            - Roman numeral representation of a number

            This agent ONLY converts integers to Roman numerals.

            This agent does NOT:
            - Convert Roman numerals back to numbers
            - Validate Roman numeral strings
            - Handle non-integer or negative values
            - Explain Roman numeral rules

            Example queries:
            - "Convert 25 to Roman numeral"
            - "Roman numeral for 1999"
            - "Number to Roman conversion"
            - "Convert this number to Roman"
            - "What is 58 in Roman numerals?"
            - "Roman numeral representation"
            - "Write this number in Roman numerals"
            - "Integer to Roman conversion"
            - "Roman numeral format"
            - "Convert numeric value to Roman"
            """
        )


    def query(self, query: str) -> str:
        try:
            num = int("".join(c for c in query if c.isdigit()))
        except:
            return "Please provide a valid number."

        vals = [
            (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
        ]
        res = ""
        for v, s in vals:
            while num >= v:
                res += s
                num -= v
        return res

roman_numeral_agent = RomanNumeralAgent()
