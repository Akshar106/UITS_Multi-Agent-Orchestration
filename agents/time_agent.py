# agents/time_agent.py
from datetime import datetime
from agents.base_agents import BaseAgent

class TimeAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="TIME",
            description="""
            Provides the current date and time.
            Use this agent when the user wants to know
            the present time or today's date.

            This agent does not perform time calculations.

            Example queries:
            - "What is the current time?"
            - "Tell me today's date"
            - "What time is it now?"
            - "Give me the current date and time"
            - "Show current time"
            - "What is the time right now?"
            - "Tell me the current timestamp"
            - "What's today's date?"
""")

    def query(self, query: str) -> str:
        return datetime.now().strftime("Current time is %Y-%m-%d %H:%M:%S")

time_agent = TimeAgent()