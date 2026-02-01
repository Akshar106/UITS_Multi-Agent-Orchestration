from agents.base_agents import BaseAgent

class CharacterCountAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    
    def __init__(self):
        super().__init__(
            name="CHARACTER_COUNT",
            description="""
            Counts the total number of characters in a given text input.

            Character count includes all characters exactly as they appear,
            including letters, numbers, spaces, punctuation, and symbols.

            Use this agent when the user explicitly wants:
            - Total character count
            - Character length of a string
            - Validation against character limits
            - Text length measurement in characters (not words)

            This agent performs a direct character count
            with no filtering or transformation.

            This agent is STRICTLY limited to counting characters.

            This agent does NOT:
            - Count words or sentences
            - Analyze text content or meaning
            - Modify or normalize text
            - Exclude spaces or symbols unless explicitly stated
            - Enforce character limits

            If the user intent involves word count, sentence count,
            or text analysis, a different agent should be selected.

            Example queries:
            - "How many characters are in this text?"
            - "Character count including spaces"
            - "Total characters in this string"
            - "Length of this text in characters"
            - "How long is this string?"
            - "Check character length"
            - "Count all characters"
            - "What is the character count?"
            - "Measure string length"
            - "How many characters did I type?"
            """
        )

    def query(self, query: str) -> str:
        return f"Character count: {len(query)}"

character_count_agent = CharacterCountAgent()
