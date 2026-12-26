---
title: "MCP Lesson 3: Building your own MCP server"
description: "Module 2 lesson on writing an MCP server for an API: designing tools for a model, a small server for a public API, what changes for a private API, testing, generating a server from OpenAPI, and the pluses and minuses of each SDK, framework and language; with four practice questions."
type: Lesson
tags: [module-2, student-facing, lesson, mcp, tool-design, sdk, api]
module: 2
status: draft
stale_after: "2027-06-01T00:00:00Z"
generated:
  by: "claude/fable-5-2"
  at: "2026-12-25T00:00:00Z"
sources:
  - id: mcp-build-server
    resource: "https://modelcontextprotocol.io/docs/develop/build-server"
    title: "Model Context Protocol documentation: Build an MCP server (the weather server, in eight languages)"
    author: "team:modelcontextprotocol"
  - id: mcp-sdks
    resource: "https://modelcontextprotocol.io/docs/sdk"
    title: "Model Context Protocol documentation: SDKs (the official SDKs and their tiers)"
    author: "team:modelcontextprotocol"
  - id: mcp-python-sdk
    resource: "https://github.com/modelcontextprotocol/python-sdk"
    title: "MCP Python SDK: README and VERSIONING.md (version 2)"
    author: "team:modelcontextprotocol"
  - id: mcp-typescript-sdk
    resource: "https://github.com/modelcontextprotocol/typescript-sdk"
    title: "MCP TypeScript SDK: README (version 2)"
    author: "team:modelcontextprotocol"
  - id: mcp-go-sdk
    resource: "https://github.com/modelcontextprotocol/go-sdk"
    title: "MCP Go SDK: README"
    author: "team:modelcontextprotocol"
  - id: fastmcp
    resource: "https://gofastmcp.com/integrations/openapi"
    title: "FastMCP documentation: OpenAPI integration, Welcome, and Installation"
    author: "team:prefect"
  - id: mcp-spec
    resource: "https://modelcontextprotocol.io/specification/2026-07-28"
    title: "Model Context Protocol specification, revision 2026-07-28: transports, tools, authorization, security best practices"
    author: "team:modelcontextprotocol"
  - id: mcp-inspector
    resource: "https://modelcontextprotocol.io/docs/tools/inspector"
    title: "Model Context Protocol documentation: MCP Inspector"
    author: "team:modelcontextprotocol"
---

# MCP Lesson 3: Building your own MCP server

**You will:** be able to design the tools of an MCP server for an API, read and write a small server in Python, say what changes when the API is private, and choose an SDK, framework and language for a server with reasons.

**You need:** [MCP Lesson 1](mcp-using-and-integrating.md) and [MCP Lesson 2](mcp-trusting-servers.md). You are now the third party of Lesson 2: someone else will decide whether to trust what you build.

!!! warning "Draft: the code has not been run"

    This lesson was written on December 25, 2026 from the MCP documentation
    and the SDK repositories as they read on that day (Python SDK 2.4,
    specification revision 2026-07-28). The two code examples follow the
    official tutorial's pattern, but nobody has run them, in the class app
    or anywhere else. The comparison of languages and frameworks mixes facts
    from the sources with this course's judgement. The text says which is
    which.

!!! info "In CS 491 and CS 591"

    This lesson is reading. The questions under *Check your understanding*
    are ungraded practice. See Canvas for what is assigned and when it is
    due.

## The idea in one sentence

An MCP server is a small adapter between an API and a model, and most of the work is deciding which few tools the model should see, not writing protocol code.

## The lesson

### When to build one

Build a server when an agent needs something that no server you trust already offers, or when the thing is yours: your lab's database, your group's API, a script only your team has. Before you start, look for a server published by the service itself. Lesson 2's first check favours it over one you maintain alone.

### Design the tools for the model

An API is designed for a programmer, who reads the documentation once and writes code that calls ten endpoints in the right order. A tool is read by a model on every turn. That difference sets four rules.

| Rule | What it means |
| :-- | :-- |
| **Tools follow tasks, not endpoints** | One tool, `find_open_issues(project)`, is better than three tools that mirror `GET /projects`, `GET /issues` and `GET /issues/{id}` and leave the model to chain them |
| **Few tools** | Every tool's description is in the model's context whether or not it is used. Lesson 1 gave the cost |
| **The description is the interface** | Say what the tool does, when to use it and what it returns. Describe each argument, with its format and an example. This is Chapter 2's lesson on tool descriptions, written for readers you will never meet |
| **Return little, and return it structured** | Send back the fields the model needs, not the API's whole response. A long result fills the context |

