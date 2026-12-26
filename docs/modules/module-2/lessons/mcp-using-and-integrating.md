---
title: "MCP Lesson 1: What MCP is, and using existing servers"
description: "Module 2 lesson on the Model Context Protocol (MCP): hosts, clients and servers, the tools, resources and prompts a server offers, the two transports, how to add an existing server to a coding agent, and how to give a server's tools to a LangChain agent; with four practice questions."
type: Lesson
tags: [module-2, student-facing, lesson, mcp, tool-integration, langchain]
module: 2
status: draft
stale_after: "2027-06-01T00:00:00Z"
generated:
  by: "claude/fable-5-2"
  at: "2026-12-25T00:00:00Z"
sources:
  - id: mcp-spec
    resource: "https://modelcontextprotocol.io/specification/2026-07-28"
    title: "Model Context Protocol specification, revision 2026-07-28: overview, transports, tools"
    author: "team:modelcontextprotocol"
  - id: mcp-architecture
    resource: "https://modelcontextprotocol.io/docs/learn/architecture"
    title: "Model Context Protocol documentation: architecture overview (hosts, clients, servers, primitives)"
    author: "team:modelcontextprotocol"
  - id: opencode-mcp
    resource: "https://github.com/anomalyco/opencode/tree/v1.19.4/packages/web/src/content/docs"
    title: "OpenCode documentation at release 1.19.4 (the version in the class app): MCP servers, Permissions, CLI"
    author: "team:opencode"
  - id: opencode-mcp-v2
    resource: "https://opencode.ai/docs/mcp-servers/"
    title: "OpenCode documentation, version 2: MCP servers (for the differences from 1.19.4)"
    author: "team:opencode"
  - id: mesa-cli
    resource: "https://github.com/idss-mesa/cli"
    title: "MESA CLI image: build files (the OpenCode version and the MCP servers the class app configures)"
    author: "team:idss-mesa"
  - id: langchain-mcp
    resource: "https://docs.langchain.com/oss/python/langchain/mcp"
    title: "LangChain documentation: Model Context Protocol (MCP), with its Connections and Tools pages"
    author: "team:langchain-ai"
  - id: langchain-mcp-adapters
    resource: "https://github.com/langchain-ai/langchain-mcp-adapters"
    title: "langchain-mcp-adapters: README (the notice that the package is no longer maintained)"
    author: "team:langchain-ai"
---

# MCP Lesson 1: What MCP is, and using existing servers

**You will:** be able to say what the Model Context Protocol (MCP) standardizes, name the three participants in an MCP connection, add an existing MCP server to an agent application, and give a server's tools to an agent you build in code.

