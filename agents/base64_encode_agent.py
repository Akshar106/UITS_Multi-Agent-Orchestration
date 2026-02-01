import base64
from agents.base_agents import BaseAgent

class Base64EncodeAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="BASE64_ENCODE",
            description="""
            Encodes plain text input into Base64-encoded format.

            Base64 encoding converts readable text into an ASCII-safe
            encoded representation commonly used for data transmission,
            storage, and embedding text into formats that require
            restricted character sets.

            Use this agent when the user explicitly asks:
            - To encode text into Base64
            - To convert plain text into a Base64 string
            - To perform text-to-Base64 encoding
            - To generate a Base64 representation of a message
            - To safely encode text for transport or storage

            This agent is STRICTLY limited to Base64 encoding.
            It takes readable text as input and returns its
            Base64-encoded string equivalent.

            This agent does NOT:
            - Decode Base64 input
            - Detect or reverse encoding
            - Encrypt or hash data
            - Process binary files, images, or attachments
            - Validate MIME types or file formats
            - Perform compression or security-related transformations

            If the user intent is to decode, reverse, or interpret
            Base64 input, this agent should NOT be selected.

            Example queries:
            - "Encode this text into Base64"
            - "Convert hello world to Base64"
            - "Base64 encode the following message"
            - "Generate a Base64 string from this text"
            - "Turn this plain text into Base64 format"
            - "Encode my message using Base64"
            - "Create a Base64 encoded version of this text"
            - "Text to Base64 conversion"
            - "Can you Base64 encode this sentence?"
            - "Encode this string for safe transmission"
            - "Produce Base64 output from this input"
            - "Base64 encode the provided text"
            """
        )

    def query(self, query: str) -> str:
        return base64.b64encode(query.encode()).decode()

base64_encode_agent = Base64EncodeAgent()
