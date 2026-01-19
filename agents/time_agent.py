# agents/time_agent.py
from datetime import datetime
from agents.base_agents import BaseAgent

class TimeAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="TIME",
            description="Provides current date and time"
        )

    def query(self, query: str) -> str:
        return datetime.now().strftime("Current time is %Y-%m-%d %H:%M:%S")

time_agent = TimeAgent()