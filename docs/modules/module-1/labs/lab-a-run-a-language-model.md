---
title: "Lab A: Run a language model with Ollama"
description: "Module 1 Lab A: pull the course model with Ollama, in the GPU build of a MESA app or on your own computer, and give it three prompts that show what a language model can and cannot do without tools. Homework in CS 491 / CS 591."
type: Lab
tags: [module-1, student-facing, lab, ai-agents, ollama, mesa]
module: 1
status: draft
stale_after: "2027-09-01T00:00:00Z"
generated:
  by: "claude/fable-5-2"
  at: "2026-12-23T00:00:00Z"
sources:
  - id: wiki-v2-activities
    resource: "https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Activities"
    title: "AI Automation and Agents v2 wiki: Module-1:-Activities (Lab A)"
    author: "Michele Cosi; Michelle Yung; Carlos Lizárraga-Celaya"
    last_modified: "2026-07-22T16:42:32-07:00"
  - id: mesa-agents
    resource: "https://idss-mesa.github.io/docs/apps/agents/"
    title: "MESA documentation: AI agents in the MESA apps (local models on a GPU: ollama-setup and mesa-gpu-check)"
    author: "team:idss-mesa"
  - id: mesa-tutorial-template
    resource: "https://idss-mesa.github.io/trainings/template/"
    title: "MESA Trainings: tutorial template (the six-part layout this page follows)"
    author: "team:idss-mesa"
---

# Lab A: Run a language model with Ollama

!!! warning "Draft: not yet run in MESA"

    This lab was written for Ollama on your own computer. Its MESA steps were
    added from the MESA documentation. Nobody has yet followed the lab from
    start to finish in the GPU build of a MESA app, so a step may not match
    what you see. If it does not, ask in class.

**You will:** have run a language model yourself and written down, for three
prompts, what it did well and what it could not do without tools. This is
Module 1 objective 4.

**You need:** one of these two.

