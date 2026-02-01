import re
from agents.base_agents import BaseAgent

class URLValidatorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="URL_VALIDATOR",
            description="""
            Validates whether a string is a properly formatted URL.

            Use this agent ONLY for URL syntax validation.
            It does NOT check if the site exists.

            Example queries:
            - "Is this a valid URL?"
            - "Check this website link"
            """
        )

    def query(self, query: str) -> str:
        pattern = r"https?://[\\w\\.-]+"
        return "Valid URL format." if re.search(pattern, query) else "Invalid URL format."

url_validator_agent = URLValidatorAgent()
