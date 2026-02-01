from agents.base_agents import BaseAgent
from llm_client import call_reallm

class TextSummarizerAgent(BaseAgent):
    agent_type = "llm"
    is_embedding_based = True
    is_llm_based = True
    routing_priority = 2
    is_llm_based = True  
    is_intent_agent = True

    def __init__(self):
        super().__init__(
            name="TEXT_SUMMARIZER",
            description="""
            Summarizes long text into a concise and meaningful summary.
            Use this agent when the user wants a brief explanation,
            overview, or condensed version of content.

            This agent reduces length while preserving meaning.

            Example queries:
            - "Summarize this text"
            - "Give me a brief summary"
            - "What is this about?"
            - "Shorten this paragraph"
            - "Provide a summary"
            - "Summarize the following content"
            - "Give me a concise explanation"
            - "Create a short summary"
            """
        )
        

    def query(self, query: str) -> str:
        return call_reallm(
            systemPrompt=(
                "You summarize text concisely. "
                "The summary must be at least two sentences "
                "and more than twenty words."
            ),
            prompt=query
        )

text_summarizer_agent = TextSummarizerAgent()
