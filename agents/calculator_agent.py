# agents/calculator_agent.py
import re
from agents.base_agents import BaseAgent

class CalculatorAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="CALCULATOR",
            description="""
            Performs pure arithmetic and mathematical calculations on numbers.
            Use this agent when the user wants to compute numeric expressions,
            evaluate equations, or calculate mathematical results.

            This agent handles ONLY arithmetic logic and numeric computation.
            It does NOT handle finance concepts, unit conversions, or word problems.

            Example queries:
            - "What is 5 + 7?"
            - "Calculate 10 * (4 + 6)"
            - "Solve 100 divided by 4"
            - "What is 12 minus 3?"
            - "Evaluate 3.5 * 2"
            - "Compute (20 + 30) / 5"
            - "What is 9 squared times 2?"
            - "Calculate this expression: 8 * 7 - 4"
            """
        )

    def query(self, query: str) -> str:
        expr = re.sub(r"[^0-9\.\+\-\*\/\(\)]", "", query)
        try:
            return str(eval(expr))
        except Exception:
            return "Invalid mathematical expression."

calculator_agent = CalculatorAgent()