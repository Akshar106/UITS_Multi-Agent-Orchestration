import re
from agents.base_agents import BaseAgent

class UnitConverterAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="UNIT_CONVERTER",
            description="Converts units like meters to kilometers, Celsius to Fahrenheit"
        )

    def query(self, query: str) -> str:
        q = query.lower()

        # Extract number safely
        match = re.search(r"(-?\d+(\.\d+)?)", q)
        if not match:
            return "No numeric value found to convert."

        value = float(match.group(1))

        if "celsius" in q and "fahrenheit" in q:
            result = (value * 9 / 5) + 32
            return f"{value}°C is {result:.2f}°F"

        if "fahrenheit" in q and "celsius" in q:
            result = (value - 32) * 5 / 9
            return f"{value}°F is {result:.2f}°C"

        return "Unsupported unit conversion."

unit_converter_agent = UnitConverterAgent()