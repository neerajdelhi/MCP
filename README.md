# Developer Tools MCP Server

An open-source MCP (Model Context Protocol) server built with Python that exposes useful developer tools to AI applications such as Claude Desktop and Cursor.

The project also demonstrates how to connect to your MCP server locally using `mcp-use`, discover available tools, and execute them programmatically.

## Features

- **Calculator tools**
  - Add two numbers.
  - Subtract two numbers.
- **Weather tool**
  - Search for a city.
  - Retrieve current weather information.
  - Check weather conditions against simple alert thresholds.
- **Local MCP client**
  - Connect to the MCP server using `mcp-use`.
  - List available tools.
  - Execute tools programmatically.
- **AI application integration**
  - Claude Desktop.
  - Cursor IDE.
- **Python environment management** using `uv`.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Programming language |
| MCP Python SDK | MCP server implementation |
| mcp-use | Local MCP client |
| uv | Python dependency and environment management |
| httpx | HTTP requests |
| Open-Meteo | Weather and geocoding API |

## Project Structure

```text
developer-tools-mcp/
│
├── config/
│   └── mcp_config.json
│
├── screenshots/
│   ├── claude/
│   └── cursor/
│
├── main.py
├── server.py
├── pyproject.toml
├── uv.lock
├── README.md
└── .gitignore
```

## Prerequisites

Before starting, install:

1. Python 3.12 or later.
2. Git.
3. uv.
4. Claude Desktop or Cursor (optional).

Install uv:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Verify installations:

```bash
python3 --version
git --version
uv --version
```

## 1. Clone the Repository

Clone the project:

```bash
git clone https://github.com/neerajdelhi/developer-tools-mcp.git
```

Move into the project directory:

```bash
cd developer-tools-mcp
```


## 2. Install Dependencies

Install all project dependencies:

```bash
uv sync
```

This command creates the virtual environment and installs the dependencies defined in `pyproject.toml` and `uv.lock`.

Activate the environment if you want:

```bash
source .venv/bin/activate
```

You can also execute commands using `uv run` without manually activating it.

## 3. Run the MCP Server

Start the MCP server:

```bash
uv run python server.py
```

The server uses the STDIO transport.

When running through STDIO, the server communicates with its MCP client through standard input and output. It may not display a normal web-server URL or terminal interface.

Stop the server with `Ctrl + C` when running it directly.

## 4. Available MCP Tools

### add_numbers

Adds two numbers.

Example arguments:

```json
{
  "a": 10,
  "b": 20
}
```

Expected result:

```text
30
```

### subtract_number

Subtracts the second number from the first.

Example arguments:

```json
{
  "a": 30,
  "b": 10
}
```

Expected result:

```text
20
```

### get_weather_alert

Retrieves current weather information for a city and checks predefined alert thresholds.

Example arguments:

```json
{
  "city": "Jaipur"
}
```

The result includes:
- Temperature.
- Humidity.
- Wind speed.
- Wind gusts.
- Precipitation.
- Rain probability.
- Threshold-based alerts.

Weather information is provided by Open-Meteo.

**Note:** These are application-defined threshold alerts, not official government weather warnings.

## 5. Connect to Claude Desktop

Open the Claude Desktop MCP configuration file.

On macOS:

```text
~/Library/Application Support/Claude/claude_desktop_config.json
```

Add the following configuration:

```json
{
  "mcpServers": {
    "developer-tools": {
      "command": "/Library/Frameworks/Python.framework/Versions/3.12/bin/uv",
      "args": [
        "--directory",
        "/Users/neerajsharma/development/python/mcp/developer-tools-mcp",
        "run",
        "server.py"
      ]
    }
  }
}
```

Find your uv executable:

```bash
which uv
```

Find your project directory:

```bash
pwd
```

Replace both example paths with your actual absolute paths.

Save the configuration and completely restart Claude Desktop.

Your developer tools MCP server should now be available in Claude.

### Claude Desktop Screenshots

Screenshots demonstrating the setup and connected tools will be available here:

```text
screenshots/claude/
```

## 6. Connect to Cursor

Open Cursor's MCP configuration file:

```text
~/.cursor/mcp.json
```

Add:

```json
{
  "mcpServers": {
    "developer-tools": {
      "command": "/Library/Frameworks/Python.framework/Versions/3.12/bin/uv",
      "args": [
        "--directory",
        "/Users/neerajsharma/development/python/mcp/developer-tools-mcp",
        "run",
        "server.py"
      ]
    }
  }
}
```

Replace the example paths with your actual paths.

Save the file and restart Cursor if necessary.

Open Cursor's MCP settings and verify that the server is connected.

### Cursor Screenshots

Screenshots demonstrating the setup will be available here:

```text
screenshots/cursor/
```

## 7. Run the MCP Server Locally Using mcp-use

This project also includes a local MCP client using `mcp-use`.

The client connects to the MCP server through STDIO, discovers available tools, and executes them.

### Check MCP configuration

Open:

```text
config/mcp_config.json
```

Example:

```json
{
  "mcpServers": {
    "developer-tools": {
      "command": "/Library/Frameworks/Python.framework/Versions/3.12/bin/uv",
      "args": [
        "--directory",
        "/Users/neerajsharma/development/python/mcp/developer-tools-mcp",
        "run",
        "server.py"
      ]
    }
  }
}
```

Update the paths for your computer.

### Run the local client

```bash
uv run python main.py
```

The client should:

1. Start a connection to the MCP server.
2. Discover the available tools.
3. Display the tool list.
4. Execute the calculator tool.
5. Execute the weather tool.
6. Display the results.

The local client does not require an LLM API key for these direct tool calls.

## 8. Troubleshooting

### MCP server is not connecting

Check:

- The project directory is correct.
- The `uv` executable path is correct.
- Dependencies are installed.
- Claude Desktop or Cursor has been restarted.
- The MCP configuration contains valid JSON.

### mcp-use RequestContext ImportError

Some versions of `mcp-use` may expect an older MCP SDK API.

If you encounter:

```text
ImportError: cannot import name 'RequestContext'
from 'mcp.shared.context'
```

Check the compatibility of your installed `mcp-use` version with MCP SDK v2.

This project's development environment may include a local compatibility patch. A manual edit inside `.venv` is not automatically included when cloning the Git repository. A reproducible compatibility fix must be applied during setup or incorporated into a compatible upstream release.

## 9. Contributing

Contributions are welcome!

1. Fork this repository.
2. Create a feature branch.
3. Implement your changes.
4. Test your implementation.
5. Submit a pull request.

Example:

```bash
git checkout -b feature/new-developer-tool
```

## 10. License

This project is open source. Add a `LICENSE` file before publishing and specify the license under which others may use, modify, and distribute the project.

## Author

**Neeraj Sharma**

GitHub: https://github.com/neerajdelhi

---

If you find this project useful, consider giving the repository a star on GitHub.