---
title: 'Module 5 Overview: Responsible Agentic AI'
description: 'Overview of Module 5 on taking agents from prototype to production: evaluation, LangSmith observability, OWASP Top 10 for LLM applications, EU AI Act / NIST AI RMF governance, and what is homework and what is practice in CS 491 / CS 591.'
type: Overview
tags:
- module-5
- student-facing
- overview
- production
- evaluation
- langsmith
- owasp
- eu-ai-act
- nist-ai-rmf
module: 5
status: stable
stale_after: '2027-09-01T00:00:00Z'
generated:
  by: process:scripts/migrate_wiki.py
  at: '2026-09-08T00:00:00Z'
sources:
- id: wiki-v2
  resource: https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-5:-Overview
  title: 'AI Automation and Agents v2 wiki: Module-5:-Overview'
  author: Carlos Lizárraga-Celaya; Michelle Yung
  last_modified: '2026-08-28T16:57:55-07:00'
authorship:
  created: '2026-05-09'
  updated: '2026-08-19'
  contributors:
  - C. Lizárraga
  - M. Yung
wiki_page: Module-5:-Overview
---
# Module 5 Overview: Responsible Agentic AI

Module 5 adds four areas to the notebook agents built earlier in the course, and the capstone folds all four into a single deployment plan.

```mermaid
flowchart TD
  P["Notebook prototype"] --> E["Evaluation"]
  P --> O["Observability"]
  P --> S["Security"]
  P --> G["Governance"]
  E --> C["Responsible deployment plan"]
  O --> C
  S --> C
  G --> C
```

## Introduction

The agents you built in this course ran in a notebook. Module 5 introduces what is needed to bring an agent to production, focusing on evaluation and responsible AI practices. This is not an all-inclusive guide, but it covers the key areas you need to be aware of.

This module introduces four areas:

- **Evaluation:** Measure whether changes improve or degrade performance across accuracy, cost, safety, and robustness.
- **Observability:** See what your agent did step by step, not just what it returned. Instrument with LangSmith, read traces, diagnose failures.
- **Security:** Identify and mitigate the OWASP Top 10 risks specific to LLM applications — prompt injection, excessive agency, vector store attacks — using the agent architectures you already built as concrete examples.
- **Governance:** Understand how the EU AI Act and NIST AI Risk Management Framework classify and regulate AI systems.

You will instrument a research agent with LangSmith, run a controlled experiment comparing configurations, and complete the course capstone: a discussion where you revisit your agent system design and add the security, oversight, and evaluation plan it would need for responsible deployment.

## Topics Covered

* From prototype to production: hidden technical debt and the production infrastructure stack
* Multi-dimensional agent evaluation: the six dimensions, LLM-as-judge, and CI/CD quality gates
* Agent observability: traces, agent-specific signals, and instrumentation with LangSmith
* Security risks for LLM applications: the OWASP Top 10, prompt injection, excessive agency, and vector store attacks
* Responsible AI governance: EU AI Act risk tiers, NIST AI RMF, governance artifacts, and human-in-the-loop

## Learning Objectives

* **Explain** what changes between a prototype agent and a production deployment, and what each infrastructure layer solves
* **Evaluate** an agent across the six evaluation dimensions and identify where automated metrics fall short
* **Instrument** a LangGraph agent with LangSmith tracing and analyze latency, token, and error data from real traces
* **Identify** OWASP Top 10 LLM security risks in an agent system and specify layered mitigations for the highest-priority risks
* **Classify** an agent system under the EU AI Act tiers and specify NIST AI RMF mitigations and oversight checkpoints

## Module 5 Checklist

| Chapter | Type | Primary LOs | Deliverable |
| :--: | :-- | :-- | :-- |
| **1** | From Prototype to Production — What Changes and Why | LO 1 | Chapter 1 Quiz |
| **2** | Evaluating AI Agents — Beyond "Does It Work?" | LO 2 | Chapter 2 Quiz |
| **3** | Observability — Seeing Inside Your Running Agent | LO 3 | Chapter 3 Quiz |
| **4** | Security Risks for LLM Applications — The OWASP Top 10 | LO 4 | Chapter 4 Quiz |
| **5** | Responsible AI — Governance, Compliance, and Accountability | LO 5 | Chapter 5 Quiz |
| **Lab** | Guided Lab Exercise | LO 3 | Jupyter notebook: Instrument a research agent with LangSmith + Observability Report |
| **Project** | Hands-On Project | LO 2, 3 | Comparative Observability Study: controlled experiment + deployment recommendation |
| **Discussion** | **Course Capstone:** Responsible Deployment Plan for your own agent system | LO 1–5 | Discussion Post + Peer Reply |

## Homework and practice in CS 491 and CS 591

- **Homework:** the guided lab (LangSmith tracing) and the hands-on project (the comparative observability study). The hands-on project is this module's main homework. Commit each one to your course GitHub repository and turn it in through its Canvas assignment. The Canvas copy is the graded one. See Canvas for the assignment and its due date.
- **Module quiz:** the graded Module 5 quiz is in Canvas. The chapter quizzes on this site are ungraded practice for self-study.
- **Discussion post and peer reply:** see Canvas for the assignment and its due date. This page calls the Module 5 post the course capstone. It is this module's discussion post, which you write on your own. It is not the group midterm project or the group final project. It is where the design you carried through the earlier posts comes together, so give it and your classmates' posts real attention.
- An item on this site that has no Canvas assignment is practice.

The syllabus of record is in Canvas, and Canvas governs. [How this course works](../../start-here/how-this-course-works.md) explains how homework is turned in.

<p class="course-provenance" markdown>Migrated from the [course wiki](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-5:-Overview){target=_blank} (wiki page last changed 2026-08-28). Spotted a problem? [Edit this page](https://github.com/unm-cs/aiaa-s27/edit/main/docs/modules/module-5/overview.md){target=_blank}.</p>
