import re
from collections import Counter
from agents.base_agents import BaseAgent

class NumericModeAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="NUMERIC_MODE",
            description="""
            Determines the mode of a set of numeric values.

            The mode is the number that appears most frequently
            in a dataset.

            Use this agent when the user explicitly asks:
            - Mode of numbers
            - Most frequent numeric value
            - Common value in a dataset

            This agent ONLY calculates the mode.

            This agent does NOT:
            - Calculate mean or median
            - Handle multimodal datasets
            - Perform statistical analysis
            - Analyze distributions

            Example queries:
            - "Mode of 1, 2, 2, 3"
            - "Most frequent number"
            - "Find the mode"
            - "Mode calculation"
            - "What value appears most often?"
            - "Common numeric value"
            - "Find most frequent number"
            - "Mode of these values"
            - "Which number repeats the most?"
            - "Calculate numeric mode"
            """
        )


    def query(self, query: str) -> str:
        nums = list(map(float, re.findall(r"\d+\.?\d*", query)))
        if not nums:
            return "Please provide numbers."
        mode = Counter(nums).most_common(1)[0][0]
        return f"Mode: {mode}"

numeric_mode_agent = NumericModeAgent()
