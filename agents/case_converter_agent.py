from agents.base_agents import BaseAgent

class CaseConverterAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="CASE_CONVERTER",
            description="""
            Converts the letter casing of text between uppercase,
            lowercase, and title case formats.

            This agent modifies only the casing of alphabetic characters
            while preserving the original text content and structure.

            Use this agent when the user explicitly asks:
            - To convert text to uppercase
            - To convert text to lowercase
            - To change text capitalization
            - To format text using title case
            - To normalize text casing

            This agent determines the target casing based on
            keywords such as 'uppercase', 'lowercase', or 'title case'.

            This agent is STRICTLY limited to casing transformation.

            This agent does NOT:
            - Rewrite or rephrase text
            - Summarize or expand content
            - Translate between languages
            - Perform grammar correction
            - Analyze tone, sentiment, or meaning

            If the user intent involves content rewriting or
            semantic modification, this agent should NOT be used.

            Example queries:
            - "Convert this text to uppercase"
            - "Make this sentence lowercase"
            - "Change this text to title case"
            - "Uppercase this string"
            - "Lowercase the following text"
            - "Fix the casing of this sentence"
            - "Convert text casing"
            - "Capitalize this text properly"
            - "Change all letters to uppercase"
            - "Apply title case formatting"
            """
        )

    def query(self, query: str) -> str:
        if "upper" in query.lower():
            return query.upper()
        if "lower" in query.lower():
            return query.lower()
        return query.title()

case_converter_agent = CaseConverterAgent()
