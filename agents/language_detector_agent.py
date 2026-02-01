from agents.base_agents import BaseAgent
from llm_client import call_reallm

class LanguageDetectorAgent(BaseAgent):
    agent_type = "llm"
    is_embedding_based = True
    is_llm_based = True
    routing_priority = 2
    def __init__(self):
        super().__init__(
            name="LANGUAGE_DETECTOR",
            description="""
            Detects the natural language of a given text or sentence.
            Use this agent when the user wants to identify which language
            a piece of text is written in.

            This agent focuses only on language identification.

            Example queries:
            - "What language is this text?"
            - "Detect the language of this sentence"
            - "Which language is this written in?"
            - "Identify the language used here"
            - "Is this English or Spanish?"
            - "What language does this paragraph belong to?"
            - "Tell me the language of this content"
            - "Recognize the language of this text"
            """
        
        )

    def query(self, query: str) -> str:
        return call_reallm(
            systemPrompt="You detect the language of the given text.",
            prompt=query
        )

language_detector_agent = LanguageDetectorAgent()
