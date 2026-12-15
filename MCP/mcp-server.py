import requests
import os

from dotenv import load_dotenv
from mcp.server.mcpserver import MCPServer

load_dotenv(override=True)

# Create MCP Server
mcp = MCPServer("Railway-Server")


# Tool: Get Train Schedule
@mcp.tool()
def get_train_schedule(train_number: str) -> dict:

    """Get the complete timetable of an Indian railway train."""

    url = f"https://api.railradar.in/v1/trains/{train_number}"

    headers = {
        "Authorization": f"Bearer {os.getenv('RAILRADAR_API_KEY')}"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        return {"error": str(e)}


# Start MCP Server
if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="127.0.0.1",
        port=8000
    )