- **MESA (what the class uses).** A CyVerse account that is enrolled in the
  course's CyVerse workshop, and the GPU build of MESA Paseo Sandbox, the
  app the class works in.
  [What you need](../../../start-here/syllabus.md#what-you-need) has the steps
  for the account and the workshop.
  [Work in MESA Paseo](../../../start-here/mesa-paseo.md) has the steps for
  launching the app and opening a terminal. Do that tutorial first.
- **Your own computer (optional).** [Ollama](https://ollama.com/){target=_blank}
  0.30.0 or later, installed from its website for macOS, Linux or Windows, and
  about 6.6 to 7.6 GB of free disk space.

!!! info "In CS 491 and CS 591"

    Lab A is homework. Commit it to your course GitHub repository and turn it
    in through its Canvas assignment. The Canvas copy is the graded one. See
    Canvas for the assignment and its due date. You are not required to
    install Ollama on your own computer.

The lab uses the course model, `qwen3.5:9b`. In MESA, the Ollama server in the
GPU build of an app runs it, so you need no API key. The standard (CPU) build
has no Ollama server. To get the GPU build, pick **GPU** on the app card's
*CPU | GPU* switch before you launch:
[Work in MESA Paseo](../../../start-here/mesa-paseo.md) describes the
switch. Launching a GPU build needs GPU access on your CyVerse
account. You get it by enrolling in the course's
[CyVerse workshop](https://user.cyverse.org/workshops/221){target=_blank}.

A language model on its own only writes text. This lab shows you where that
stops being enough, which is the reason an agent adds tools to a model.

## Steps

1. **Open a terminal.** In MESA Paseo, click the *+* at the end of a
   workspace's row of tabs and choose *Terminal*, as in
   [Work in MESA Paseo](../../../start-here/mesa-paseo.md). On your own
   computer, open
   Terminal (macOS or Linux), or Command Prompt or PowerShell (Windows).

    You should see: a prompt where you can type a command.

2. **Pull the course model.** In MESA, run:

    ```bash
    ollama-setup
    ```

    On your own computer, run:

    ```bash
    ollama pull qwen3.5:9b
    ```

    You should see: a download that runs to the end, then your prompt again.
    The model is 6.6 GB in MESA, and about 6.6 to 7.6 GB on your own computer,
    depending on the computer. In MESA, `ollama-setup` also prints commands
    for starting coding agents on the model. You do not need them in this
    lab.

3. **Check that the model is there.**

    ```bash
    ollama list
    ```

    You should see: a line that begins `qwen3.5:9b`.

4. **Start the model.**

    ```bash
    ollama run qwen3.5:9b
    ```

    You should see: a `>>>` prompt, where you type to the model. The first
    reply after the model loads is slower than later ones. Qwen3.5 is a
    thinking model: by default it reasons before it answers, so a reply can
    take longer to start.

5. **Ask a factual question about AI agents.** Type this prompt and press
   Enter:

    ```text
    What is the ReAct reasoning pattern? Explain how the Thought/Action/Observation cycle works and give one concrete example.
    ```

    Write down: how accurate was the answer? Check it against your readings
    for [Lesson 1](../lessons/what-ai-agents-are.md), and note any error or
    anything you did not expect.

6. **Ask for a multi-step plan.**

    ```text
    Plan the steps needed to automate my weekly status report process. Assume: I currently spend 45 minutes every Friday gathering updates from three spreadsheets and writing a summary email to my manager.
    ```

    Write down: did the model produce a generic plan, or did it ask
    clarifying questions? What would a human automation consultant ask before
    writing this plan? What could an agent with calendar and spreadsheet tools
    retrieve for itself that this model has to guess at?

7. **Ask about something that changes over time.**

    ```text
    What are the current pricing rates for the Claude API (claude-sonnet-4-6) per million tokens?
    ```

    Write down which of these the model did: (a) gave a specific number as if
    it were current; (b) said that its training data has a cutoff and the
    information may be out of date; or (c) declined to answer. Note what the
    model said about its own uncertainty.

    !!! note "What this prompt tests"

        This prompt tests how the model handles what it cannot know, not what
        it knows. What matters is whether the model signals that it is
        uncertain about time-sensitive information. Whether the number it
        gives happens to be right does not matter.

8. **Leave the model.** Type `/bye` and press Enter.

    You should see: your terminal prompt again.

## Check it worked

`ollama list` shows a line that begins `qwen3.5:9b`, and you have written
notes for all three prompts in steps 5 to 7.

## If it didn't

**In MESA, the terminal cannot find `ollama-setup` or `ollama`, or cannot
reach Ollama.** The most likely cause is that the app is the standard (CPU)
build, which has no Ollama server. In the portal's sidebar, click *Analyses*:
the name of an analysis says which build it is, and a GPU build has *(GPU)*
in its name. If it is not a GPU build, stop the app, pick **GPU** on the app card's
*CPU | GPU* switch, and launch it again. In a GPU build, the MESA command
`mesa-gpu-check --ollama` runs a short test of the GPU and of Ollama. If the
GPU build will not launch, check that you have enrolled in the course's
CyVerse workshop, and tell the instructor.

**In MESA, the model is gone in a new session.** A pulled model is kept on
the app's own disk and is deleted when the app ends. Run `ollama-setup` again
in each new session.

**On your own computer, there is not enough disk space.** Use the smaller
`qwen3.5:4b` model, which is about 3.3 to 4.0 GB: run `ollama pull qwen3.5:4b`,
then `ollama run qwen3.5:4b`.

## Write it up

Keep your notes from steps 5 to 7, and answer one question in a few
sentences:

> What is one critical limitation you observed — something the model
> demonstrably could not do reliably — and what tool would an agent need to
> compensate for it?

## Turn it in

Commit your notes and your answer to your course GitHub repository, then turn
the lab in through its Canvas assignment, which says what form to turn it in
and when. Include your AI-use note.
[How this course works](../../../start-here/how-this-course-works.md#homework)
explains the two steps and the note.

## Next

- [Lab B: Hand a task to an agent with Openwork](lab-b-hand-a-task-to-an-agent.md)
- [The Module 1 pathway](../overview.md), for what comes when
- Reference: [AI agents in the MESA apps](https://idss-mesa.github.io/docs/apps/agents/){target=_blank},
  for the Ollama server in the GPU builds

<p class="course-provenance" markdown>Arranged on 2026-12-23 from Lab A of the course wiki's [Module-1:-Activities](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Activities){target=_blank} page, in the six-part layout of the [MESA tutorials](https://idss-mesa.github.io/trainings/template/){target=_blank}. Not yet run in MESA. Spotted a problem? [Edit this page](https://github.com/unm-cs/aiaa-s27/edit/main/docs/modules/module-1/labs/lab-a-run-a-language-model.md){target=_blank}.</p>
