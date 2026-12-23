
import asyncio

from mcp_use import MCPClient


async def main():

    # 1. Configure MCP client
    client = MCPClient.from_config_file(
        "config/mcp_config.json"
    )

    try:
        # 2. Start local MCP server connections
        await client.create_all_sessions()

        # 3. Get our server session
        session = client.get_session("developer-tools")

        # 4. Discover available tools
        tools = await session.list_tools()

        print("\nAvailable MCP Tools:")

        for tool in tools.tools:
            print(f"- {tool.name}: {tool.description}")

    finally:
        # 5. Close connections
        if client.sessions:
            await client.close_all_sessions()


if __name__ == "__main__":
    asyncio.run(main())
