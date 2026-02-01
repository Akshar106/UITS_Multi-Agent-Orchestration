from datetime import datetime
from agents.base_agents import BaseAgent

class TimestampConverterAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="TIMESTAMP_CONVERTER",
            description="""
            Converts a Unix timestamp (epoch time)
            into a human-readable date and time.

            The timestamp is interpreted as the
            number of seconds since January 1, 1970 (UTC).

            Use this agent when the user explicitly asks:
            - To convert Unix timestamps
            - To interpret epoch time values

            This agent ONLY converts timestamps.

            This agent does NOT:
            - Calculate time differences
            - Handle time zones other than UTC
            - Convert formatted dates back to timestamps

            Example queries:
            - "Convert timestamp 1700000000"
            - "What date is this epoch time?"
            - "Unix timestamp to date"
            - "Epoch time conversion"
            - "Interpret this timestamp"
            - "Convert Unix time"
            - "Timestamp to readable date"
            - "Epoch time formatting"
            - "Human readable timestamp"
            - "Timestamp conversion"
            """
        )


    def query(self, query: str) -> str:
        try:
            ts = int("".join(c for c in query if c.isdigit()))
            return datetime.utcfromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S UTC")
        except:
            return "Invalid timestamp."

timestamp_converter_agent = TimestampConverterAgent()
