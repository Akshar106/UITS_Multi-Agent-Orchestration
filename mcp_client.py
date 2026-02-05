import os
import requests

MCP_SERVER_URL = os.getenv(
    "MCP_SERVER_URL",
    "http://localhost:3333/mcp"
)

def call_mcp_tool(tool_name: str, input_data: dict) -> dict:
    payload = {
        "tool": tool_name,
        "input": input_data
    }

    response = requests.post(
        MCP_SERVER_URL,
        json=payload,
        timeout=15
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"MCP call failed: {response.text}"
        )

    return response.json().get("output", {})
