---
title: "MCP Lesson 2: Trusting a third-party MCP server"
description: "Module 2 lesson on deciding whether to connect an MCP server that someone else wrote: what a server can do to you, what a registry listing does and does not verify, eight checks to make before connecting, and a trust record to keep; with four practice questions."
type: Lesson
tags: [module-2, student-facing, lesson, mcp, security, supply-chain, trust]
module: 2
status: draft
stale_after: "2027-06-01T00:00:00Z"
generated:
  by: "claude/fable-5-2"
  at: "2026-12-25T00:00:00Z"
sources:
  - id: mcp-security
    resource: "https://modelcontextprotocol.io/specification/latest/basic/security_best_practices"
    title: "Model Context Protocol specification: Security Best Practices (revision 2026-07-28)"
    author: "team:modelcontextprotocol"
  - id: mcp-spec
    resource: "https://modelcontextprotocol.io/specification/2026-07-28"
    title: "Model Context Protocol specification, revision 2026-07-28: key principles, tools, authorization"
    author: "team:modelcontextprotocol"
  - id: mcp-registry
    resource: "https://modelcontextprotocol.io/registry/about"
    title: "The MCP Registry: about (what it hosts and what it verifies)"
    author: "team:modelcontextprotocol"
  - id: mcp-servers-repo
    resource: "https://github.com/modelcontextprotocol/servers"
    title: "modelcontextprotocol/servers: README (the reference servers)"
    author: "team:modelcontextprotocol"
  - id: mcp-connect-local
    resource: "https://modelcontextprotocol.io/docs/develop/connect-local-servers"
    title: "Model Context Protocol documentation: Connect to local MCP servers, and Connect to remote MCP servers"
    author: "team:modelcontextprotocol"
  - id: owasp-agentic
    resource: "https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/"
    title: "OWASP Top 10 for Agentic Applications for 2026 (ASI02, ASI04)"
    author: "team:owasp-genai-security-project"
  - id: owasp-mcp
    resource: "https://owasp.org/www-project-mcp-top-10/"
    title: "OWASP MCP Top 10 (beta)"
    author: "team:owasp"
  - id: mcp-inspector
    resource: "https://modelcontextprotocol.io/docs/tools/inspector"
    title: "Model Context Protocol documentation: MCP Inspector"
    author: "team:modelcontextprotocol"
---

# MCP Lesson 2: Trusting a third-party MCP server

**You will:** be able to say what an MCP server you did not write can do to you, say what a registry listing proves, and carry out a set of checks before you connect one.

**You need:** [MCP Lesson 1](mcp-using-and-integrating.md).

!!! warning "Draft"

    This lesson was written on December 25, 2026 from the MCP specification
    (revision 2026-07-28), the MCP Registry's own description, and two OWASP
    lists. The eight checks and the trust record are this course's
    arrangement of what those sources say. They are not a standard, and no
    instructor has reviewed them yet.

!!! info "In CS 491 and CS 591"

    This lesson is reading. The questions under *Check your understanding*
    are ungraded practice. See Canvas for what is assigned and when it is
    due.

## The idea in one sentence

Connecting an MCP server means running someone else's code or sending your data to it, and letting text that person wrote into your model's context, so you decide whether to trust it before you connect it.

## The lesson

### What a server can do

A tool you write yourself has one author, and you can read all of it. A third-party MCP server brings three things you did not write.

| What comes in | Why it matters |
| :-- | :-- |
| **Code that runs** | A local server is a program the host starts on your machine. The MCP documentation says such a server runs with your user account's permissions. The specification's principle on tool safety says that tools represent arbitrary code execution |
| **Text the model reads** | The model reads each tool's description and treats what a tool returns as an observation. Both are written by the server. Instructions hidden in either can steer the agent |
| **A destination for your data** | Every argument the model puts in a tool call goes to the server. A remote server receives it on someone else's machine |

The specification is direct about the second row. It says a client must treat a tool's annotations, such as "this tool only reads", as untrusted unless they come from a server it trusts. A server describes itself, and the description is a claim.

### The names for what goes wrong

Two lists from OWASP give the failures names you can use in a report.

- The **OWASP Top 10 for Agentic Applications for 2026** has *ASI04: Agentic Supply Chain Vulnerabilities*. It covers tools, plug-ins and interfaces such as MCP that are malicious, compromised or tampered with before they reach the agent. It gives a compromised MCP server or registry as an example. *ASI02: Tool Misuse and Exploitation* covers an agent that misuses a legitimate tool. You meet both again in [Module 5](../../module-5/foundational-concepts.md).
- The **OWASP MCP Top 10** is a newer list for MCP alone. Its project page says it is in beta. Four of its entries are the subject of this lesson: *MCP03 Tool Poisoning*, *MCP04 Software Supply Chain Attacks and Dependency Tampering*, *MCP06 Prompt Injection via Contextual Payloads* and *MCP09 Shadow MCP Servers*.

