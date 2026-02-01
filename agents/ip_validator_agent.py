import re
from agents.base_agents import BaseAgent

class IPValidatorAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="IP_VALIDATOR",
            description="""
            Validates whether a given string is a properly formatted
            IPv4 (Internet Protocol version 4) address.

            A valid IPv4 address:
            - Consists of four numeric octets
            - Each octet is separated by a dot (.)
            - Each octet ranges from 0 to 255

            Use this agent when the user explicitly asks:
            - If an IP address is valid
            - To validate IPv4 formatting
            - To check network address syntax

            This agent ONLY validates IPv4 address format.

            This agent does NOT:
            - Validate IPv6 addresses
            - Perform network lookups
            - Ping or connect to addresses
            - Check IP reachability
            - Analyze subnet masks

            Example queries:
            - "Is 192.168.1.1 a valid IP?"
            - "Check IP address format"
            - "Validate this IPv4 address"
            - "Is 10.0.0.256 a valid IP?"
            - "Verify network address"
            - "Check IPv4 syntax"
            - "Is this a proper IP address?"
            - "IPv4 address validation"
            - "Confirm IP format"
            - "Does this look like a valid IP?"
            """
        )


    def query(self, query: str) -> str:
        pattern = r"^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$"
        return "Valid IPv4 address." if re.search(pattern, query) else "Invalid IPv4 address."

ip_validator_agent = IPValidatorAgent()
