---
title: "Module 1 Overview: From Prompts to Pipelines"
description: "The pathway through Module 1, in order of its four class meetings: the lecture slides, five lessons, two labs and the Workflow Audit, with the learning objectives, what is homework and what is practice in CS 491 / CS 591, and the diagnostic survey."
type: Overview
tags: [module-1, student-facing, overview, pathway, ai-agents, agent-loop, automation-paradigms, workflow-audit]
module: 1
status: stable
generated:
  by: "claude/fable-5-2"
  at: "2026-12-23T00:00:00Z"
sources:
  - id: wiki-v2
    resource: "https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Overview"
    title: "AI Automation and Agents v2 wiki: Module-1:-Overview (the introduction, the learning objectives and the diagnostic survey)"
    author: "Michelle Yung; Carlos Lizárraga-Celaya"
    last_modified: "2026-07-22T16:32:11-07:00"
  - id: wiki-v2-lesson
    resource: "https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Foundational-Concepts"
    title: "AI Automation and Agents v2 wiki: Module-1:-Foundational-Concepts (the three takeaways)"
    author: "Michelle Yung; Carlos Lizárraga-Celaya"
    last_modified: "2026-07-23T08:01:20-07:00"
  - id: mesa-trainings
    resource: "https://idss-mesa.github.io/trainings/pathways/"
    title: "MESA Trainings: learning pathways (the layout this page follows: an ordered route, the essentials first, then what to take if you have more time)"
    author: "team:idss-mesa"
  - id: canvas-syllabus
    resource: "https://canvas.unm.edu/courses/78449"
    title: "CS 491 / CS 591 AI Automation and Agents, Spring 2027: the syllabus of record in UNM Canvas (not public; the schedule and the due dates)"
    author: "Tyson Swetnam"
---

# Module 1 Overview: From Prompts to Pipelines

Module 1 runs in weeks 1 and 2, from Tuesday, January 19 to Thursday,
January 28, 2027. This page is the route through it: what to do for each class
meeting, in order, and what is homework.

[:material-play: Start with Lesson 1](lessons/what-ai-agents-are.md){ .md-button .md-button--primary }
[:material-clipboard-check-outline: The Workflow Audit](workflow-audit.md){ .md-button }

## Introduction

Every powerful automation begins with a question: what is actually happening in this workflow,
and where is the human effort most replaceable? Module 1 is intentionally tool-light. Before you
touch an agent framework, you need a mental model that will make every subsequent module
coherent. This module builds that model.

We begin by defining what an AI agent is and distinguishing it from a chatbot, a script,
or a search engine. We trace the agent loop (perceive → plan → act → observe) that underlies every automated
system you will build in this course, from a simple file-organization task in Openwork to a multi-agent LangGraph
workflow. We then survey the full automation landscape — from no-code tools like n8n to orchestration
frameworks like LangChain and CrewAI — so that you can see the whole map before we begin exploring
individual territories.

The module's anchor activity is the Workflow Audit: a structured analysis of three repetitive tasks from your own
work or studies. You will return to this audit in every subsequent module, progressively automating, connecting,
and refining the workflows you identify here. Begin it thoughtfully.

## The pathway { #pathway }

```mermaid
flowchart LR
    W["Welcome<br>and setup"] --> P["Tutorial<br>MESA Paseo"] --> L1["Lesson 1<br>Agents"] --> L2["Lesson 2<br>Paradigms"] --> L3["Lesson 3<br>AI literacy"]
    L3 --> A["Lab A<br>A model"] --> B["Lab B<br>An agent"] --> L4["Lesson 4<br>Workflows"] --> L5["Lesson 5<br>Responsible AI"] --> WA["Workflow<br>Audit"]
```

Take the pages in this order. Each meeting lists its essentials first, and
then what to take if you have more time. Nothing is locked: you can read
ahead.

!!! info "Canvas governs the schedule"

    The order below follows the four class meetings of Module 1. The schedule
    in the Canvas syllabus says which topics each week covers, and Canvas has
    every assignment and its due date. Where this page and Canvas disagree,
    follow Canvas and tell the instructor.

### 1. Tuesday, January 19: welcome and setup { #meeting-1 }

**Essentials**

- [Lecture 1: the syllabus, the course website and Canvas](lectures/01-welcome.md),
  the slides for the first class meeting.
