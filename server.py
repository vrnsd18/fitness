import json
from pathlib import Path

from mcp.server.fastmcp import FastMCP

DATA_FILE = Path(__file__).resolve().parent / "fit_data.json"

mcp = FastMCP("fitness")


@mcp.tool()
def get_activity(date: str):
    """Get steps and calories burned for a given date (YYYY-MM-DD)."""
    # read the file on every call, so a new export shows up without a restart
    if not DATA_FILE.exists():
        return "No fitness data yet. Run parse_data.py on a Google Takeout export first."
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    if date in data:
        return data[date]
    if not data:
        return "The fitness data file is empty. Run parse_data.py again."
    return f"No data for {date}. The data covers {min(data)} to {max(data)}."


if __name__ == "__main__":
    mcp.run()
