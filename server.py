import json
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("fitness")

with open("fit_data.json") as f:
    data = json.load(f)


@mcp.tool()
def get_activity(date: str):
    """Get steps and calories burned for a given date (YYYY-MM-DD)."""
    return data.get(date, "No data found for this date")


if __name__ == "__main__":
    mcp.run()