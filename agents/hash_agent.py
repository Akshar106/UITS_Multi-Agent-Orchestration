import hashlib
from agents.base_agents import BaseAgent

class HashAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="HASH",
            description="Generates hashes like MD5 or SHA256 for input text"
        )

    def query(self, query: str) -> str:
        text = query.strip().encode()
        sha = hashlib.sha256(text).hexdigest()
        return f"SHA256 hash: {sha}"

hash_agent = HashAgent()
