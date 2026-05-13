"""Module 08 — MCP: connect Claude to external tools via Model Context Protocol."""
import os, asyncio
from dotenv import load_dotenv
import anthropic
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()
client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


async def run_with_mcp_server(server_script: str, user_message: str):
    """
    Connect to a local MCP server, discover its tools, and let Claude use them.

    server_script: path to a Python MCP server (e.g. 'my_mcp_server.py')
    """
    server_params = StdioServerParameters(command="python", args=[server_script])

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # Discover tools exposed by the MCP server
            tools_result = await session.list_tools()
            tools = [
                {
                    "name": t.name,
                    "description": t.description,
                    "input_schema": t.inputSchema,
                }
                for t in tools_result.tools
            ]
            print(f"MCP tools available: {[t['name'] for t in tools]}\n")

            messages = [{"role": "user", "content": user_message}]

            while True:
                response = client.messages.create(
                    model="claude-sonnet-4-6",
                    max_tokens=1024,
                    tools=tools,
                    messages=messages,
                )

                if response.stop_reason == "end_turn":
                    print("Claude:", response.content[0].text)
                    break

                for block in response.content:
                    if block.type == "tool_use":
                        print(f"Calling MCP tool: {block.name}({block.input})")
                        tool_result = await session.call_tool(block.name, block.input)
                        messages.append({"role": "assistant", "content": response.content})
                        messages.append({
                            "role": "user",
                            "content": [
                                {
                                    "type": "tool_result",
                                    "tool_use_id": block.id,
                                    "content": str(tool_result.content),
                                }
                            ],
                        })
                        break


def demo_without_server():
    """Quick demo showing MCP tool-calling pattern without a running server."""
    print("=== MCP Pattern Demo (no live server) ===")
    print("MCP connects Claude to external tools via a standardized protocol.")
    print("Tools are discovered dynamically — Claude sees their schemas at runtime.\n")
    print("Typical flow:")
    print("  1. Start MCP server (filesystem, database, Kubernetes, Datadog, etc.)")
    print("  2. Claude discovers available tools via session.list_tools()")
    print("  3. Claude calls tools as needed to answer the user's question")
    print("  4. Results flow back through the MCP session\n")
    print("To run with a real server:")
    print("  asyncio.run(run_with_mcp_server('my_server.py', 'List files in /tmp'))\n")


if __name__ == "__main__":
    demo_without_server()
    # Uncomment to use with a real MCP server:
    # asyncio.run(run_with_mcp_server("my_mcp_server.py", "List files in the current directory"))
