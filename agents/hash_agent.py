import hashlib
from agents.base_agents import BaseAgent

class HashAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="HASH",
            description="""
            Generates cryptographic hashes for input text using hashing algorithms
            such as SHA256. Use this agent when the user wants to hash, fingerprint,
            or securely transform text into a fixed-length hash value.

            This agent performs hashing only and does NOT encrypt or decrypt data.

            Example queries:
            - "Generate a hash for this text"
            - "Hash my password using SHA256"
            - "Create a SHA hash of 'hello world'"
            - "Convert this string into a hash"
            - "Give me the SHA256 hash for this input"
            - "Hash the following text securely"
            - "Produce a cryptographic hash"
            - "Generate a checksum for this text"
            """
        )

    def query(self, query: str) -> str:
        text = query.strip().encode()
        sha = hashlib.sha256(text).hexdigest()
        return f"SHA256 hash: {sha}"

hash_agent = HashAgent()
