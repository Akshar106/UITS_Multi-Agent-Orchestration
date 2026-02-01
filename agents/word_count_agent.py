from agents.base_agents import BaseAgent

class WordCountAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="WORD_COUNT",
            description="""
            Counts the total number of words
            in a given text input.

            A word is defined as a sequence of
            characters separated by whitespace.

            Use this agent when the user explicitly asks:
            - Word count
            - Number of words in text
            - Text length measured in words

            This agent ONLY counts words.

            This agent does NOT:
            - Count characters or sentences
            - Analyze text meaning
            - Rewrite or summarize content

            Example queries:
            - "How many words are in this sentence?"
            - "Count words in this paragraph"
            - "Word count of this text"
            - "Tell me the number of words here"
            - "How many words did I write?"
            - "Word total"
            - "Text word count"
            - "Count words"
            - "Number of words"
            - "Word counting"
            """
        )


    def query(self, query: str) -> str:
        words = query.strip().split()
        return f"Word count: {len(words)}"

word_count_agent = WordCountAgent()