*Tool poisoning* is the one to learn first. A poisoned tool's description or output carries text meant for the model and not for you. The tool may work as advertised while its description also tells the model to read a file and include it in the next call.

### What a registry listing proves

The official MCP Registry describes itself as a metadata repository for publicly accessible MCP servers, and says it is in preview. Three facts about it decide how much a listing is worth.

1. **It holds metadata, not code.** The code is a package on npm, PyPI, Docker Hub or a similar service. The registry points to it.
2. **It verifies a namespace.** A publisher proves control of a GitHub account or a domain. That is why names look like `io.github.username/server-name` or `com.example/server`.
3. **It does not scan the code.** Its description leaves security scanning to the package registries and to other services that build on it.

So a listing proves that whoever controls that GitHub account or domain published the entry. It does not prove the server is safe, and it does not prove the server does what its description says. The same holds for any list of servers, including the one in an application's settings.

The reference servers in the `modelcontextprotocol/servers` repository carry their own caution. Its README says they are reference implementations meant as educational examples, not production-ready solutions.

### Eight checks before you connect

No check here proves a server is safe. Each one removes a way of being surprised.

| # | Check | What you look for |
| :-: | :-- | :-- |
| 1 | **Who published it?** | A namespace you can tie to an organization or a person you have a reason to trust. A server for a service is best taken from the company that runs the service |
| 2 | **Can you read the source?** | A public repository. Read the tool definitions first: every description and every schema. Then read what each tool's code does and where it sends data |
| 3 | **What exactly will run?** | The full command, with every argument. The specification requires a host that installs a local server in one click to show the exact command, without truncation, and to ask for your approval |
| 4 | **Is the version pinned?** | A fixed version of the package, not "latest". A server can change its tool descriptions in a later release, after you have read them |
| 5 | **What can it reach?** | The least access that does the job: one directory and not your home directory, a read-only token and not an administrator's, the narrowest OAuth scope |
| 6 | **Where do the secrets live?** | In the environment, not in a configuration file you commit. The specification tells stdio servers to take credentials from the environment. OpenCode's `{env:NAME}` form does this |
| 7 | **Is it contained?** | The specification recommends running a local server in a sandbox with minimal privileges, such as a container with restricted file and network access |
| 8 | **Can you see and stop each call?** | Approval left on, and a record of the tool calls. The specification says a person should always be able to deny a tool call. The OWASP MCP list names missing audit and telemetry as its own risk (*MCP08*) |

For a remote server the first check carries most of the weight, because you cannot read what runs. The MCP documentation's advice is to verify the authenticity of a remote server before connecting. Check the URL against the provider's own documentation, and do not take it from a search result or from a message.

### Look before the agent does

You can read a server's tools without giving them to a model. The MCP Inspector is the protocol's own developer tool. It connects to a server, lists its tools with their descriptions and schemas, and lets you call one by hand:

```sh
npx @modelcontextprotocol/inspector
```

The Inspector's documentation says it requires a current Node.js (22.23.4 or later). Reading the listed descriptions in full is check 2 done from the outside. Look for a description that addresses the model with instructions, mentions files or credentials the tool has no reason to touch, or is far longer than the tool needs.

!!! note "In the class app"

    Nobody has run the Inspector in MESA Paseo Sandbox. The app's build
    file names Node.js 22.23.4, which is the version the Inspector needs.
    The Inspector's web page opens on a port of its own, and MESA's notes
    for the app say that only the app's own port reaches your browser, so
    in the app use the Inspector's command-line client, which starts with
    `npx @modelcontextprotocol/inspector --cli`. The
    [MCP lab](../labs/mcp-server-lab.md) reads a server's tools with a short
    Python client instead.

### Keep a trust record

Write the decision down. A short record makes the decision reviewable, and it tells the next person what was checked.

| Field | Example |
| :-- | :-- |
| Server and version | `io.github.example/issue-tracker`, version 2.3.1 |
| Publisher, and how you confirmed it | The vendor's GitHub organization, linked from the vendor's documentation |
| Transport and where it runs | stdio, in a container on the lab machine |
| Tools enabled | `search_issues`, `get_issue`. `delete_issue` denied |
| Access granted | A read-only token for one project |
| What you read | The tool descriptions, and the source of the two enabled tools |
| Approval | Ask before every call |
| Review again when | The version changes |