The FastMCP documentation makes the first rule in a warning on its own page for generating servers. It says models perform significantly better with well-designed and curated MCP servers than with servers converted automatically from an OpenAPI description.

### A server for a public API

The official Python SDK turns a typed Python function into a tool. The type hints become the input schema, and the docstring becomes the description. This example follows the pattern of the official *Build an MCP server* tutorial, which uses the US National Weather Service API. That API needs no key.

```python
from typing import Annotated

import httpx2
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import Field

mcp = MCPServer("weather")

NWS_API_BASE = "https://api.weather.gov"
HEADERS = {"User-Agent": "course-weather-example/0.1", "Accept": "application/geo+json"}


@mcp.tool()
async def get_alerts(
    state: Annotated[str, Field(min_length=2, max_length=2, description="Two-letter US state code, for example NM")],
) -> str:
    """List the active weather alerts for one US state.

    Use this when the user asks about current warnings or watches.
    Returns one line for each alert: the event, the area and the severity.
    """
    url = f"{NWS_API_BASE}/alerts/active/area/{state.upper()}"
    async with httpx2.AsyncClient() as client:
        try:
            response = await client.get(url, headers=HEADERS, timeout=30.0)
            response.raise_for_status()
        except Exception as exc:
            raise ToolError(f"The weather service could not be reached: {exc}") from exc
    alerts = [f["properties"] for f in response.json()["features"]]
    if not alerts:
        return f"No active alerts for {state.upper()}."
    return "\n".join(f"{a['event']} | {a['areaDesc']} | {a['severity']}" for a in alerts[:20])


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Read it against the four rules. There is one tool for one task. The argument has a length limit and a description. The result is three fields for each alert, capped at twenty alerts, and not the API's full response. A failure is raised as a tool error, so the model receives an observation it can act on, in place of a crash. The specification reports such failures inside the tool result, marked `isError`.

`httpx2` is the HTTP client the SDK itself depends on, so the tutorial uses it without installing anything more. The tutorial sets up the project with `uv init` and `uv add "mcp[cli]"`, and requires Python 3.11 or later and version 2.4.0 or later of the SDK.

!!! warning "Never write to standard output in a stdio server"

    A stdio server's standard output is the channel for protocol messages.
    The specification says a server must not write anything there that is
    not a valid MCP message. A `print()` puts a line there that no client
    can read. When the files of the [MCP lab](../labs/mcp-server-lab.md)
    were run, the Python SDK's client reported such a line as an error and
    carried on. Another host may drop the connection. Send log lines to
    standard error.

### What changes for a private API

A private API has credentials and data that are not public. The protocol code stays the same. Five things change around it.

| Concern | What to do |
| :-- | :-- |
| **Where the credential comes from** | For a stdio server, read it from the environment. The specification says a stdio server should take credentials from the environment. Never put it in the code, in a tool description or in a tool result |
| **Whose credential it is** | For a server over HTTP that several people use, each person signs in. The specification bases authorization on OAuth 2.1. It also forbids *token passthrough*: a server must not accept a token that was not issued for it and forward that token to the API behind it |
| **How much the credential can do** | Ask for a read-only token first. A tool that changes or deletes something is a separate decision, and it should carry the annotation that says it is destructive, so a host can ask the person first |
| **What the model can send** | Validate every argument as if a stranger wrote it. The model may have been steered by text from a document or from another tool. Build queries from parameters, never by pasting an argument into a query string or a shell command |
| **Where the result goes** | A tool result goes into the model's context. With a model hosted by a provider, the result is sent to that provider. With a local model, it stays on the machine that runs the model. Decide which data may leave before you write the tool |

The private version of the example differs in two lines:

```python
import os

