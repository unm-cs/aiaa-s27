"""List an MCP server's tools and call one of them, with no model involved.

CS 491 / CS 591, Module 2, MCP lab. Run it next to weather_server.py:

    .venv/bin/python inspect_server.py
    .venv/bin/python inspect_server.py get_alerts '{"state": "NM"}'

With no arguments it lists the tools. With a tool name, and its arguments as
JSON, it also calls that tool and prints what comes back.
"""

import json
import os
import sys

import anyio
from mcp import Client, StdioServerParameters
from mcp.types import TextContent

SERVER = StdioServerParameters(
    command=sys.executable,  # the Python that is running this script
    args=["weather_server.py"],
    # Part B, step 7: remove the "# " from the next line.
    # env={"LAB_USER_AGENT": os.environ.get("LAB_USER_AGENT", "")},
)


def read_command_line() -> tuple[str | None, dict]:
    """Return the tool name and its arguments, or (None, {}) to only list."""
    if len(sys.argv) < 2:
        return None, {}
    try:
        arguments = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
    except json.JSONDecodeError as exc:
        sys.exit(f"The arguments are not valid JSON ({exc}). Write them in single quotes.")
    if not isinstance(arguments, dict):
        sys.exit("The arguments must be a JSON object, in braces.")
    return sys.argv[1], arguments


async def main(name: str | None, arguments: dict) -> None:
    # Entering the block starts the server as a subprocess and connects to it.
    # Leaving the block stops it.
    async with Client(SERVER) as client:
        print("protocol version:", client.protocol_version)

        listed = await client.list_tools()  # the tools/list request
        print(f"{len(listed.tools)} tool(s)")
        for tool in listed.tools:
            print()
            print("name:", tool.name)
            print("description:", tool.description)
            print("input schema:", json.dumps(tool.input_schema, indent=2))

        if name is None:
            return

        print()
        print(f"calling {name} with {arguments}")
        try:
            result = await client.call_tool(name, arguments)  # the tools/call request
        except Exception as exc:
            # The server answered with a protocol error, not with a tool result.
            print("the call raised:", type(exc).__name__, exc)
            return
        print("is_error:", result.is_error)
        for block in result.content:
            if isinstance(block, TextContent):
                print(block.text)


if __name__ == "__main__":
    tool_name, tool_arguments = read_command_line()
    try:
        anyio.run(main, tool_name, tool_arguments)
    except Exception as exc:
        # The server did not start, or it stopped before it answered.
        sys.exit(
            f"The connection to the server failed: {exc!r}\n"
            "Look above this line for a Python error from weather_server.py."
        )
