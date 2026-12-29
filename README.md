# fitness

Ask an AI assistant about your own step and calorie data: "How many steps did I take on June 1?"

This is a small [MCP](https://modelcontextprotocol.io) server that runs on your computer. It reads an export of your Google Health data and gives an assistant such as Claude one tool, `get_activity`, which returns the steps and active calories for a date.

## Set it up

You need [uv](https://docs.astral.sh/uv/getting-started/installation/), which also installs Python if you don't have it.

1. On this page, choose **Code**, then **Download ZIP**, and unzip it. Open a terminal in that folder and run:

   ```bash
   uv sync
   ```

2. Export your data from [Google Takeout](https://takeout.google.com). Choose **Deselect all**, then select only your Google Health or Fit data. Google emails you a link when the export is ready. Download it and unzip it.

3. Turn the export into one file the server can read. Put your own folder in the quotes:

   ```bash
   uv run parse_data.py "/path/to/Takeout"
   ```

   It tells you how many days it found. The result is `fit_data.json` in this folder.

No export yet? Use `uv run parse_data.py sample_export` to try it with three invented days in June 2026.

## Connect it to Claude

You don't start the server yourself. Claude does that when it needs it. In both cases below, replace `/path/to/fitness` with this folder's full path.

**Claude Code**

```bash
claude mcp add fitness -- uv --directory /path/to/fitness run server.py
```

**Claude Desktop**

Open **Settings > Developer > Edit Config**, add this to the file, then quit and reopen Claude:

```json
{
  "mcpServers": {
    "fitness": {
      "command": "uv",
      "args": ["--directory", "/path/to/fitness", "run", "server.py"]
    }
  }
}
```

On Windows, write the path with double backslashes, like `C:\\Users\\you\\fitness`. If Claude can't find `uv`, replace `"uv"` with its full path, which `which uv` (or `where uv` on Windows) prints.

Then ask something like "How many steps did I take on 2026-06-01?"

Any other MCP client works too: have it run `uv --directory /path/to/fitness run server.py`.

## Update your data

Takeout is a snapshot, so new days don't arrive by themselves. Export again and repeat step 3. You don't need to restart Claude.

## What it doesn't do

It only knows daily steps and active calories. Sleep, heart rate and workouts aren't read.

It expects files named like `steps_2026-06-01.csv` and `active_energy_burned_2026-06-01.csv`. If Google changes that format, `parse_data.py` needs updating.

## Privacy

Your export and `fit_data.json` stay on your computer, and `.gitignore` keeps them out of Git. When you ask a question, the day's numbers go to the assistant you're using, like anything else in that chat.

## Work on it

```bash
uv run python -m unittest discover tests
```

## License

[MIT](LICENSE)