API_TOKEN = os.environ["LAB_API_TOKEN"]          # set by the host's configuration
HEADERS = {"Authorization": f"Bearer {API_TOKEN}"}
```

The host supplies the variable when it starts the server. In OpenCode that is the server's `environment` block, written as `{env:LAB_API_TOKEN}` so that the secret itself is not in the file.

### Test it before an agent uses it

Test the server with no model in the loop first. The MCP Inspector lists your tools as a host will see them and lets you call each one by hand. The Python SDK's command-line tool opens it for a server file:

```sh
uv run mcp dev server.py
```

In the class app, the Inspector's web page cannot be reached from your browser. The [MCP lab](../labs/mcp-server-lab.md) uses a short Python client that does the same two things: it lists the tools and calls one.

Check three things. Each description reads clearly to someone who has not seen the code. A wrong argument returns an error the model could act on. A normal result is short. Then connect the server to an agent as in Lesson 1 and watch which tool the model chooses. A wrong choice is usually a description to fix. The SDK's documentation also describes calling a server from `pytest` in memory, which suits automated tests.

### Generating a server from an OpenAPI description

If the API has an OpenAPI description, a framework can turn it into a server. FastMCP's `FastMCP.from_openapi()` does this, and by default every endpoint becomes a tool. Its documentation recommends this for bootstrapping and prototyping, and warns against mirroring an API to a model. A generated server breaks the first two design rules by construction: tools follow endpoints, and there are many. Use generation to get a first version quickly. Then cut the tools down to the tasks an agent needs and rewrite the descriptions.

### Choosing an SDK, a framework and a language

The MCP documentation lists official SDKs in three tiers, by feature completeness, protocol support and maintenance commitment.

| Tier | Languages |
| :-- | :-- |
| 1 | TypeScript, Python, C#, Go, Rust, Ruby, Swift |
| 2 | Java |
| 3 | PHP, Kotlin |

The tier is a fact you can check on the day you choose. The pluses and minuses below are this course's reading of the sources and of how these languages are generally used.

| Option | Pluses | Minuses |
| :-- | :-- | :-- |
| **Python, official SDK** (`mcp`) | Schemas come from type hints and docstrings, so a tool is a few lines. It is the language of this course's labs and of most data and machine-learning libraries. Version 2 supports the current specification | The person who runs the server needs Python and the dependencies installed. A stdio server starts an interpreter for each session. Version 2 renamed parts of version 1, so older examples need changes |
| **Python, FastMCP** | A framework from Prefect with more built in: generation from OpenAPI, a client, authentication. Its early API became the high-level API of the official SDK, so the two read alike | It is a second project to track beside the SDK, with its own release line (version 4 at the time of writing). More features mean more dependencies to trust |
| **TypeScript, official SDK** | Tier 1, and its `main` branch implements the current specification. Schemas are written with a schema library such as Zod. Servers are commonly published to npm and started with `npx`, which many hosts' examples assume. It runs on Node.js, Bun and Deno | The person who runs it needs a JavaScript runtime. An npm package brings a large dependency tree, which is Lesson 2's supply-chain concern. Version 2 split the SDK into new packages, so older examples import a package that is now the previous line |
| **Go, official SDK** | Maintained in collaboration with Google. It compiles to one binary with no runtime to install, starts quickly and suits a server that many people download | More code for each tool than in Python. Few data-science libraries. It helps less if your API's client library exists only in Python |
| **Rust, official SDK** (`rmcp`) | One binary, low memory use, and strong guarantees from the compiler | The steepest learning curve here. The tutorial requires a recent compiler |
| **C#, Java, Kotlin, Swift, Ruby, PHP** | The right choice when the system you are wrapping, or the team that will maintain the server, already uses that language | Check the tier and the protocol revision. On the day this lesson was written, the Java and Kotlin tabs of the official tutorial stated the earlier revision 2025-11-25 |
| **No SDK: write the JSON-RPC yourself** | No dependencies, and you see every message. A good exercise for understanding the protocol | You maintain protocol changes yourself. Revision 2026-07-28 removed protocol-level sessions and deprecated three features, and each such change becomes your work |
| **A no-code or low-code platform** | Some automation platforms can publish a workflow as an MCP server. The [Module 1 reading on automation frameworks](../../module-1/readings/automation-and-multi-agent-frameworks.md) mentions this for n8n. No protocol code to write | You get the platform's limits and its data path: what [Lesson 2 of Module 1](../../module-1/lessons/the-automation-ecosystem.md) says about data governance applies. Less control over descriptions and schemas |

Five questions settle most choices.

1. **What language is the API's client library in?** Wrapping a Python library from Go means writing the client again.
2. **Who will run the server, and what do they have installed?** A classmate with Python, a colleague with only Node.js, or a stranger with nothing: the answer points to `uv`, `npx` or a compiled binary. A container works for all three, at the cost of needing a container runtime.
3. **Local or remote?** A stdio server is started for each session, so start-up time and memory count. A remote server over HTTP runs once, and authorization becomes your work.
4. **How current must it be?** Choose a Tier 1 SDK if you need the newest revision's features. Any SDK will do for a few simple tools.
5. **Who maintains it next year?** Choose the language that person knows. A server nobody updates becomes a dependency nobody checks.

For this course the default is Python with the official SDK, because the labs are in Python and the code is the shortest to read. That is a reason for a classroom. Your own project may answer the five questions differently.

## Read and watch { #read-and-watch }

- Model Context Protocol documentation: [Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server){target=_blank}. Read the Python tab in full, then skim one other language's tab and compare the amount of code.
- Model Context Protocol documentation: [SDKs](https://modelcontextprotocol.io/docs/sdk){target=_blank}, for the tiers.
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk){target=_blank}: the README.
- FastMCP documentation: [OpenAPI integration](https://gofastmcp.com/integrations/openapi){target=_blank}. Read the warning at the top.

## Check your understanding { #check-your-understanding }

Four practice questions. Commit to an answer, then open *Show answer and feedback*.

### Question 1

Your group's sample-tracking API has forty endpoints. An agent needs to answer "which samples from this site are still waiting for analysis?". Which server design fits the lesson?

A. Generate forty tools from the OpenAPI description and let the model work out the sequence.

B. Write one tool, `find_pending_samples(site)`, that makes the calls it needs and returns the sample identifiers and their dates.

C. Write one tool, `call_api(method, path, body)`, that can reach any endpoint.

D. Write no tools, and paste the API documentation into the system prompt.

??? success "Show answer and feedback"

    **B is correct.** The tool follows the task, the description can say exactly when to use it, and the result is small.

    **A is incorrect.** Forty descriptions fill the context, and the model must chain endpoints that a programmer would chain once in code. This is the case the FastMCP documentation warns about.

    **C is incorrect.** A tool that can do anything has a description that helps with nothing, and it removes every limit on what the model can send to the API.

    **D is incorrect.** Documentation in the prompt gives the model no way to act.

### Question 2

Your stdio server works when you call it from the Inspector. After you add `print("starting request")` inside a tool to debug it, the host reports that the connection failed. Why?

A. The Inspector and the host use different protocol revisions.

B. `print()` writes to standard output, which a stdio server may use only for protocol messages.

C. A tool may not contain more than one statement before its `return`.

D. The host blocks any tool that logs.

??? success "Show answer and feedback"

    **B is correct.** The client reads the server's standard output as messages. A stray line there corrupts the stream. Log to standard error.

    **A is incorrect.** Nothing in the change touches the protocol revision.

    **C is incorrect.** There is no such rule.

    **D is incorrect.** Logging to standard error is allowed by the specification.

### Question 3

You are wrapping a private API for a stdio server that only you run. Where should the API token come from?

A. A constant at the top of `server.py`, so the server is self-contained.

B. An argument of each tool, so the model supplies it.

C. An environment variable that the host sets when it starts the server.

D. The tool's description, so the host can display it.

??? success "Show answer and feedback"

    **C is correct.** The specification tells stdio servers to take credentials from the environment, and the secret stays out of the code and out of the model's context.

    **A is incorrect.** A token in the source is a token in the repository.

    **B is incorrect.** An argument the model supplies is in the model's context and in every trace.

    **D is incorrect.** A description is sent to every client and read by the model.

### Question 4

A colleague will distribute an MCP server to field staff whose laptops have no Python and no Node.js, and who cannot install either. The server wraps a simple HTTP API. Which choice fits, and why?

A. Python with the official SDK, because it has the shortest code.

B. TypeScript, because most examples use `npx`.

C. Go or Rust, because each compiles to a single binary that needs no runtime on the laptop.

D. It does not matter. Every MCP server runs anywhere.

??? success "Show answer and feedback"

    **C is correct.** The second of the five questions decides this one: who runs the server and what they have installed. A compiled binary needs nothing else.

    **A is incorrect.** Short code is a plus for the author, and these users cannot install Python.

    **B is incorrect.** `npx` needs Node.js.

    **D is incorrect.** The protocol is the same everywhere, but each server still needs its own runtime.

## Next

- [MCP Lab: Inspect, build and connect an MCP server](../labs/mcp-server-lab.md), where you write a server and connect it to an agent
- [Module 2 Activities](../activities.md)
- [Module 5: Foundational Concepts](../../module-5/foundational-concepts.md), for the security lists Lesson 2 introduced
