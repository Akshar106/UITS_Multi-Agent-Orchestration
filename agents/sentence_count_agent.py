import re
from agents.base_agents import BaseAgent

class SentenceCountAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="SENTENCE_COUNT",
            description="""
            Counts the number of sentences in a given text input.

            A sentence is identified using sentence-ending punctuation
            such as periods (.), question marks (?), or exclamation marks (!).

            Use this agent when the user explicitly asks:
            - How many sentences are present
            - Sentence count in a paragraph or text block

            This agent ONLY counts sentences.

            This agent does NOT:
            - Analyze grammar or sentence structure
            - Determine sentence quality
            - Modify or rewrite text
            - Count clauses or phrases

            Example queries:
            - "How many sentences are in this paragraph?"
            - "Sentence count of this text"
            - "Count sentences"
            - "Number of sentences here"
            - "How many sentences did I write?"
            - "Sentence total"
            - "Sentence count calculation"
            - "Count sentence boundaries"
            - "Sentence frequency"
            - "Sentence counting"
            """
        )


    def query(self, query: str) -> str:
        sentences = re.findall(r"[.!?]", query)
        return f"Sentence count: {len(sentences)}"

sentence_count_agent = SentenceCountAgent()