**You need:** [Chapter 2: Tool Integration Architecture](../foundational-concepts.md#chapter-2-tool-integration-architecture) of the Module 2 lesson, for what a tool name, a tool description and an input schema are.

!!! warning "Draft: written from the documentation, not from a run"

    This lesson was written on December 25, 2026 from the MCP specification
    (revision 2026-07-28) and from the documentation of OpenCode (release
    1.19.4, the version in the class app) and LangChain as they read on
    that day. Nobody has yet added an MCP server to the class app, MESA
    Paseo Sandbox, or run this page's code with the course model. A command or a configuration key may differ in the version
    you have. If it does, the tool's own documentation is right and this
    page is wrong.

!!! info "In CS 491 and CS 591"

    This lesson is reading. The questions under *Check your understanding*
    are ungraded practice. See Canvas for what is assigned and when it is
    due.

## The idea in one sentence

MCP is a common protocol between an AI application and the programs that give it tools and data, so that a tool written once can be used by any application that speaks the protocol.

## The lesson

### The problem MCP solves

In Chapter 2 you gave an agent a tool by writing a Python function and passing it to `create_agent`. The tool lived inside your program, and only your program could use it. A second agent, in another framework or another language, needed the same tool written again.

MCP moves the tool out of the agent's program and into a separate program, an **MCP server**. The agent's application connects to the server, asks what tools it has, and calls them. Anthropic published the protocol in November 2024. Its specification is revised by date; this lesson follows revision 2026-07-28.

What the model sees does not change. An MCP tool has the same three parts as the tools of Chapter 2: a name, a description and an input schema. The model still reads the description to decide when to call the tool. What changes is who wrote that description and where the tool's code runs. Both matter in [MCP Lesson 2](mcp-trusting-servers.md).

### Three participants

| Participant | What it is | Example |
| :-- | :-- | :-- |
| **Host** | The AI application the person uses. It manages one or more MCP clients | A coding agent such as OpenCode; an agent you write with LangChain |
| **Client** | The part of the host that holds the connection to one server. A host creates one client for each server | Created for you by the host or by a library |
| **Server** | A program that provides tools and context to clients | A server for a file system, an issue tracker or a weather service |

The word "server" does not mean a machine on the internet. Many MCP servers are small programs that the host starts on your own computer.

### What a server offers

A server can offer three kinds of thing. They differ in who decides to use them.

| Feature | What it is | Who decides to use it |
| :-- | :-- | :-- |
| **Tools** | Functions that the application can invoke to perform actions | The model |
| **Resources** | Data that gives the application context, such as the contents of a file | The application |
| **Prompts** | Reusable templates for an interaction with the model | The person |

Most servers you meet offer tools, and this lesson is about tools. A client can also answer a server's request for more information from the person, which the specification calls *elicitation*. Revision 2026-07-28 deprecates three older features (sampling, roots and logging), so a tutorial that builds on them was written for an earlier revision.

### How a tool call travels

The client and the server exchange JSON-RPC messages. Two requests carry almost everything an agent does with a tool:

1. `tools/list`: the client asks the server for its tools. The server answers with each tool's `name`, `description` and `inputSchema`. A tool may also have a `title`, an `outputSchema` and `annotations`, which are hints such as "this tool only reads".
2. `tools/call`: the client sends a tool name and its arguments. The server runs the tool and returns the result.

The host puts the listed tools in front of the model in the way Chapter 2 describes. When the model produces a tool call, the host sends `tools/call` through the client, and the result comes back to the model as an observation. The ReAct loop is the same loop.

### Two transports

A transport is how the messages get from client to server. The specification defines two.

| Transport | How it works | Where you meet it |
| :-- | :-- | :-- |
| **stdio** | The client starts the server as a subprocess on the same machine. Messages go through the server's standard input and standard output | Local servers: files, a local database, a command-line tool |
| **Streamable HTTP** | The server is at a URL. The client sends each message as an HTTP POST, and the server answers with JSON or with a stream | Remote servers run by a company or by your own team |

Two consequences follow. A stdio server runs on your machine with your account's permissions, so it can do what you can do. A Streamable HTTP server runs somewhere else, so what you send it leaves your machine. An older transport, HTTP+SSE, has been deprecated since revision 2025-03-26.

### Using an existing server in an agent application

Agent applications that are MCP hosts let you add a server in their configuration. The steps are the same in each: name the server, say how to reach it (a command to start, or a URL), and check that it connected.

OpenCode is the agent you used in the [Work in MESA Paseo](../../../start-here/mesa-paseo.md) tutorial. The class app has OpenCode 1.19.4, and the forms below are that version's. Each server is an entry under `mcp` in a file named `opencode.json`: one in the project's folder, or the global one at `~/.config/opencode/opencode.json`. A local server has a `command`; a remote server has a `url`:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "everything": {
      "type": "local",
      "command": ["npx", "-y", "@modelcontextprotocol/server-everything"],
      "enabled": true
    },
    "context7": {
      "type": "remote",
      "url": "https://mcp.context7.com/mcp",
      "enabled": true
    }
  }
}
```

Two commands go with the file. `opencode mcp list` lists the configured servers and the connection status of each. `opencode mcp add` asks you questions and writes the entry for you.

The class app comes with several MCP servers already configured, among them one for the files of your work folder and one for the CyVerse Data Store. You have been using a host with third-party servers since the tutorial. The [MCP lab](../labs/mcp-server-lab.md) begins by reading them.

Three habits apply to every host, not only this one.

- **Add few servers.** Every tool's name, description and schema is text the model must read. The OpenCode documentation says that MCP servers add to the context, and recommends being careful about which ones you use. Chapter 2 explains why: the model chooses a tool by reading the descriptions in the registry.
- **Turn a server off instead of deleting it.** In OpenCode 1.19.4, `"enabled": false` keeps a server configured but not connected.
- **Keep approval on.** The specification says a person should always be able to deny a tool call. OpenCode 1.19.4 allows most actions by default, so an MCP tool runs without asking unless a rule says otherwise. A rule such as `"permission": {"context7_*": "ask"}` makes the agent wait for your decision before any tool of that server runs. The tutorial told you not to turn on *Auto accept permission prompts*. That advice matters more once the tools come from someone else.

!!! note "OpenCode version 2 writes this differently"

    OpenCode's website now documents version 2. There a server goes under
    `mcp.servers`, `"disabled": true` takes the place of `"enabled": false`,
    permission rules are a `permissions` list, and `opencode mcp add` takes
    the server's name and address on the command line. An example copied
    from the website may not work in version 1.19.4. Run
    `opencode --version` before you copy one.

### Integrating a server into an agent you write

When you build the agent yourself, your program is the host. LangChain connects to MCP servers through `MCPAdapter`, in the `langchain.mcp` namespace. The LangChain documentation says the namespace needs `langchain[mcp]>=1.4.0` and is in beta, so its API may change.

```python
from pathlib import Path

