from agents.base_agents import BaseAgent

class BinaryDecimalAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="BINARY_TO_DECIMAL",
            description="""
            Converts a binary (base-2) number into its decimal (base-10) equivalent.

            Binary numbers consist only of the digits 0 and 1. This agent
            extracts a binary sequence from the input and converts it into
            the corresponding decimal integer value.

            Use this agent when the user explicitly asks:
            - To convert binary to decimal
            - To interpret a binary number in base-10
            - To translate a base-2 value into a normal integer
            - To decode or understand a binary numeric representation

            This agent is STRICTLY limited to binary → decimal conversion.

            This agent does NOT:
            - Convert decimal numbers to binary
            - Convert hexadecimal or other bases
            - Perform bitwise operations
            - Explain binary math or theory
            - Validate binary beyond digit extraction
            - Handle floating-point or signed binary formats

            If the user intent involves any conversion other than
            binary to decimal, this agent should NOT be selected.

            Example queries:
            - "Convert 1011 to decimal"
            - "Binary to decimal conversion"
            - "What is the decimal value of 11001?"
            - "Decode this binary number"
            - "Binary number 1001 in base 10"
            - "Convert binary 111111 to decimal"
            - "What does binary 101010 equal?"
            - "Turn this binary value into a decimal number"
            - "Binary base-2 to decimal conversion"
            - "Interpret this binary sequence as a number"
            """
        )

    def query(self, query: str) -> str:
        binary = "".join(c for c in query if c in "01")
        if not binary:
            return "Please provide a binary number."
        return str(int(binary, 2))

binary_decimal_agent = BinaryDecimalAgent()
