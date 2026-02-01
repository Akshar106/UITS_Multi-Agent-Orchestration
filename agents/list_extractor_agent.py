from agents.base_agents import BaseAgent
from llm_client import call_reallm

class ListExtractorAgent(BaseAgent):
    agent_type = "llm"
    is_embedding_based = True
    is_llm_based = True
    routing_priority = 2
    def __init__(self):
        super().__init__(
            name="LIST_EXTRACTOR",
            description="""
            Extracts key points, bullet items, or structured lists from text.
            Use this agent when the user wants important points, steps,
            or items extracted from a paragraph or document.

            This agent restructures text into clear lists.

            Example queries:
            - "Extract key points from this text"
            - "List the main ideas"
            - "Give me bullet points from this paragraph"
            - "Summarize this into a list"
            - "Extract action items"
            - "What are the important points here?"
            - "Turn this into a numbered list"
            - "List all key items mentioned"
            """
        
        )

    def query(self, query: str) -> str:
        return call_reallm(
            systemPrompt="You extract key points as a list.",
            prompt=query
        )

list_extractor_agent = ListExtractorAgent()
