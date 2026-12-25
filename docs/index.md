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
[:material-calendar-month: Schedule](schedule.md){ .md-button .md-button--primary }
[:material-view-module: Modules](modules/index.md){ .md-button }
[:material-presentation-play: Lectures](lectures/index.md){ .md-button }
[:material-file-document-outline: Syllabus](start-here/syllabus.md){ .md-button }
</div>

</div>

## Find your way

<div class="grid cards" markdown>

-   :material-calendar-month:{ .lg .middle } __Schedule__

    ---

    The term week by week: the thirty class meetings, the module each week
    belongs to, and the dates to know.

    [:octicons-arrow-right-24: Schedule](schedule.md)

-   :material-view-module:{ .lg .middle } __Modules__

    ---

    The five modules: lessons, reading guides, labs, each module's main
    homework and practice quizzes. The term starts with
    [Module 1](modules/module-1/overview.md).

    [:octicons-arrow-right-24: Modules](modules/index.md)

-   :material-presentation-play:{ .lg .middle } __Lectures__

    ---

    The slides for the class meetings, in the order they are given.

    [:octicons-arrow-right-24: Lectures](lectures/index.md)

-   :material-file-document-outline:{ .lg .middle } __Syllabus__

    ---

    The settled facts: sections, meeting times, what you need, graded work,
    learning outcomes and key dates. The syllabus of record is in Canvas.

    [:octicons-arrow-right-24: Course information and syllabus](start-here/syllabus.md)

-   :material-rocket-launch:{ .lg .middle } __Start here__

    ---

    How the course works, your course repository on GitHub, the app the
    class works in, and how to run the labs.

    [:octicons-arrow-right-24: Start here](start-here/index.md)

-   :material-information-outline:{ .lg .middle } __About__

    ---

    License and attribution, how to contribute, the guide for AI agents,
    guest lectures, course design and the update log.

    [:octicons-arrow-right-24: About](about/index.md)

</div>

Assignments, due dates, grades and announcements are in Canvas:
[CS 491](https://canvas.unm.edu/courses/78449){target=_blank} or
[CS 591](https://canvas.unm.edu/courses/78448){target=_blank}.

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

## The five modules

| # | Module | Key topics | Weeks | Dates |
| :--: | :-- | :-- | :--: | :-- |
| 1 | [**From Prompts to Pipelines:** Thinking Like an Automation Designer](modules/module-1/overview.md) | Agent loop; no-code/low-code/code-first spectrum; workflow decomposition; Ollama and Openwork; key vocabulary | 1-2 | January 19 to January 28 |
| 2 | [**Agent Reasoning Architectures and Tool Integration**](modules/module-2/overview.md) | Chain-of-Thought, ReAct, Tree of Thoughts, LATS; tool integration with LangChain; prompt engineering; trace evaluation; architectural trade-offs | 3-5 | February 2 to February 18 |
| 3 | [**Total Recall:** Memory Architectures and Retrieval-Augmented Generation](modules/module-3/overview.md) | Parametric vs. non-parametric memory; six-stage RAG pipeline; conversational memory types; retrieval optimization; RAGAS evaluation | 6-8 | February 23 to March 11 |
| 4 | [**Multi-Agent Systems**](modules/module-4/overview.md) | Coordination architectures; LangGraph multi-agent implementation; three-role pipeline design; CrewAI vs. LangGraph comparison; coordination failure diagnosis | 9-11 | March 23 to April 8 |
| 5 | [**Responsible Agentic AI:** Production Deployment, Evaluation, and Responsible AI](modules/module-5/overview.md) | Technical debt and production infrastructure; multi-dimensional evaluation and CI/CD; observability with LangSmith; OWASP Top 10; EU AI Act, NIST AI RMF, human-in-the-loop | 12-14 | April 13 to April 29 |

Spring Break is March 14 to March 21. Final project demonstrations begin in
week 15, on May 4 and May 6. The [schedule](schedule.md) has every class
meeting, and the syllabus of record, with grading, due dates and course
policies, is in Canvas.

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

[Course information and syllabus](start-here/syllabus.md) has the course
description and the learning outcomes, and
[How this course works](start-here/how-this-course-works.md) explains
homework, the two group projects and how a module is laid out on this site.

<div class="course-attribution" markdown>
[![CC BY 4.0](assets/cc-by.png){ width="100" }](https://creativecommons.org/licenses/by/4.0/){ target=_blank }
2026 The Regents of the University of New Mexico, [Center for Advanced Research Computing](https://carc.unm.edu/){ target=_blank }. Developed at the University of Arizona, [AI2S](https://responsibleai.arizona.edu/ai2s){ target=_blank } and the [Office of Responsible Artificial Intelligence](https://responsibleai.arizona.edu/){ target=_blank }, and released there under CC0. See [license and attribution](about/license-and-attribution.md).
</div>
