import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

BASE_DIR = Path(__file__).resolve().parent.parent

SERVER_PARAMS = StdioServerParameters(
    command=sys.executable,
    args=["-m", "mcp_server.server"],
    cwd=str(BASE_DIR)
)


async def discover_tools():
    async with stdio_client(SERVER_PARAMS) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            result = await session.list_tools()

            return result.tools


async def call_mcp_tool(tool_name, arguments=None):

    async with stdio_client(SERVER_PARAMS) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            result = await session.call_tool(
                tool_name,
                arguments=arguments or {}
            )

            if result.isError:
                raise RuntimeError(str(result.content))

            return "\n".join(
                item.text
                for item in result.content
                if item.type == "text"
            )


async def main():

    print("=== MCP TOOL DISCOVERY ===")

    tools = await discover_tools()

    for tool in tools:
        print("Tool:", tool.name)
        print("Description:", tool.description)

    print("\n=== MCP TOOL CALLING ===")

    result = await call_mcp_tool(
        "check_equipment",
        {"name": "ESP32"}
    )

    print(result)


if __name__ == "__main__":
    asyncio.run(main())
