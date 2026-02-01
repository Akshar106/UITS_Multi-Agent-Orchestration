from agents.base_agents import BaseAgent

class LeapYearAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="LEAP_YEAR",
            description="""
            Determines whether a given year qualifies as a leap year
            according to the Gregorian calendar rules.

            Leap year rules:
            - Divisible by 4
            - Not divisible by 100 unless also divisible by 400

            Use this agent when the user explicitly asks:
            - If a year is a leap year
            - Whether February has 29 days
            - Leap year validation

            This agent ONLY evaluates leap year rules.

            This agent does NOT:
            - Calculate dates or calendars
            - Compute age
            - Analyze historical calendars
            - Predict future calendars

            Example queries:
            - "Is 2024 a leap year?"
            - "Check leap year for 1900"
            - "Does 2000 have 29 days in February?"
            - "Is this year a leap year?"
            - "Leap year check"
            - "Verify leap year status"
            - "Is 2100 a leap year?"
            - "Does this year have an extra day?"
            - "Leap year validation"
            - "Check February length"
            """
        )


    def query(self, query: str) -> str:
        try:
            year = int("".join(c for c in query if c.isdigit()))
        except:
            return "Please provide a valid year."

        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            return f"{year} is a leap year."
        return f"{year} is not a leap year."

leap_year_agent = LeapYearAgent()
