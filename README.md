# fitness

A local MCP (Model Context Protocol) server that gives AI agents natural-language access to your personal fitness data, sourced from a Google Takeout export.

## What it does

- Parses daily step counts and active energy burned (calories) out of a Google Takeout "Physical Activity" export
- Combines them into a single `fit_data.json`, keyed by date
- Serves that data through an MCP tool (`get_activity`) so an MCP-compatible agent (e.g. Claude Desktop, Claude Code) can answer questions like "how many steps did I take on 2026-06-01?" directly

## Setup

1. Install dependencies:

   ```bash
   uv sync
   ```

2. Export your data from [Google Takeout](https://takeout.google.com) (select Google Health / Fit data) and unzip it anywhere on disk. `activity_path` in `parse_data.py` is a hardcoded absolute path — update it to point at wherever you unzipped your export's `Physical Activity_GoogleData` folder (e.g. `Takeout 3/Google Health/Physical Activity_GoogleData`). If it's left pointing at the wrong location, `parse_data.py` will silently produce an empty `fit_data.json` with no error.

3. Parse the export into `fit_data.json`:

   ```bash
   uv run parse_data.py
   ```

4. Run the MCP server:

   ```bash
   uv run server.py
   ```

## Usage

Connect the running server to an MCP-compatible client, then call the `get_activity` tool with a date (`YYYY-MM-DD`) to get that day's steps and active energy burned.

## Privacy

The raw Google Takeout export and the derived `fit_data.json` contain personal health data and are excluded via `.gitignore` — never commit them.