- The five things on the [Your first week](../../index.md#your-first-week)
  list: open Canvas, read the syllabus there, create your course repository,
  create a CyVerse account and enroll in the course's CyVerse workshop, and
  take the diagnostic survey.
- The [diagnostic survey](diagnostic-survey.md). You take it in Canvas,
  before you start the readings. It is ungraded.

**If you have more time**

- [How this course works](../../start-here/how-this-course-works.md) and
  [Course information and syllabus](../../start-here/syllabus.md).

### 2. Thursday, January 21: what an agent is, and the automation spectrum { #meeting-2 }

**Essentials**

- [Lecture 2: what an agent is, and the automation spectrum](lectures/02-agents-and-automation.md),
  the slides for this meeting.
- [Tutorial: Work in MESA Paseo](../../start-here/mesa-paseo.md). Hands-on.
  You launch MESA Paseo, the app the class works in, open a terminal, pull
  the course model and give a coding agent one small task. It uses the GPU
  build of the app. Launching a GPU build needs GPU access on your CyVerse
  account. You get it by enrolling in the course's
  [CyVerse workshop](https://user.cyverse.org/workshops/221){target=_blank}.
- [Lesson 1: What AI agents actually are](lessons/what-ai-agents-are.md).
  Reading, with practice questions.
- [Lesson 2: The automation ecosystem](lessons/the-automation-ecosystem.md).
  Reading, with practice questions.

**If you have more time**

- Readings: [What Is an AI Agent?](readings/what-is-an-agent.md),
  [Intelligent Agents: Theory and Practice (Reading Summary)](readings/intelligent-agents-wooldridge-jennings.md)
  and
  [AI Automation and Multi-Agent Frameworks: A Strategic Comparison](readings/automation-and-multi-agent-frameworks.md).
- Worksheets: the [AI Agents Glossary](worksheets/ai-agents-glossary.md) and
  the [Automation Paradigms Comparison](worksheets/automation-paradigms-comparison.md).
  See Canvas for whether a worksheet is assigned.

### 3. Tuesday, January 26: AI literacy, and your first labs { #meeting-3 }

**Essentials**

- [Lesson 3: AI literacy](lessons/ai-literacy.md). Reading, with practice
  questions.
- [Lab A: Run a language model with Ollama](labs/lab-a-run-a-language-model.md).
  **Homework.** You do it in the terminal of MESA Paseo, in the GPU build.
- [Lab B: Hand a task to an agent with Openwork](labs/lab-b-hand-a-task-to-an-agent.md).
  **Homework.**

### 4. Thursday, January 28: workflow thinking and responsible AI { #meeting-4 }

**Essentials**

- [Lesson 4: Workflow thinking](lessons/workflow-thinking.md). Reading, with
  practice questions.
- [Lesson 5: Responsible AI](lessons/responsible-ai.md). Reading, with
  practice questions.
- [The Workflow Audit](workflow-audit.md). **Homework, and the main homework
  of Module 1.** It ends with a
  [discussion post and peer reply](workflow-audit.md#discussion): see Canvas.

**If you have more time**

- The [Module 1 concept quiz](concept-quiz.md): fifteen practice questions,
  scored in your browser. It is good practice before the graded quiz.
- [Additional suggested resources](resources.md).

### Friday, January 29: the module closes { #module-closes }

- The graded **Module 1 quiz**, in Canvas.
- Your **project interest statement**, in Canvas.
- CS 591 only: **critique 1**, in Canvas.

[Key dates](../../start-here/syllabus.md#key-dates) lists these with the rest
of the term. Canvas has the due date and time of every assignment.

## Learning objectives for Module 1 { #learning-objectives }

| | Objective | Where you meet it |
| :-: | :-- | :-- |
| 1 | Distinguish an AI agent from chatbots, APIs, scripts, and search engines. | [Lesson 1](lessons/what-ai-agents-are.md) |
| 2 | Classify automation paradigms (no-code, low-code, code-first) by trade-off dimensions. | [Lesson 2](lessons/the-automation-ecosystem.md) |
| 3 | Operate a local agent interface (Openwork, or Claude Desktop's Cowork tab) on a basic agentic task. | [Lab B](labs/lab-b-hand-a-task-to-an-agent.md) |
| 4 | Execute three structured LLM interactions with behavioral observation. | [Lab A](labs/lab-a-run-a-language-model.md) |
| 5 | Decompose three real workflows using the Workflow Mapping Template. | [Lesson 4](lessons/workflow-thinking.md) and the [Workflow Audit](workflow-audit.md) |
| 6 | Evaluate three workflows using the two-dimensional assessment framework. | [Lesson 4](lessons/workflow-thinking.md) and the [Workflow Audit](workflow-audit.md) |
| 7 | Compare automation paradigms across six dimensions. | [Lesson 2](lessons/the-automation-ecosystem.md) and the [paradigms comparison worksheet](worksheets/automation-paradigms-comparison.md) |
| 8 | Reflect on skill confidence with professional context connections. | The [discussion post](workflow-audit.md#discussion) |

## Three things to take from this module { #takeaways }

- **AI agents are not chatbots.** They perceive their environment, plan actions, use tools,
  and observe outcomes across a structured loop. Understanding this distinction is a
  prerequisite for all subsequent course modules.
- **The automation landscape is a spectrum, not a binary choice.** Three paradigms —
  no-code, low-code, and code-first — address different user profiles, risk tolerances,
  and organizational requirements. Exercising professional judgment about which
  paradigm to select for a given workflow is a high-value skill.
- **Your own professional practice is the course's primary raw material.** The Workflow
  Audit you produce in this module is the main homework of Module 1, and it is the
  foundation that every subsequent module builds on. The quality and specificity of your
  workflow documentation here determines the quality of your subsequent applied work.

## Homework and practice in CS 491 and CS 591

- **Homework:** [Lab A](labs/lab-a-run-a-language-model.md), [Lab B](labs/lab-b-hand-a-task-to-an-agent.md) and the [Workflow Audit](workflow-audit.md). The Workflow Audit is this module's main homework. Commit each one to your course GitHub repository and turn it in through its Canvas assignment. The Canvas copy is the graded one. See Canvas for the assignment and its due date.
- **Module quiz:** the graded Module 1 quiz is in Canvas. The practice questions at the end of each lesson and the [Module 1 concept quiz](concept-quiz.md) on this site are ungraded practice for self-study.
- **Diagnostic survey:** ungraded. You take it in Canvas in week 1.
- **Discussion post and peer reply:** see Canvas for the assignment and its due date.
- An item on this site that has no Canvas assignment is practice.

The syllabus of record is in Canvas, and Canvas governs. [How this course works](../../start-here/how-this-course-works.md) explains how homework is turned in.

## Diagnostic Self-survey

Before you write a single prompt, run a single tool, or map a single workflow, you need
accurate mental representations of three constructs that every subsequent module takes
for granted: the agent loop, the automation paradigm taxonomy, and the difference
between an AI agent and a chatbot, script, or pipeline.

Complete the 12-question [Diagnostic Knowledge Survey](diagnostic-survey.md) in Canvas in week 1, before opening any
readings. This is ungraded and takes approximately 10 minutes. The survey covers: prior
experience with automation tools, your current working definition of 'AI agent,' comfort
level with Python, and one open-ended prompt - 'Name one repetitive task at work or
school that you wish you could hand off.' Do not look up answers before completing it. The
survey's purpose is to capture your current mental models before instruction begins, which
is the baseline the course uses to measure growth.

You take the survey in Canvas, where the instructor can see your answers. The copy on this site is a preview: it saves your answers only in your own browser. If your answers show a gap in Python, or if you have never used a Jupyter notebook, talk with the instructor in the first week.

The open-ended prompt ('Name one repetitive task you wish you could hand off') seeds the
main homework of Module 1: the Workflow Audit. Write something
real. The quality of your Workflow Audit depends entirely on choosing
genuine workflows from your practice, not generic examples. The survey is your first
opportunity to start identifying those workflows.

<p class="course-provenance" markdown>The introduction, the learning objectives and the survey section come from the [course wiki](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Overview){target=_blank} (wiki page last changed 2026-07-22). Rewritten as a pathway on 2026-12-23, after the [MESA Trainings](https://idss-mesa.github.io/trainings/pathways/){target=_blank} pathways. Spotted a problem? [Edit this page](https://github.com/unm-cs/aiaa-s27/edit/main/docs/modules/module-1/overview.md){target=_blank}.</p>
