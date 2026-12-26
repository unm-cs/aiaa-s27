---
title: 'Module 2 Overview: Agent Reasoning Architectures and Tool Integration'
description: 'Overview of Module 2: agent reasoning paradigms (Chain-of-Thought, ReAct, Tree of Thoughts, LATS), LangChain tool integration, prompt design, reasoning-trace evaluation, the chapter checklist, and what is homework and what is practice in CS 491 / CS 591.'
type: Overview
tags:
- module-2
- student-facing
- overview
- reasoning-paradigms
- react
- langchain
- tool-use
- prompt-engineering
module: 2
status: stable
stale_after: '2027-09-01T00:00:00Z'
generated:
  by: process:scripts/migrate_wiki.py
  at: '2026-09-08T00:00:00Z'
sources:
- id: wiki-v2
  resource: https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-2:-Overview
  title: 'AI Automation and Agents v2 wiki: Module-2:-Overview'
  author: Carlos Lizárraga-Celaya; Michelle Yung
  last_modified: '2026-08-06T07:00:53-07:00'
wiki_page: Module-2:-Overview
---
# Module 2 Overview: Agent Reasoning Architectures and Tool Integration

## Introduction

Module 2 builds on Module 1 by showing how an agent actually reasons and acts. You will move from ideas to practical tools, learning how different reasoning approaches work and how agents use tools in real workflows.

The module introduces core concepts such as prompt design, reasoning traces, and architectural trade-offs. You will read about major reasoning paradigms, build a multi-tool agent in LangChain, and learn how to evaluate whether a design is appropriate for a real-world task.

## Topics Covered

* **Reasoning paradigms**: Compare Chain-of-Thought, ReAct, Tree of Thoughts, and LATS (Language Agent Tree Search).
* **ReAct loop**: Understand the Thought → Action → Observation cycle.
* **Tool integration**: Learn how agents connect to tools through LangChain.
* **Model Context Protocol (MCP)**: Use, trust and build MCP servers, in three lessons written for this course: [using existing servers](lessons/mcp-using-and-integrating.md), [trusting a third-party server](lessons/mcp-trusting-servers.md) and [building your own](lessons/mcp-building-servers.md). The [MCP lab](labs/mcp-server-lab.md) is their hands-on part.
* **Prompt design**: See how instructions and examples shape agent behavior.
* **Trace evaluation**: Practice reading reasoning traces and spotting failures.

## Learning Objectives

- **Compare** major agent reasoning paradigms.
- **Explain** the ReAct loop and tool-calling process.
- **Build** a multi-tool agent in LangChain.
- **Evaluate** reasoning traces using a structured rubric.
- **Choose** an appropriate agent design for a real task.

## Module 2 Checklist

| Chapter | Type | Time | Primary LOs | Deliverable |
| :--: | :-- | :-- | :-- | :-- |
| **1** | The Four Agent Reasoning Paradigms | 0.75 hrs | LO 1 | Chapter 1 Quiz |
| **2** | Tool Integration Architecture | 0.75 hrs | LO 2 | Chapter 2 Quiz |
| **3** | Evaluating an Agent Reasoning Trace | 0.5 hrs | LO 4 | Chapter 3 Quiz |
| **4** | Prompt Engineering for Agents | 1.0 hr | LO 3 | Chapter 4 Quiz |
| **5** | Architectural Trade-off Assessment | 1.0 hr | LO 5 | Chapter 5 Quiz |
| **Lab** | Guided Lab Exercise | 2.0 hrs | LO 2, 3 | Jupyter notebook + Agent Instruction Log |
| **Project** | Hands-On Project | 2.0 hrs | LO 3, 4 | Add your own tool |
| **Discussion** | Project Proposal and Peer Review | 1.0 hr | LO 5 | Discussion Post + 2 Peer Feedback |

## Homework and practice in CS 491 and CS 591

- **Homework:** the guided lab (a multi-tool LangChain agent) and the hands-on project (Add your own tool). The hands-on project is this module's main homework. Commit each one to your course GitHub repository and turn it in through its Canvas assignment. The Canvas copy is the graded one. See Canvas for the assignment and its due date.
- **Module quiz:** the graded Module 2 quiz is in Canvas. The chapter quizzes on this site are ungraded practice for self-study.
- **Discussion post and peer reply:** see Canvas for the assignment and its due date. The checklist calls this post a project proposal. It is this module's discussion post, which you write on your own. It is not the group midterm project or the group final project.
- An item on this site that has no Canvas assignment is practice.

The syllabus of record is in Canvas, and Canvas governs. [How this course works](../../start-here/how-this-course-works.md) explains how homework is turned in.

<p class="course-provenance" markdown>Migrated from the [course wiki](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-2:-Overview){target=_blank} (wiki page last changed 2026-08-06). Spotted a problem? [Edit this page](https://github.com/unm-cs/aiaa-s27/edit/main/docs/modules/module-2/overview.md){target=_blank}.</p>
