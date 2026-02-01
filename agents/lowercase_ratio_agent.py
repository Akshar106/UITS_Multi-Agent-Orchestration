from agents.base_agents import BaseAgent

class LowercaseRatioAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="LOWERCASE_RATIO",
            description="""
            Calculates the percentage ratio of lowercase
            alphabetic characters in a text input.

            The ratio is computed relative to the total
            number of characters in the text.

            Use this agent when the user explicitly asks:
            - Lowercase letter percentage
            - Lowercase usage analysis
            - Text casing statistics

            This agent ONLY evaluates lowercase characters.

            This agent does NOT:
            - Modify text casing
            - Analyze grammar or tone
            - Count uppercase letters
            - Rewrite content

            Example queries:
            - "Lowercase ratio of this sentence"
            - "How many lowercase letters are present?"
            - "Lowercase letter percentage"
            - "Analyze lowercase usage"
            - "Lowercase density"
            - "Check lowercase frequency"
            - "Text lowercase ratio"
            - "Lowercase statistics"
            - "Lowercase character analysis"
            - "Lowercase proportion"
            """
        )


    def query(self, query: str) -> str:
        if not query:
            return "No text provided."
        lower = sum(1 for c in query if c.islower())
        ratio = (lower / len(query)) * 100
        return f"Lowercase ratio: {ratio:.2f}%"

lowercase_ratio_agent = LowercaseRatioAgent()
