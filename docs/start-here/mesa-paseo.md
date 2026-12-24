---
title: "Work in MESA Paseo"
description: "Tutorial for the app the class works in: launch the GPU build of MESA Paseo Sandbox from the MESA Portal, open a terminal, pull the course model (qwen3.5:9b) and give one small task to a coding agent that runs on it. Do it in week 1, before Module 1 Lab A."
type: Tutorial
tags: [course, student-facing, tutorial, mesa, cyverse, paseo, ollama, ai-agents, labs]
status: draft
stale_after: "2027-09-01T00:00:00Z"
generated:
  by: "claude/fable-5-2"
  at: "2026-12-23T00:00:00Z"
sources:
  - id: mesa-paseo
    resource: "https://github.com/idss-mesa/paseo"
    title: "MESA Paseo: README (the four apps, using it, providers, where files live, pairing, troubleshooting)"
    author: "team:idss-mesa"
  - id: paseo-docs
    resource: "https://paseo.sh/docs"
    title: "Paseo documentation: what Paseo is, workspaces, agent profiles"
    author: "Paseo"
  - id: mesa-agents
    resource: "https://idss-mesa.github.io/docs/apps/agents/"
    title: "MESA documentation: AI agents in the MESA apps (local models on a GPU: ollama-setup and mesa-gpu-check)"
    author: "team:idss-mesa"
  - id: mesa-tutorial-template
    resource: "https://idss-mesa.github.io/trainings/template/"
    title: "MESA Trainings: tutorial template (the six-part layout this page follows)"
    author: "team:idss-mesa"
---

# Work in MESA Paseo

!!! warning "Draft: not yet followed from start to finish"

    The screens and commands on this page were read on December 23, 2026 from
    a running GPU build of MESA Paseo (Paseo 0.20.2). Nobody has yet followed
    the whole page in MESA Paseo Sandbox with a student's account, so a step
    may not match what you see. If it does not, ask in class.

**You will:** have launched the app the class works in, run a command in its
terminal, pulled the course model, and given one small task to a coding agent
that runs on that model.

**You need:**

