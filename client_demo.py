"""Connect to the sales pipeline MCP server and call its tools."""
import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = Path(__file__).with_name("pipeline_mcp_server.py")


def show(label: str, result) -> None:
    print(f"\n=== {label} ===")
    for block in result.content:
        text = getattr(block, "text", None)
        if text is None:
            print(block)
            continue
        try:
            print(json.dumps(json.loads(text), indent=2))
        except json.JSONDecodeError:
            print(text)


async def main() -> None:
    params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER)],
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            print("Tools exposed by the server:")
            for tool in tools.tools:
                print(f"- {tool.name}: {tool.description}")

            show("pipeline_status", await session.call_tool("pipeline_status", {}))
            show("city_revenue(Kolkata)", await session.call_tool("city_revenue", {"city": "Kolkata"}))
            show("city_revenue(Pune)", await session.call_tool("city_revenue", {"city": "Pune"}))
            show("top_orders(limit=2)", await session.call_tool("top_orders", {"limit": 2}))
            show("top_orders(limit=5)", await session.call_tool("top_orders", {"limit": 5}))


if __name__ == "__main__":
    asyncio.run(main())
