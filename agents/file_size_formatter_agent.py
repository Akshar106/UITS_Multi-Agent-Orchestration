from agents.base_agents import BaseAgent

class FileSizeFormatterAgent(BaseAgent):
    agent_type = "tool"
    is_embedding_based = False
    routing_priority = 3
    def __init__(self):
        super().__init__(
            name="FILE_SIZE_FORMATTER",
            description="""
            Converts raw file sizes expressed in bytes into
            human-readable units such as KB, MB, GB, or TB.

            This agent formats numeric byte values into a
            more readable size representation using
            standard base-1024 units.

            Use this agent when the user explicitly asks:
            - To convert bytes into KB, MB, GB, or TB
            - To format file sizes for readability
            - To display storage sizes in human-friendly form

            This agent ONLY formats numeric file size values.

            This agent does NOT:
            - Read actual files
            - Access file systems
            - Analyze storage usage
            - Convert between disk units and memory units
            - Validate file existence

            If the user intent involves file access or storage analysis,
            this agent should NOT be used.

            Example queries:
            - "Convert 1048576 bytes"
            - "Format file size 5000000"
            - "Pretty print this file size"
            - "Convert bytes to MB"
            - "Human readable size for 2048 bytes"
            - "Display file size nicely"
            - "What is 1073741824 bytes in GB?"
            - "Readable format for file size"
            - "Convert this byte size"
            - "Format storage size"
            """
        )

    def query(self, query: str) -> str:
        try:
            size = float("".join(c for c in query if c.isdigit()))
        except:
            return "Please provide file size in bytes."

        for unit in ["bytes", "KB", "MB", "GB", "TB"]:
            if size < 1024:
                return f"{size:.2f} {unit}"
            size /= 1024

file_size_formatter_agent = FileSizeFormatterAgent()
