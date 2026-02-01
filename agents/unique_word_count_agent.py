from agents.base_agents import BaseAgent

class UniqueWordCountAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="UNIQUE_WORD_COUNT",
            description="""
            Counts the number of distinct
            (unique) words in a text input.

            Each word is counted once regardless
            of how many times it appears.

            Use this agent when the user explicitly asks:
            - Unique word count
            - Distinct word analysis
            - Vocabulary diversity measurement

            This agent ONLY counts unique words.

            This agent does NOT:
            - Perform stemming or lemmatization
            - Normalize punctuation
            - Analyze language meaning

            Example queries:
            - "How many unique words are in this text?"
            - "Count distinct words"
            - "Unique word count"
            - "Vocabulary diversity"
            - "Distinct word total"
            - "How many different words?"
            - "Unique words in paragraph"
            - "Count unique terms"
            - "Different word count"
            - "Word uniqueness analysis"
            """
        )


    def query(self, query: str) -> str:
        words = set(query.lower().split())
        return f"Unique word count: {len(words)}"

unique_word_count_agent = UniqueWordCountAgent()