from langchain.agents import create_agent
from langchain.mcp import MCPAdapter


async def build_agent(llm):
    # A Path starts a local server over stdio. An https URL string would
    # reach a remote server over Streamable HTTP.
    async with MCPAdapter(Path("weather_server.py")) as adapter:
        tools = await adapter.list_tools()
        return create_agent(model=llm, tools=tools)
```

`list_tools()` sends `tools/list` and returns ordinary LangChain tools. From there the agent is the agent of the Module 2 lab: `llm` is the chat model you built there, and `tools` goes where your own `@tool` functions went. You can mix the two in one list.

To connect several servers, give the adapter a configuration instead of one target. Each tool's name is then prefixed with its server's key, so two servers that both have a tool named `search` stay apart:

```python
CONFIG = {
    "mcpServers": {
        "weather": {"command": "python", "args": ["/path/to/weather_server.py"]},
        "docs": {"url": "https://example.com/mcp"},
    }
}
```

The same LangChain page shows how to require a person's approval before a tool runs, with `HumanInTheLoopMiddleware`.

!!! note "An older package you will find in tutorials"

    Before `langchain.mcp`, the connection was made with a separate package,
    `langchain-mcp-adapters`, and its class `MultiServerMCPClient`. Its
    repository now says it is no longer actively maintained and that MCP
    support has moved into LangChain. Code that imports it still appears in
    many tutorials. Treat it as dated.

!!! note "This is not in the Module 2 lab"

    The [Module 2 lab notebook](../lab-notebook.md) defines its tools in
    Python and does not install the `mcp` extra. The code above is for
    reading. It has not been run with the course model. The
    [MCP lab](../labs/mcp-server-lab.md) connects a server to OpenCode, and
    lists this code as an optional extra.

## Read and watch { #read-and-watch }

- Model Context Protocol documentation: [Architecture overview](https://modelcontextprotocol.io/docs/learn/architecture){target=_blank}. Read the participants and the primitives.
- Model Context Protocol specification: [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools){target=_blank}. Read the `tools/list` and `tools/call` examples and the security considerations at the end.
- LangChain documentation: [Model Context Protocol (MCP)](https://docs.langchain.com/oss/python/langchain/mcp){target=_blank}.
- OpenCode documentation: [MCP servers](https://opencode.ai/docs/mcp-servers/){target=_blank}. The website describes version 2. The same page for the class app's version is in the [1.19.4 release](https://github.com/anomalyco/opencode/blob/v1.19.4/packages/web/src/content/docs/mcp-servers.mdx){target=_blank}.

## Check your understanding { #check-your-understanding }

Four practice questions. Commit to an answer, then open *Show answer and feedback*.

### Question 1

You add a file-system MCP server to a coding agent. Which statement names the three participants correctly?

A. The model is the host, the coding agent is the client, and the file system is the server.

B. The coding agent is the host, a client inside it holds the connection, and the file-system program is the server.

C. The coding agent is the client, your laptop is the host, and the model is the server.

D. The file-system program is the host, because it runs on your machine.

??? success "Show answer and feedback"

    **B is correct.** The host is the AI application the person uses. It creates one client for each server, and the server is the program that provides the tools.

    **A is incorrect.** The model is not a participant in the protocol. The host shows the model the tools and carries out the calls the model asks for.

    **C is incorrect.** "Host" names an application, not a machine, and the model is not a server.

    **D is incorrect.** Where a program runs does not make it the host. A local MCP server still serves a client.

### Question 2

A teammate says: "An MCP tool is a different kind of thing from the `@tool` functions in the lab, so the model has to be trained to use MCP." What is wrong with this?

A. Nothing. A model needs MCP support.

B. MCP tools have no description, so the model cannot choose among them.

C. The model sees a name, a description and an input schema in both cases. MCP changes where the tool runs and who wrote it, not what the model is shown.

D. MCP tools can only be used by coding agents, not by an agent built with `create_agent`.

??? success "Show answer and feedback"

    **C is correct.** The host turns the result of `tools/list` into the same kind of tool definition the model already reads. The protocol is between the host and the server.

    **A is incorrect.** The model needs to be able to call tools. It does not need to know the tool came over MCP.

    **B is incorrect.** A description is part of what `tools/list` returns, and the model chooses by it.

    **D is incorrect.** `MCPAdapter.list_tools()` returns tools that go straight into `create_agent`.

### Question 3

Which pairing of transport and consequence is right?

A. stdio: the server runs on your machine with your account's permissions.

B. stdio: what you send the server leaves your machine.

C. Streamable HTTP: the host starts the server as a subprocess.

D. Streamable HTTP: the server can read any file you can read.

??? success "Show answer and feedback"

    **A is correct.** With stdio the client starts the server as a local subprocess, so the server can do what your account can do.

    **B is incorrect.** That describes a remote server over Streamable HTTP.

    **C is incorrect.** That describes stdio. A Streamable HTTP server is reached at a URL.

    **D is incorrect.** A remote server sees only what the host sends it in a request. A local server is the one with your file permissions.

### Question 4

An agent that worked well with four tools starts choosing the wrong tool after you connect five more MCP servers. What is the most likely first thing to try?

A. Switch every server from stdio to Streamable HTTP.

B. Disable the servers the task does not need, so that fewer tool descriptions compete for the model's attention.

C. Turn off permission prompts, so the agent can try tools faster.

D. Rename the servers.

??? success "Show answer and feedback"

    **B is correct.** Every connected server adds tool names, descriptions and schemas to what the model reads. Fewer and clearer tools is the first remedy.

    **A is incorrect.** The transport does not change what the model reads.

    **C is incorrect.** Removing approval hides the problem and removes your chance to stop a wrong call.

    **D is incorrect.** A server's name can prefix its tool names, but the model chooses mainly by the descriptions.

## Next

- [MCP Lesson 2: Trusting a third-party MCP server](mcp-trusting-servers.md)
- [MCP Lesson 3: Building your own MCP server](mcp-building-servers.md)
- [MCP Lab: Inspect, build and connect an MCP server](../labs/mcp-server-lab.md), the hands-on part of the three lessons
