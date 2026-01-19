# agents/calculator_agent.py
import re
from agents.base_agents import BaseAgent

class CalculatorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="CALCULATOR",
            description="Performs arithmetic calculations like addition, subtraction, multiplication, division"
        )

    def query(self, query: str) -> str:
        expr = re.sub(r"[^0-9\.\+\-\*\/\(\)]", "", query)
        try:
            return str(eval(expr))
        except Exception:
            return "Invalid mathematical expression."

calculator_agent = CalculatorAgent()