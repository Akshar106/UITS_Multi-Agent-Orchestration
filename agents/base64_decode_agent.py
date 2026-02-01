import base64
from agents.base_agents import BaseAgent

class Base64DecodeAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="BASE64_DECODE",
            description="""
            Decodes Base64-encoded text back into its original
            human-readable string representation.

            Base64 decoding converts encoded ASCII text into its
            original plain-text form. This agent assumes the input
            is Base64-encoded text and attempts to decode it directly.

            Use this agent when the user explicitly asks:
            - To decode a Base64 string
            - To convert Base64 text back into readable text
            - To reverse a Base64 encoding operation
            - To interpret or decode encoded Base64 content

            This agent is STRICTLY limited to Base64 decoding.
            It performs a direct decode attempt on the provided input.

            This agent does NOT:
            - Encode text into Base64
            - Detect or validate encryption schemes
            - Decode binary files or images
            - Validate file formats or MIME types
            - Handle hashing, encryption, or compression
            - Guess encoding types other than Base64

            If the input is not valid Base64, the agent will
            return an error indicating invalid Base64 input.

            Example queries:
            - "Decode this Base64 string"
            - "Convert this Base64 text to readable text"
            - "Decode aGVsbG8gd29ybGQ="
            - "What does this Base64 value decode to?"
            - "Reverse this Base64 encoding"
            - "Decode Base64 encoded content"
            - "Turn Base64 back into plain text"
            - "Can you decode this Base64 value for me?"
            - "Decode the following Base64 message"
            - "Base64 decode this string"
            - "Extract readable text from this Base64 input"
            - "Decode Base64 back to original text"
            """
        )

    def query(self, query: str) -> str:
        try:
            return base64.b64decode(query).decode()
        except:
            return "Invalid Base64 input."

base64_decode_agent = Base64DecodeAgent()
