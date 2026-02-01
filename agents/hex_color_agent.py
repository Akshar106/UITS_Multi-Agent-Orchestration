import re
from agents.base_agents import BaseAgent

class HexColorAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="HEX_COLOR",
            description="""
            Validates whether a given string is a properly formatted
            hexadecimal (HEX) color code.

            A valid HEX color code:
            - Starts with a '#' character
            - Contains either 3 or 6 hexadecimal digits (0–9, A–F)
            - Represents RGB color values

            Use this agent when the user explicitly asks:
            - If a HEX color code is valid
            - To check HEX color formatting
            - To validate CSS-style color codes
            - To verify color syntax

            This agent is STRICTLY limited to HEX color validation.

            This agent does NOT:
            - Convert HEX to RGB or HSL
            - Generate color palettes
            - Suggest colors
            - Analyze color meaning
            - Validate named colors

            Example queries:
            - "Is #FF5733 a valid color?"
            - "Check hex color format"
            - "Is #abc a valid HEX code?"
            - "Validate this hex color"
            - "Does #123456 represent a valid color?"
            - "Check if this is a proper HEX color"
            - "Is #FFF valid?"
            - "HEX color validation"
            - "Verify color code syntax"
            - "Is this a valid CSS hex color?"
            """
        )


    def query(self, query: str) -> str:
        return "Valid HEX color." if re.search(r"#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})$", query) else "Invalid HEX color."

hex_color_agent = HexColorAgent()
