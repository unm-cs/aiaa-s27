"""A small MCP server for the US National Weather Service API.

CS 491 / CS 591, Module 2, MCP lab. A host starts this file over stdio:

    .venv/bin/python weather_server.py

Standard output carries MCP messages only. Log with log(), never with print().
"""

import os
import sys
from typing import Annotated

import httpx2
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import Field

mcp = MCPServer("weather")

NWS_API_BASE = "https://api.weather.gov"
MAX_ALERTS = 20

# A setting that the host passes in the environment, the way it would pass an
# API token. An unset or empty variable falls back to the default.
USER_AGENT = os.environ.get("LAB_USER_AGENT") or "mcp-lab-weather/0.1"


def log(message: str) -> None:
    """Write one log line to standard error."""
    print(message, file=sys.stderr, flush=True)


async def get_json(url: str, what: str) -> dict:
    """GET a URL from the weather service and return the decoded JSON.

    `what` names the thing asked for, for the error message the model reads.
    """
    headers = {"User-Agent": USER_AGENT, "Accept": "application/geo+json"}
    async with httpx2.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers, timeout=30.0)
            response.raise_for_status()
        except Exception as exc:
            log(f"request failed: {url}: {exc!r}")
            raise ToolError(
                f"The weather service did not return {what}. Check the arguments, or try again later."
            ) from exc
    return response.json()


@mcp.tool()
async def get_alerts(
    state: Annotated[
        str,
        Field(
            min_length=2,
            max_length=2,
            pattern="^[A-Za-z]{2}$",
            description="Two-letter US state code, for example NM",
        ),
    ],
) -> str:
    """List the active weather alerts for one US state.

    Use this when the user asks about current weather warnings, watches or
    advisories in a state. Returns one line for each alert, with the event,
    the area and the severity, or a sentence saying there are none.
    """
    code = state.upper()
    data = await get_json(f"{NWS_API_BASE}/alerts/active/area/{code}", f"alerts for {code}")
    alerts = [feature["properties"] for feature in data.get("features", [])]
    if not alerts:
        return f"No active alerts for {code}."
    # The service sends some fields as null, so `or` supplies the fallback.
    lines = [
        f"{a.get('event') or 'Unknown'} | {a.get('areaDesc') or 'Unknown'} | {a.get('severity') or 'Unknown'}"
        for a in alerts[:MAX_ALERTS]
    ]
    if len(alerts) > MAX_ALERTS:
        lines.append(f"({len(alerts) - MAX_ALERTS} more alerts not shown)")
    return "\n".join(lines)


# Part B, step 5: your own tool goes here.


if __name__ == "__main__":
    log(f"weather server starting; User-Agent is {USER_AGENT!r}")
    mcp.run(transport="stdio")
