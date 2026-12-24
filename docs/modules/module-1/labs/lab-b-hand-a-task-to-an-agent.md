---
title: "Lab B: Hand a task to an agent with Openwork"
description: "Module 1 Lab B: point the Openwork agent interface at the model from Lab A, give the agent a pre-written file task and one instruction of your own, and check what it did. Homework in CS 491 / CS 591; the MESA steps for the class are not yet written."
type: Lab
tags: [module-1, student-facing, lab, ai-agents, openwork, ollama]
module: 1
status: draft
stale_after: "2027-09-01T00:00:00Z"
generated:
  by: "claude/fable-5-2"
  at: "2026-12-23T00:00:00Z"
sources:
  - id: wiki-v2-activities
    resource: "https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Activities"
    title: "AI Automation and Agents v2 wiki: Module-1:-Activities (Lab B)"
    author: "Michele Cosi; Michelle Yung; Carlos Lizárraga-Celaya"
    last_modified: "2026-07-22T16:42:32-07:00"
  - id: mesa-tutorial-template
    resource: "https://idss-mesa.github.io/trainings/template/"
    title: "MESA Trainings: tutorial template (the six-part layout this page follows)"
    author: "team:idss-mesa"
---

# Lab B: Hand a task to an agent with Openwork

!!! warning "Draft: the MESA steps for this lab are not written"

    As written, this lab installs Openwork on your own computer. In CS 491
    and CS 591 you are not required to install anything: you do the lab with
    your CyVerse account, through MESA. The app the class works in is MESA
    Paseo, and its tutorial,
    [Work in MESA Paseo](../../../start-here/mesa-paseo.md), has you give a
    coding agent a task on the course model. Openwork is a different agent
    interface. How the class does this lab with a CyVerse account is given
    in class and posted in Canvas. The steps on this page are for students who choose to run the lab
    on their own computer. Nobody has yet followed them with the course
    model.

**You will:** have given an agent a file task, checked what it produced, and
written and revised one instruction of your own. This is Module 1
objective 3.

**You need:**

- [Lab A](lab-a-run-a-language-model.md) done, so that Ollama has the course
  model, `qwen3.5:9b`;
- [Openwork](https://openworklabs.com/){target=_blank}, a free, open-source
  agent interface that you point at an Ollama model;
- a practice folder, which you make in step 3.

!!! info "In CS 491 and CS 591"

    Lab B is homework. Commit it to your course GitHub repository and turn it
    in through its Canvas assignment. The Canvas copy is the graded one. See
    Canvas for the assignment and its due date. You are not required to
    install Openwork on your own computer. Launching a GPU build needs GPU
    access on your CyVerse account. You get it by enrolling in the course's
    [CyVerse workshop](https://user.cyverse.org/workshops/221){target=_blank}.

In Lab A the model could only write text. Here the same model works through an
agent interface that can read and write files, so you can watch it act.

## Steps

1. **Install Openwork.** Visit
   [openworklabs.com](https://openworklabs.com/){target=_blank} and follow the
   installation instructions for your operating system. Then launch it.

    You should see: a prompt to select a model backend, the first time it
    runs.

2. **Point it at the model from Lab A.** Choose **Ollama (local)**, and select
   the model you pulled in Lab A.

    You should see: the main chat and agent panel.

3. **Make a practice folder.** Make a new folder with three or four short
   `.txt` files in it. Write a sentence or two in each, and leave one file
   empty. Give the agent this folder to work in.

    You should see: your `.txt` files in the folder and nothing else.

4. **Submit the pre-written instruction.** In the agent panel, submit this
   instruction exactly as written:

    ```text
    List all .txt files in this folder and create a summary document named summary.md that lists each file name followed by the first sentence of its content.
    ```

    You should see: the agent's response as it works, and then a new file,
    `summary.md`, in the folder.

    Watch the response as it happens and write down:

    - Did the agent find every `.txt` file?
    - Did it take any action you did not expect?
    - How did it report what it was doing? Did it narrate its steps? Did it
      ask for clarification, or go ahead on its own?

5. **Check the result yourself.** Open `summary.md` and compare it with the
   files.

    You should see: each file name, followed by the first sentence of that
    file. Note what the agent did with the empty file.

6. **Write and submit one instruction of your own.** It should be a simple
   file-organization or document-drafting task, with two constraints: the
   task can be completed using only what is in the folder, and it needs at
   least two distinct operations (for example *find* and then *create*, not
   only *list*).

    You should see: the agent's response, and a change in the folder that you
    can check against your instruction.

!!! tip "What to watch for"

    On a simple file task the agent usually succeeds, so success is not the
    interesting part. Watch how it communicates its reasoning, and whether it
    handles an edge case, such as the empty file, well or silently.

## Check it worked

The practice folder holds a `summary.md` that lists each `.txt` file name
followed by the first sentence of that file, and you have the result of your
own instruction from step 6.

## If it didn't

**Openwork does not offer the model, or the agent does not answer.** The most
likely cause is that Ollama is not running or does not have the model. In a
terminal, run `ollama list`, as in step 3 of Lab A. If no line begins
`qwen3.5:9b`, pull the model again, then choose it in Openwork.

## Write it up

For your own instruction in step 6, write three things:

1. The exact instruction you submitted.
2. What the agent produced. Be specific, not general.
3. One revision you would make to the instruction if you ran it again, and
   why.

Keep your notes from steps 4 and 5 with it.

!!! note "Another agent interface"

    If you have access to Claude Cowork or to another LLM API provider and
    prefer to use it, you can substitute it for Openwork in this lab.

## Turn it in

Commit your notes and your write-up to your course GitHub repository, then
turn the lab in through its Canvas assignment, which says what form to turn it
in and when. Include your AI-use note.
[How this course works](../../../start-here/how-this-course-works.md#homework)
explains the two steps and the note.

## Next

- [Lesson 4: Workflow thinking](../lessons/workflow-thinking.md)
- [The Module 1 pathway](../overview.md), for what comes when

<p class="course-provenance" markdown>Arranged on 2026-12-23 from Lab B of the course wiki's [Module-1:-Activities](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Activities){target=_blank} page, in the six-part layout of the [MESA tutorials](https://idss-mesa.github.io/trainings/template/){target=_blank}. Not yet run with the course model. Spotted a problem? [Edit this page](https://github.com/unm-cs/aiaa-s27/edit/main/docs/modules/module-1/labs/lab-b-hand-a-task-to-an-agent.md){target=_blank}.</p>
