from agents.base_agents import BaseAgent

class UppercaseRatioAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="UPPERCASE_RATIO",
            description="""
            Calculates the percentage ratio of
            uppercase alphabetic characters
            in a text input.

            The ratio is computed relative
            to the total number of characters.

            Use this agent when the user explicitly asks:
            - Uppercase letter percentage
            - Capital letter usage analysis

            This agent ONLY evaluates uppercase letters.

            This agent does NOT:
            - Modify text casing
            - Analyze grammar or tone
            - Count lowercase letters

            Example queries:
            - "Uppercase ratio of this text"
            - "How many uppercase letters are here?"
            - "Percentage of capital letters"
            - "Check uppercase usage"
            - "Capital letter ratio"
            - "How uppercase-heavy is this text?"
            - "Analyze uppercase frequency"
            - "Uppercase character percentage"
            - "Capitalization analysis"
            - "Uppercase statistics"
            """
        )


    def query(self, query: str) -> str:
        if not query:
            return "No text provided."
        upper = sum(1 for c in query if c.isupper())
        ratio = (upper / len(query)) * 100
        return f"Uppercase ratio: {ratio:.2f}%"

uppercase_ratio_agent = UppercaseRatioAgent()