- A CyVerse account that is enrolled in the course's CyVerse workshop.
  [What you need](syllabus.md#what-you-need) has the steps.
- A laptop with a current web browser. There is nothing to install.

!!! info "In CS 491 and CS 591"

    MESA Paseo is the app the class works in, starting with the Module 1
    labs. Do this tutorial in week 1, before
    [Lab A](../modules/module-1/labs/lab-a-run-a-language-model.md). This page
    has nothing to turn in. See Canvas for what is assigned and when it is
    due.

## What MESA Paseo is

[Paseo](https://paseo.sh/){target=_blank} is an open-source app for working
with coding agents. A coding agent takes an instruction in plain language and
carries it out by reading files, running commands and writing files, while a
language model decides each step. Paseo puts several of them behind one
screen (OpenCode, Claude Code, Codex and others), next to a terminal and a
file browser. MESA Paseo is Paseo running on CyVerse. You open it from the
[MESA Portal](https://mesa.cyverse.org){target=_blank} in a web browser.

The app has a standard (CPU) build and a GPU build. The class uses the **GPU
build**, because only the GPU build runs the
[Ollama](https://ollama.com/){target=_blank} server that serves the course
model, `qwen3.5:9b`. With it you need no API key and no paid account.
Launching a GPU build needs GPU access on your CyVerse account. You get it by
enrolling in the course's
[CyVerse workshop](https://user.cyverse.org/workshops/221){target=_blank}.

The portal lists two Paseo apps. The class uses **MESA Paseo Sandbox**, in
which an agent cannot become the administrator (root) of the computer the app
runs on. In the other app, *MESA Paseo*, you and every agent you start can
run commands as the administrator. Its own description says to use the
Sandbox unless you need to change the environment, and nothing in this course
needs that.

## Steps

1. **Sign in to the MESA Portal.** Go to
   [mesa.cyverse.org](https://mesa.cyverse.org){target=_blank} and sign in
   with your CyVerse account. MESA's
   [sign-in tutorial](https://idss-mesa.github.io/trainings/tutorials/sign-in/){target=_blank}
   shows each screen.

    You should see: the portal's *Dashboard*, with your name in a welcome
    line.

2. **Find the app.** In the sidebar, click *Applications*, then the
   *Sandboxes* tab, and find the **MESA Paseo Sandbox** card.

    You should see: a card with a *CPU | GPU* switch above two buttons,
    *Instant Launch* and *Launch with Options*.

3. **Launch the GPU build.** Pick **GPU** on the switch, then click *Instant
   Launch*.

    You should see: Paseo in a browser tab, when the app has started. Its
    sidebar begins with *New workspace*, and the middle of the screen has
    three cards: *Add a project*, *Import session* and *Setup providers*. If
    a page says "Paseo is starting…", wait: it reloads itself.

4. **Add a project.** In Paseo, a project is a folder that agents and
   terminals work in. Click *Add a project*. On the *Existing* tab, type
   `~/work` in the search box, select the line that says *Open this path*,
   and click *Open project*. The app has already made this folder, and it is
   empty.

    You should see: the project, `work`, in the sidebar under *Workspaces*.

5. **Open a terminal.** A workspace is one piece of work inside a project. It
   holds tabs: agents, terminals and files. Click *New workspace* in the
   sidebar, and check that the project menu above the message box reads
   `work`. Change the menu that reads *Chat* to *Terminal*. Leave the box
   empty, as its hint says ("Run a command, or leave empty for a blank
   terminal"), and click the arrow button.

    You should see: a terminal tab with MESA's start screen and then a
    prompt. The start screen has a line that begins `OLLAMA` and says the
    server is running, and a line that begins `PASEO`. If there is no
    `OLLAMA` line, the app is the CPU build: see
    [If it didn't](#if-it-didnt).

6. **Pull the course model.** In the terminal, run:

    ```bash
    ollama-setup
    ```

    You should see: a download that runs to the end, then the word `success`
    and a line that begins `Local model ready: qwen3.5:9b`. The model is 6.6
    GB. The command also prints one line for each coding agent, saying how to
    start it on the model from a terminal. You do not need those lines here:
    Paseo starts the agent for you in the next step.

7. **Start an agent on the course model.** Click the *+* at the end of the
   row of tabs, and choose *Agent*. In the new tab, open the model menu below
   the message box, choose *OpenCode* in its left column, and then choose
   **Qwen3.5 9B (local GPU)**.

    You should see: the model's name below the message box, and next to it a
    mode menu that reads *Build*.

8. **Give the agent one small task.** Type this in the message box and send
   it:

    ```text
    Create a file named hello.txt in this folder. Put two lines in it: today's date, and the name of the folder you are working in. Then show me the contents of the file.
    ```

    If the agent asks for permission to run a command or to write a file,
    read what it asks for, then allow it. Do not turn on the shield button
    below the message box, *Auto accept permission prompts*: reading each
    request is how you see what an agent is about to do.

    You should see: the agent's reply in the tab. This page does not say what
    the reply will be, because nobody has yet run this step with the course
    model. Write down what the agent did, step by step. You will use that in
    [Lab B](../modules/module-1/labs/lab-b-hand-a-task-to-an-agent.md).

9. **Check the agent's work yourself.** Click the terminal's tab and run:

    ```bash
    ls -l
    cat hello.txt
    ```

    You should see: `hello.txt` in the list and its two lines, if the agent
    did the task. If the file is missing or wrong, go back to the agent's
    tab, say what is wrong, and ask again. A second way to look: the button
    at the top right of the workspace opens a side panel with two tabs,
    *Files* and *Changes*.

10. **Stop the app when you finish.** Stop it as MESA's
    [stop an app tutorial](https://idss-mesa.github.io/trainings/tutorials/stop-app-find-results/){target=_blank}
    shows.

## Check it worked

All three of these are true:

- In the portal, *Analyses* lists an analysis whose name includes *(GPU)*.
- `ollama list`, run in the terminal, shows a line that begins `qwen3.5:9b`.
- You sent an agent a task and looked at the result in the terminal yourself.

## If it didn't

**The agent answers with an error that says `model 'qwen3.5:9b' not found`.**
The model is not on the app yet. Run `ollama-setup` in a terminal, wait for
`Local model ready`, and send the message again. A pulled model is kept on
the app's own disk and is deleted when the app ends, so pull it once in every
session.

**The terminal cannot find `ollama-setup`, or its start screen has no
`OLLAMA` line.** The app is the standard (CPU) build, which has no Ollama
server. Stop it, pick **GPU** on the card's *CPU | GPU* switch, and launch it
again. In a GPU build, the MESA command `mesa-gpu-check --ollama` runs a
short test of the GPU and of Ollama.

**The GPU build will not launch.** Check that you have enrolled in the
course's CyVerse workshop, and tell the instructor.

**Paseo shows no host, or an "add host" screen.** The first connection timed
out, or your CyVerse sign-in expired. Reload the page.

**The model menu has no *Qwen3.5 9B (local GPU)* line.** Check that you chose
*OpenCode* in the menu's left column. If the line is still missing, the app
is most likely the CPU build.

## Where your files are kept

A MESA app runs in a temporary container. When the app ends, everything in it
is deleted except what is in your CyVerse Data Store.

| Folder | What it is | Kept when the app ends |
| :-- | :-- | :-- |
| `~/data-store/home/<your CyVerse username>/` | Your Data Store | Yes |
| `~/work` | The app's own disk. Use it for practice and for copies of a Git repository | No |
| `~` and `~/.paseo` | The app's own disk: the agents' history and the model you pulled | No |

Keep a copy of a Git repository in `~/work`, not under `~/data-store/home`:
the Data Store is a network folder, and Git is slow on it. Push your commits
to GitHub to keep them, and copy other files you want to keep to your Data
Store folder. See MESA's
[save your work tutorial](https://idss-mesa.github.io/trainings/tutorials/save-your-work/){target=_blank}.

## Rules for this app

- **Do not pair a phone or another device.** Paseo can make a pairing link or
  QR code. In MESA that feature is switched off, because such a link opens
  your terminals and agents to whoever holds it, without a CyVerse sign-in.
  Leave it off.
- **Sharing an analysis shares everything in it.** Someone you share the
  analysis with can use its terminals and agents as you.
- **You need no other account.** The model menu also lists agents that need
  your own account with a company, such as Claude, Codex and Copilot, and
  models named *CyVerse AI Verde* that need a key. This tutorial and the
  Module 1 labs use none of them. Never paste a key or a password into a
  message to an agent.

## Lab notebooks and MESA JupyterLab

From Module 2 on, each lab is a Jupyter notebook. Paseo opens a notebook file
as plain text, not as cells that you run one at a time. So you open the lab
notebooks in MESA JupyterLab, another app in the same portal, which you
launch the same way with the same account.
[Labs, notebooks, and API keys](labs-and-notebooks.md) has the steps. You do
not need MESA JupyterLab in Module 1.

## Next

- [Lab A: Run a language model with Ollama](../modules/module-1/labs/lab-a-run-a-language-model.md),
  in the terminal you opened here.
- [Lesson 1: What AI agents actually are](../modules/module-1/lessons/what-ai-agents-are.md),
  for what the agent in step 8 was doing.

<p class="course-provenance" markdown>Written on 2026-12-23 for CS 491 / CS 591, in the six-part layout of the [MESA tutorial template](https://idss-mesa.github.io/trainings/template/){target=_blank}. The app's facts come from the [MESA Paseo README](https://github.com/idss-mesa/paseo){target=_blank} and from the screens of a running GPU build. The words for Paseo's own parts (project, workspace, agent) follow the [Paseo documentation](https://paseo.sh/docs){target=_blank}.</p>