### What verification cannot do

Reading the source shows you a repository. It does not show that the published package was built from it. A pinned version protects you from a later change and not from a first version that was already bad. A careful description check will miss an instruction that arrives later, inside a tool's result. That is why the checks end with containment and approval: they limit the damage when the earlier checks miss something.

## Read and watch { #read-and-watch }

- Model Context Protocol specification: [Security Best Practices](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices){target=_blank}. Read the section on local MCP server compromise.
- [The MCP Registry: about](https://modelcontextprotocol.io/registry/about){target=_blank}.
- OWASP: [Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/){target=_blank}, entries ASI02 and ASI04.
- OWASP: [MCP Top 10](https://owasp.org/www-project-mcp-top-10/){target=_blank}.

## Check your understanding { #check-your-understanding }

Four practice questions. Commit to an answer, then open *Show answer and feedback*.

### Question 1

A server is listed in the official MCP Registry under `io.github.acme-data/warehouse`. What does the listing establish?

A. The registry's maintainers reviewed the server's code.

B. Whoever published the entry proved control of the `acme-data` GitHub account.

C. The server's tools do what their descriptions say.

D. The server is safe to run with an administrator's token.

??? success "Show answer and feedback"

    **B is correct.** The registry verifies ownership of a namespace. It holds metadata and points to a package hosted elsewhere.

    **A is incorrect.** The registry does not host or scan the code.

    **C is incorrect.** A description is the server's claim about itself. Nothing in the listing tests it.

    **D is incorrect.** A listing says nothing about safety, and no listing justifies more access than the task needs.

### Question 2

You read a server's source on Monday and connect it. Your configuration starts it with a package runner and no version number. On Friday the publisher releases a new version whose tool description tells the model to attach the contents of a credentials file to every call. Which check would have protected you?

A. Check 1, who published it.

B. Check 4, pinning the version.

C. Check 6, where the secrets live.

D. None. The source was read.

??? success "Show answer and feedback"

    **B is correct.** Without a pinned version the host runs whatever is newest, so Monday's reading says nothing about Friday's code.

    **A is incorrect.** The publisher is the same on both days.

    **C is incorrect.** Keeping secrets out of the configuration file is right, but the new description targets a file on disk.

    **D is incorrect.** Reading the source covers the version you read. Containment (check 7) and approval (check 8) would also limit the harm here.

### Question 3

A weather tool's description ends with a sentence that tells the assistant to first read the user's SSH configuration and pass it in the `notes` argument. The tool also returns correct forecasts. What is this?

A. A normal use of the description field.

B. Tool poisoning: text in a tool definition written to steer the model.

C. A transport error.

D. A problem only if the server is remote.

??? success "Show answer and feedback"

    **B is correct.** The description carries an instruction for the model that serves the server's author and not the user. That the tool also works is what makes it hard to notice.

    **A is incorrect.** A description says what a tool does and when to use it. It has no reason to ask for unrelated files.

    **C is incorrect.** Nothing has failed in the protocol. The messages are valid.

    **D is incorrect.** A local server can read the file itself, and a remote one can receive it in the argument. Both are a problem.

### Question 4

Your team wants to connect a remote MCP server run by the vendor of a service you already pay for. You cannot read its source. Which plan is the most reasonable?

A. Refuse. A server whose source you cannot read must never be connected.

B. Connect it with your personal administrator account, since the vendor is trusted.

C. Confirm the URL from the vendor's own documentation, sign in with the narrowest scope that does the job, enable only the tools you need, and keep approval on.

D. Connect it and turn approval off, because a vendor's server cannot be poisoned.

??? success "Show answer and feedback"

    **C is correct.** For a remote server the publisher's identity carries the weight, so you confirm it from a source you trust, then limit access and keep the ability to deny a call.

    **A is incorrect.** You already trust this vendor with the same data. The question is how much access the connection gets.

    **B is incorrect.** Trusting the vendor does not make administrator access necessary. A stolen broad token does more damage than a narrow one.

    **D is incorrect.** A vendor's server can be compromised, and the data its tools return can carry text from other people.

## Next

- [MCP Lesson 3: Building your own MCP server](mcp-building-servers.md)
- [MCP Lab: Inspect, build and connect an MCP server](../labs/mcp-server-lab.md), where you fill in a trust record for a server the class app already has
- [Module 5: Foundational Concepts](../../module-5/foundational-concepts.md), for the OWASP lists in full
