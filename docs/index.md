---
okf_version: "0.3"
title: "AI Automation and Agents"
description: "Course site for AI Automation and Agents, CS 491 / CS 591, Spring 2027, in the Department of Computer Science at the University of New Mexico: agent theory, reasoning architectures, memory and RAG, multi-agent systems, and responsible agentic AI."
license: "CC-BY-4.0"
hide:
  - navigation
  - toc
---

<div class="course-hero" markdown>

# AI Automation and Agents { .course-hero__title }

CS 491 / CS 591, Spring 2027, Department of Computer Science, University of New Mexico. You design, build, evaluate and responsibly deploy AI agents: systems that use a language model to plan, call tools and complete multi-step tasks. Five modules across fifteen weeks, in person, Tuesday and Thursday, 11:00 a.m. to 12:15 p.m.
{ .course-hero__tagline }

<div class="course-actions" markdown>
[:material-rocket-launch: Start Module 1](modules/module-1/overview.md){ .md-button .md-button--primary }
[:material-file-document-outline: Course information](start-here/syllabus.md){ .md-button }
[:material-source-branch: Set up your course repository](start-here/github-portfolio-setup.md){ .md-button }
[:material-github: Source on GitHub](https://github.com/unm-cs/aiaa-s27){ .md-button target=_blank }
</div>

</div>

## Your first week

The first class meeting is Tuesday, January 19, 2027. If you are registered
for CS 491 or CS 591, do these five things in week 1.

1. **Open Canvas for your section**:
   [CS 491](https://canvas.unm.edu/courses/78449){target=_blank} or
   [CS 591](https://canvas.unm.edu/courses/78448){target=_blank}. Your
   assignments, due dates, grades and announcements are there.
2. **Read the syllabus in Canvas.** It is the syllabus of record, and it
   governs the course.
   [Course information and syllabus](start-here/syllabus.md) on this site
   lists the settled facts and the key dates.
3. **Create your course repository** on your own GitHub account from the
   [course portfolio template](https://github.com/unm-cs/aiaa-s27-portfolio){target=_blank}.
   The template's README has the steps, and the
   [GitHub setup page](start-here/github-portfolio-setup.md) explains what the
   repository is for.
4. **Create a CyVerse account and enroll in the course's CyVerse workshop.**
    The account is free. You do the labs in all five modules with it,
    through the MESA Portal. The app the class works in is MESA Paseo. The
    lab notebooks of Modules 2 to 5 open in MESA JupyterLab.

    1. Create a CyVerse account at
       [user.cyverse.org](https://user.cyverse.org){target=_blank}. Use your
       @unm.edu email address: the one made from your NetID, in the form
       `NetID@unm.edu`. Only an @unm.edu address works for this course: not
       Gmail or another personal address, and not an address from another
       institution. CyVerse sends a confirmation email. Follow its link to
       finish creating the account. Check your spam folder if it does not
       arrive.
    2. Sign in, open the course's
       [CyVerse workshop page](https://user.cyverse.org/workshops/221){target=_blank},
       and select **Enroll**. The instructor adds every registered student's
       NetID to the workshop beforehand, so your enrollment is approved.
    3. Enrolling in the workshop gives your account access to the
       interactive apps the labs use, including the GPU builds. You do not
       send a separate access request.
    4. Sign in to the [MESA Portal](https://mesa.cyverse.org){target=_blank}
       with the same account.

    If the workshop page says your enrollment is pending approval, if you
    cannot enroll, or if an app will not launch after you have enrolled,
    tell the instructor. Also tell the instructor if you already have a
    CyVerse account under another email address.

    Then do the [Work in MESA Paseo](start-here/mesa-paseo.md) tutorial. It
    launches MESA Paseo, the app the class works in, and is the first page
    that needs the GPU build. The GPU build runs the course's language
    model, so you need no API key for the model. You are not required to
    install software on your own computer. See
    [What you need](start-here/syllabus.md#what-you-need) and
    [Labs, notebooks, and API keys](start-here/labs-and-notebooks.md).

5. **Take the diagnostic survey in Canvas.** It is ungraded, has 12 questions
   and takes about 10 minutes. Take it before you start the Module 1
   readings. The [copy on this site](modules/module-1/diagnostic-survey.md)
   is a preview.

Then read [How this course works](start-here/how-this-course-works.md) and
start [Module 1](modules/module-1/overview.md).

## The course

<div class="grid cards" markdown>

-   :material-map-marker-path:{ .lg .middle } __Module 1: From Prompts to Pipelines__

    ---

    *Thinking Like an Automation Designer.* Weeks 1-2. The agent loop; the
    no-code, low-code, and code-first automation spectrum; workflow
    decomposition; hands-on agent interaction with Ollama and Openwork; key
    vocabulary. Main homework: the Workflow Audit.

    [:octicons-arrow-right-24: Module 1](modules/module-1/index.md)

-   :material-brain:{ .lg .middle } __Module 2: Agent Reasoning Architectures and Tool Integration__

    ---

    Weeks 3-5. Chain-of-Thought, ReAct, Tree of Thoughts, and LATS; tool
    integration with LangChain; prompt engineering for agents; reading
    reasoning traces; architectural trade-offs.

    [:octicons-arrow-right-24: Module 2](modules/module-2/index.md)

-   :material-database-search:{ .lg .middle } __Module 3: Total Recall - Memory Architectures and RAG__

    ---

    Weeks 6-8. Parametric vs. non-parametric memory; the six-stage
    retrieval-augmented generation pipeline; conversational memory types;
    retrieval optimization; RAGAS evaluation. Midterm project
    demonstrations in week 8.

    [:octicons-arrow-right-24: Module 3](modules/module-3/index.md)

-   :material-account-group:{ .lg .middle } __Module 4: Multi-Agent Systems__

    ---

    Weeks 9-11. Coordination architectures; multi-agent implementation with
    LangGraph; three-role pipeline design; CrewAI vs. LangGraph; diagnosing
    coordination failures.

    [:octicons-arrow-right-24: Module 4](modules/module-4/index.md)

-   :material-shield-check:{ .lg .middle } __Module 5: Responsible Agentic AI__

    ---

    *Production Deployment, Evaluation, and Responsible AI.* Weeks 12-14.
    Technical debt and production infrastructure; multi-dimensional
    evaluation and CI/CD; observability with LangSmith; the OWASP Top 10 for
    LLM applications; EU AI Act, NIST AI RMF, and human-in-the-loop
    governance.

    [:octicons-arrow-right-24: Module 5](modules/module-5/index.md)

-   :material-account-multiple-check:{ .lg .middle } __Two group projects__

    ---

    A midterm project before Spring Break and a final project at the end of
    the term, each built by a group of three to five students as a GitHub
    repository on real datasets.

    [:octicons-arrow-right-24: How this course works](start-here/how-this-course-works.md)

-   :material-presentation-play:{ .lg .middle } __Guest lectures__

    ---

    Standalone lectures from the course team to other UNM courses, with
    interactive slides, a PDF and numbered references: *Agentic AI Loops*,
    the agent loop read through sequence, selection and iteration; *Say What
    You Mean*, AI ethics, agentic AI and CARC's resources, given to
    Introduction to HCI; and *Agentic AI for Engineering Research*, agents,
    watermarks and a hands-on Mars hazard-assessment agent, given to
    Introduction to Reliability Engineering.

    [:octicons-arrow-right-24: Guest lectures](guest-lectures/index.md)

-   :material-school:{ .lg .middle } __Course design__

    ---

    The formal learning design and the development plan. They document the
    design of the original course, not the requirements of CS 491 and CS 591.

    [:octicons-arrow-right-24: Course design](course-design/index.md)

-   :material-robot:{ .lg .middle } __For AI agents__

    ---

    How agents and harnesses should consume this site: `llms.txt`, per-page
    Markdown mirrors with OKF frontmatter, and trust signals.

    [:octicons-arrow-right-24: Agent entry points](about/ai-agents.md)

</div>

## Course map

Each module builds on the one before it. The Workflow Audit you produce in
Module 1 (three real workflows from your own work or studies) is the artifact
you return to when you build automations in Modules 2 through 5.

```mermaid
flowchart LR
    M1["Module 1<br/>From Prompts to Pipelines"]
    M2["Module 2<br/>Agent Reasoning Architectures<br/>and Tool Integration"]
    M3["Module 3<br/>Total Recall: Memory<br/>Architectures and RAG"]
    M4["Module 4<br/>Multi-Agent Systems"]
    M5["Module 5<br/>Responsible Agentic AI"]
    WA[/"Workflow Audit<br/>(anchor artifact)"/]

    M1 --> M2 --> M3 --> M4 --> M5
    M1 -. produces .-> WA
    WA -.-> M2
    WA -.-> M3
    WA -.-> M4
    WA -.-> M5

    classDef module stroke:#007a86,stroke-width:3px
    classDef artifact stroke:#ba0c2f,stroke-width:3px
    class M1,M2,M3,M4,M5 module
    class WA artifact
```

## Course description

This course moves from single [AI prompts](https://en.wikipedia.org/wiki/Prompt_engineering){target=_blank} to [AI agents](https://en.wikipedia.org/wiki/AI_agent){target=_blank} and [automated workflows](https://en.wikipedia.org/wiki/Workflow){target=_blank}: systems
that take actions, use tools, manage files and complete multi-step tasks for you. You start with the theory
of agents and finish with the structured agent frameworks that are used in industry.

The course follows a layered progression. Module 1 builds the conceptual foundation: it defines what agents are,
surveys the [no-code](https://en.wikipedia.org/wiki/No-code_development_platform){target=_blank}, low-code and code-first automation spectrum, and introduces hands-on agent
interaction through a language model run with [Ollama](https://ollama.com/){target=_blank} and an agent interface ([Openwork](https://openworklabs.com/){target=_blank}). The next three modules introduce three widely used open-source agent frameworks ([LangChain](https://www.langchain.com/){target=_blank},
[LangGraph](https://www.langchain.com/langgraph){target=_blank} and [CrewAI](https://crewai.com/){target=_blank}) through guided [Jupyter Notebook labs](https://jupyter.org/){target=_blank}. They cover reasoning
architectures, tool integration, memory, retrieval-augmented generation and multi-agent coordination.
Throughout, the emphasis is practical: you build working systems and test them.

The course closes with a module on responsible agentic AI. It covers production deployment,
evaluation, observability, security (the [OWASP Top 10 for LLM Applications](https://genai.owasp.org/){target=_blank}), and governance grounded in the
[EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689){target=_blank} and the [NIST AI Risk Management Framework (AI RMF 1.0)](https://www.nist.gov/itl/ai-risk-management-framework){target=_blank}.

The term is organized as five modules across 15 weeks, with homework for nearly every class meeting, a group
midterm project before Spring Break and a group final project at the end of the term.

## Course learning outcomes

Upon successful completion of this course, students will be able to:

1. Design an AI agent system specification that selects and justifies the reasoning architecture, memory configuration, retrieval pipeline, and multi-agent coordination pattern for a given task and deployment context.
2. Implement end-to-end AI agent pipelines integrating tool use, vector retrieval, conversational memory, multi-agent workflows, and observability instrumentation using current industry frameworks.
3. Diagnose failures in AI agent systems by analyzing reasoning traces, RAGAS evaluations, coordination logs, and observability data, attributing deficiencies to specific architectural causes.
4. Evaluate an AI agent system's production readiness across accuracy, cost, latency, safety, and coordination efficiency, and determine when multi-agent complexity is warranted.
5. Apply responsible AI governance frameworks (EU AI Act, NIST AI RMF) to classify risk, specify mitigations and human oversight checkpoints, and produce accountability documentation.

CS 591 has two additional outcomes; see
[Course information and syllabus](start-here/syllabus.md).

## Course overview

| # | Module | Key topics | Weeks | Dates |
| :--: | :-- | :-- | :--: | :-- |
| 1 | [**From Prompts to Pipelines:** Thinking Like an Automation Designer](modules/module-1/overview.md) | Agent loop; no-code/low-code/code-first spectrum; workflow decomposition; Ollama and Openwork; key vocabulary | 1-2 | January 19 to January 28 |
| 2 | [**Agent Reasoning Architectures and Tool Integration**](modules/module-2/overview.md) | Chain-of-Thought, ReAct, Tree of Thoughts, LATS; tool integration with LangChain; prompt engineering; trace evaluation; architectural trade-offs | 3-5 | February 2 to February 18 |
| 3 | [**Total Recall:** Memory Architectures and Retrieval-Augmented Generation](modules/module-3/overview.md) | Parametric vs. non-parametric memory; six-stage RAG pipeline; conversational memory types; retrieval optimization; RAGAS evaluation | 6-8 | February 23 to March 11 |
| 4 | [**Multi-Agent Systems**](modules/module-4/overview.md) | Coordination architectures; LangGraph multi-agent implementation; three-role pipeline design; CrewAI vs. LangGraph comparison; coordination failure diagnosis | 9-11 | March 23 to April 8 |
| 5 | [**Responsible Agentic AI:** Production Deployment, Evaluation, and Responsible AI](modules/module-5/overview.md) | Technical debt and production infrastructure; multi-dimensional evaluation and CI/CD; observability with LangSmith; OWASP Top 10; EU AI Act, NIST AI RMF, human-in-the-loop | 12-14 | April 13 to April 29 |

Spring Break is March 14 to March 21. Final project demonstrations begin in
week 15, on May 4 and May 6. The syllabus of record, with grading, due dates
and course policies, is in Canvas.

## Browse the course

* [Start here](start-here/index.md) - How the course works, course information and key dates, your course repository, and running the lab notebooks.
* [Modules](modules/index.md) - The five modules: lessons, reading guides, labs and lab notebooks, each module's main homework, and practice quizzes.
* [Guest lectures](guest-lectures/index.md) - Lectures the course team gave to other UNM courses, with slides and references.
* [Course design](course-design/index.md) - The learning design and development plan of the original course.
* [About](about/index.md) - License and attribution, how to contribute, and the agent-facing surface.
* [Update log](log.md) - Dated record of every change to the course site.

<div class="course-attribution" markdown>
[![CC BY 4.0](assets/cc-by.png){ width="100" }](https://creativecommons.org/licenses/by/4.0/){ target=_blank }
2026 The Regents of the University of New Mexico, [Center for Advanced Research Computing](https://carc.unm.edu/){ target=_blank }. Developed at the University of Arizona, [AI2S](https://responsibleai.arizona.edu/ai2s){ target=_blank } and the [Office of Responsible Artificial Intelligence](https://responsibleai.arizona.edu/){ target=_blank }, and released there under CC0. See [license and attribution](about/license-and-attribution.md).
</div>
