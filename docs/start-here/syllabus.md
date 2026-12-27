---
title: "Course information and syllabus"
description: "The settled facts about CS 491 / CS 591 AI Automation and Agents, Spring 2027: sections, meeting times, instructor, prerequisites, learning outcomes, required accounts, graded work, module weeks and key dates. The full syllabus is in UNM Canvas."
type: Reference
tags: [course, student-facing, syllabus, course-information, learning-outcomes, schedule, key-dates]
status: stable
generated:
  by: "claude/fable-5-2"
  at: "2026-12-26T00:00:00Z"
sources:
  - id: canvas-syllabus
    resource: "https://canvas.unm.edu/courses/78449"
    title: "CS 491 / CS 591 AI Automation and Agents, Spring 2027: the syllabus of record in UNM Canvas (not public; UNM sign-in required; the CS 591 course is canvas.unm.edu/courses/78448)"
    author: "Tyson Swetnam"
  - id: syllabus-v2
    resource: "https://github.com/unm-cs/aiaa-s27/blob/main/docs/assets/files/AI_Automation_Agents_Syllabus_v2.pdf"
    title: "AI Automation & Agents — Course Syllabus v2.0 (revised April 2026), the origin document"
    author: "University of Arizona Online; Arizona Institute for Artificial Intelligence (AI2S)"
  - id: wiki-home
    resource: "https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki"
    title: "AI Automation and Agents v2 wiki: Home (course description, learning outcomes, course overview table)"
    author: "Carlos Lizárraga-Celaya; Michelle Yung"
    last_modified: "2026-08-28T19:24:31-07:00"
  - id: idss-mesa
    resource: "https://idss-mesa.github.io/"
    title: "MESA: Multidisciplinary Environment for Scientific Advancement (documentation and trainings: signing in to the MESA Portal, CPU and GPU builds of an app, local models on a GPU)"
    author: "team:idss-mesa"
  - id: cyverse-workshop
    resource: "https://user.cyverse.org/workshops/221"
    title: "CyVerse User Portal: the course's workshop page (a CyVerse account is needed to view it). What enrolling gives an account is the instructor's statement of 2026-12-15"
    author: "team:cyverse"
  - id: cyverse-account
    resource: "https://learning.cyverse.org/home/account/"
    title: "CyVerse Learning Center: creating a CyVerse account (the confirmation email)"
    author: "team:cyverse"
  - id: unm-nebulaone
    resource: "https://nebulaone-ai.unm.edu/"
    title: "nebulaONE at UNM (viewed 2026-12-24: the address shows only a Sign in with Microsoft button). That it is expected to open to students in January 2027 is the instructor's statement of 2026-12-24"
    author: "University of New Mexico"
---

# Course information and syllabus

*AI Automation and Agents* is taught in Spring 2027 as CS 491 for
undergraduate students and CS 591 for graduate students, in the Department of
Computer Science at the University of New Mexico. The two sections meet
together.

!!! info "The full syllabus is in Canvas, and Canvas governs"

    This page carries only the settled facts about the course. The syllabus
    of record is in UNM Canvas. It has the grading weights, the grade scale,
    the late-work and attendance policies, office hours, the classroom and
    the University statements. Use the Canvas course for the section you are
    registered in. Where this site and Canvas disagree, Canvas governs.
    The weights and the grade scale are also on this site, under
    [Grading](how-this-course-works.md#grading).

    The University's principles for the use of AI are in UNM's
    [Statement of Values, Ethics, and Principles for Artificial Intelligence at UNM](https://ai.unm.edu/guidelines-policies/statement-of-values-ethics-and-principles-for-artificial-intelligence-at-unm.pdf){target=_blank}
    (PDF).

    [:material-school: CS 491 in Canvas](https://canvas.unm.edu/courses/78449){ .md-button target=_blank }
    [:material-school: CS 591 in Canvas](https://canvas.unm.edu/courses/78448){ .md-button target=_blank }

[:material-map-marker-path: How this course works](how-this-course-works.md){ .md-button }

## Course information

| Item | Details |
| :-- | :-- |
| Title | AI Automation and Agents |
| Course | CS 491-002 (CRN 85293, undergraduate) and CS 591-005 (CRN 85292, graduate), cross-listed |
| Department | Department of Computer Science, School of Engineering, University of New Mexico |
| Term | Spring 2027 |
| Credit | 3 credit hours |
| Format | In person |
| Meetings | Tuesday and Thursday, 11:00 a.m. to 12:15 p.m. |
| First meeting | Tuesday, January 19, 2027 |
| Last regular meeting | Thursday, May 6, 2027 |
| Location | See Canvas |
| Office hours | See Canvas |
| Canvas | [CS 491](https://canvas.unm.edu/courses/78449){target=_blank}; [CS 591](https://canvas.unm.edu/courses/78448){target=_blank} |
| Course materials | This site. There is no required textbook |

## Instructor of record

**Tyson Swetnam**
Center for Advanced Research Computing (CARC), University of New Mexico
<tswetnam@unm.edu>

## Course description

This course moves from single AI prompts to AI agents and automated
workflows: systems that take actions, use tools, manage files and complete
multi-step tasks for you. You start with the theory of agents and finish with
the structured agent frameworks that are used in industry.

The course follows a layered progression. Module 1 builds the conceptual
foundation: it defines what agents are, surveys the no-code, low-code and
code-first automation spectrum, and introduces hands-on agent interaction
through a language model run with Ollama and an agent interface (Openwork).
The next
three modules introduce three widely used open-source agent frameworks
(LangChain, LangGraph and CrewAI) through guided Jupyter Notebook labs.
They cover reasoning architectures, tool integration, memory,
retrieval-augmented generation (RAG) and multi-agent coordination.
Throughout, the emphasis is practical: you build working systems and test
them.

The course closes with a module on responsible agentic AI. It covers
production deployment, evaluation, observability, security (the OWASP Top 10
for LLM Applications), and governance grounded in the EU AI Act and the NIST
AI Risk Management Framework (AI RMF 1.0).

The term is organized as five modules across 15 weeks, with homework for
nearly every class meeting, a group midterm project before Spring Break and a
group final project at the end of the term.

## Prerequisites and expected background

There is no course prerequisite. Students outside Computer Science are
welcome, including students in other engineering and science programs.

You should arrive with basic Python programming skills. That means you can:

- write and run a script or a notebook;
- use functions, lists and dictionaries;
- install a package.

Experience with the command line, Git and GitHub is helpful, and these are
taught as they are needed. You do not need a prior course in machine learning
or AI.

- **CS 591** requires graduate standing. If you cannot register for CS 591,
  email the instructor.
- **CS 491** registration is restricted to students admitted to the School of
  Engineering. If you are an undergraduate in another college and want to
  take the course, email the instructor about a registration override.

To check your readiness, take the ungraded
[diagnostic survey](../modules/module-1/diagnostic-survey.md) in Canvas in
week 1. If your answers show a gap in Python, or if you have never used a
Jupyter notebook, talk with the instructor in the first week.

## Learning outcomes

Upon successful completion of this course, students will be able to:

1. **Design** an AI agent system specification that selects and justifies the
   reasoning architecture, memory configuration, retrieval pipeline, and
   multi-agent coordination pattern for a given task and deployment context.
2. **Implement** end-to-end AI agent pipelines integrating tool use, vector
   retrieval, conversational memory, multi-agent workflows, and observability
   instrumentation using current industry frameworks.
3. **Diagnose** failures in AI agent systems by analyzing reasoning traces,
   RAGAS evaluations, coordination logs, and observability data, attributing
   deficiencies to specific architectural causes.
4. **Evaluate** an AI agent system's production readiness across accuracy,
   cost, latency, safety, and coordination efficiency, and determine when
   multi-agent complexity is warranted.
5. **Apply** responsible AI governance frameworks (EU AI Act, NIST AI RMF) to
   classify risk, specify mitigations and human oversight checkpoints, and
   produce accountability documentation.

In addition, students in CS 591 will be able to:

6. **Critically evaluate** primary research literature on agent systems and
   lead a technical discussion of it.
7. **Lead** a project team and mentor less experienced teammates through the
   design, building and evaluation of an agentic system for a research
   partner using real data, and communicate that work in writing with
   reference to the literature.

## What you need

**A laptop.** Bring a laptop to every class. A laptop with a current web
browser is enough. You are not required to install Ollama, Paseo, Openwork,
Jupyter or any other software on your own computer. You do the labs with your
CyVerse account, through MESA, in a web browser. The app the class works in
is MESA Paseo, from week 1. The lab notebooks of Modules 2 to 5 open in a
second MESA app, MESA JupyterLab.

**Accounts.** You need:

- a UNM NetID, for Canvas;
- a GitHub account, for your course repository and your group's project
  repositories (see the [GitHub setup page](github-portfolio-setup.md));
- a CyVerse account, for MESA Paseo, the app the class works in, and for
  the lab notebooks of Modules 2 to 5. The account is free. The steps are
  below;
- a LangSmith account, for the Module 5 labs.

**CyVerse account and workshop.** Do these four steps in week 1. The
[Work in MESA Paseo](mesa-paseo.md) tutorial, which you also do in week 1, is
the first page that needs the GPU build.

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
3. Enrolling in the workshop gives your account access to the interactive
   apps the labs use, including the GPU builds. You do not send a separate
   access request.
4. Sign in to the [MESA Portal](https://mesa.cyverse.org){target=_blank}
   with the same account.

If the workshop page says your enrollment is pending approval, if you cannot
enroll, or if an app will not launch after you have enrolled, tell the
instructor. Also tell the instructor if you already have a CyVerse account
under another email address.

**CyVerse and MESA.** [MESA](https://idss-mesa.github.io/){target=_blank} is
the Multidisciplinary Environment for Scientific Advancement, an open-source,
agentic AI platform for research data. It is supported by the U.S. National
Science Foundation, with teams at UNM, the University of Arizona and
UNC-Chapel Hill / RENCI. You sign in to the MESA Portal with your CyVerse
account (see the
[sign-in tutorial](https://idss-mesa.github.io/trainings/tutorials/sign-in/){target=_blank}).
The portal's featured apps run in a web browser on CyVerse, with AI
coding-agent command-line tools already installed, so there is nothing to
install on your computer. The app the class works in is MESA Paseo, which
puts coding agents, a terminal and a file browser on one screen:
[Work in MESA Paseo](mesa-paseo.md) has the steps, and you do the Module 1
labs in it. MESA JupyterLab is a second app, where you open the lab notebooks
of Modules 2 to 5, because Paseo shows a notebook as plain text:
[Labs, notebooks, and API keys](labs-and-notebooks.md) has the steps. Each
app has a standard build and a GPU build, and the GPU build runs an
[Ollama](https://ollama.com/){target=_blank} server that serves a language
model. The class uses the GPU build. Any step that is specific to this class
is given in class and posted in Canvas.

**Optional software on your own computer.** You may install Ollama, Paseo,
Openwork or Jupyter on your own computer. This is optional, and nothing
graded requires it. Ollama runs language models on your own computer; the
course model, `qwen3.5:9b`, is a download of about 6.6 to 7.6 gigabytes,
depending on the computer, and `qwen3.5:4b` is a smaller choice at about 3.3
to 4.0 gigabytes. [Paseo](https://paseo.sh/){target=_blank} is an
open-source app that runs coding agents such as Claude Code, Codex and
OpenCode behind one interface; the class uses it in MESA, and a copy on your
own computer is optional. [Openwork](https://openworklabs.com/){target=_blank}
is an open-source agent interface that you can point at an Ollama model.
[Jupyter](https://jupyter.org/){target=_blank} on your own computer is a
second way to run the lab notebooks of Modules 2 to 5.
[Lab A](../modules/module-1/labs/lab-a-run-a-language-model.md) and
[Lab B](../modules/module-1/labs/lab-b-hand-a-task-to-an-agent.md) of
Module 1 have the install steps for Ollama and Openwork, and
[Labs, notebooks, and API keys](labs-and-notebooks.md) has them for Jupyter
and for the model.

**An AI service from UNM.** UNM has its own AI service,
[nebulaONE](https://nebulaone-ai.unm.edu/){target=_blank}. It is expected to
open to students in January 2027. Its sign-in page asks you to sign in with
Microsoft. It is one more AI tool that you can use. No lab or homework on
this site needs it, and it does not replace your CyVerse account. Whether and
how you may use an AI tool for coursework is in the generative AI rules in
the Canvas syllabus.

**Model access.** The labs use one open language model, `qwen3.5:9b`
(Qwen3.5, 9 billion parameters). In MESA, the Ollama server in the GPU build
of an app runs it, so you need no API key for the model. In a terminal in
the app you run `ollama-setup` once per session, which downloads the model.
Launching a GPU build needs GPU access on your CyVerse account. You get it by
enrolling in the course's
[CyVerse workshop](https://user.cyverse.org/workshops/221){target=_blank}.
The four lab notebooks can also be set to a hosted model provider, which
needs that provider's API key. That is optional. The Module 5 lab needs a
LangSmith API key for tracing, whichever model you use. Any paid tools for
the labs are announced in Canvas. The labs have not yet been run with this
model or in MESA. [Labs, notebooks, and API keys](labs-and-notebooks.md)
explains how the lab notebooks run and how to keep API keys out of your
work.

## Graded work

The work below is what the course grades. How much each item counts and the
grade scale are under [Grading](how-this-course-works.md#grading) on
*How this course works*. The late-work policy is in the Canvas syllabus.
There is no midterm examination and no final examination.

- **Homework.** Homework is assigned for nearly every class meeting: the
  module labs, activities and worksheets on this site, plus a short quiz in
  Canvas at the end of each module.
- **Midterm project.** A group project on Modules 1 to 3: your group builds a
  working agent or automated workflow on a real dataset, delivers it as a
  GitHub repository, and demonstrates it in class in week 8.
- **Final project.** A group project that uses what Modules 4 and 5 teach,
  delivered as a GitHub repository built on real datasets and demonstrated at
  the end of the term.
- **Class participation.** Your attendance and participation in class; your
  comments, issues and reviews on classmates' repositories and your posts in
  Canvas discussions; the help you give other students; and how often other
  students credit your homework.
- **Teammate evaluations.** After each project you evaluate the contribution
  of every teammate in a short, private Canvas form. Your own grade on a
  project is the group's grade adjusted by those evaluations.
- **Graduate component (CS 591 only).** An additional paper that you write on
  your own, mentoring the undergraduates in your group, and project
  leadership.
- **Graduate-level work inside the shared components (CS 591 only).** As part
  of homework, you write a short critique of a research paper for each
  module. You choose each paper from a list posted in Canvas, you write the
  critique on your own, and you turn it in through its Canvas assignment. As
  part of class participation, you lead one paper discussion in class during
  weeks 3 to 14. The schedule of paper discussions is posted in Canvas.

[How this course works](how-this-course-works.md) describes how homework is
turned in, how the project groups work, and what the quizzes on this site are
for.

## Modules and weeks

| Weeks | Dates (Tuesday to Thursday) | Module | Key topics |
| :--: | :-- | :-- | :-- |
| 1-2 | January 19 to January 28 | [**Module 1: From Prompts to Pipelines**](../modules/module-1/overview.md) | The agent loop; no-code, low-code and code-first automation; workflow decomposition; labs with Ollama and Openwork |
| 3-5 | February 2 to February 18 | [**Module 2: Agent Reasoning Architectures and Tool Integration**](../modules/module-2/overview.md) | Chain-of-Thought, ReAct, Tree of Thoughts and LATS; tool integration with LangChain; prompt engineering; reading reasoning traces; architectural trade-offs |
| 6-8 | February 23 to March 11 | [**Module 3: Memory Architectures and Retrieval-Augmented Generation**](../modules/module-3/overview.md) | Parametric and non-parametric memory; the six-stage RAG pipeline; conversational memory; retrieval optimization; RAGAS evaluation. Midterm project demonstrations in week 8 |
| - | March 14 to March 21 | Spring Break | No class |
| 9-11 | March 23 to April 8 | [**Module 4: Multi-Agent Systems**](../modules/module-4/overview.md) | Coordination patterns; LangGraph, AutoGen and CrewAI; a three-role pipeline in LangGraph; coordination failures; when multi-agent systems add value |
| 12-14 | April 13 to April 29 | [**Module 5: Responsible Agentic AI**](../modules/module-5/overview.md) | From prototype to production; evaluating agents; observability with LangSmith; the OWASP Top 10 for LLM Applications; the EU AI Act and the NIST AI RMF; human oversight |
| 15 | May 4 and May 6 | Final project demonstrations | Demonstrations begin on Tuesday, May 4 and continue on Thursday, May 6 |

## Key dates

These dates come from the schedule in the Canvas syllabus. The schedule may
change, and changes are announced in class and in Canvas. Canvas has the due
date and time of every assignment, including the weekly homework that this
table does not list.

| Date | What happens or is due |
| :-- | :-- |
| Week 1 (January 19 and 21) | Diagnostic survey, taken in Canvas (ungraded). The address of your course repository and of your course website, turned in through its Canvas assignment |
| Friday, January 29 | Project interest statement; Module 1 quiz. CS 591: critique 1 |
| Week 3 (February 2 and 4) | Project groups and leads announced. CS 591: paper discussions begin and run through week 14 |
| Friday, February 12 | Midterm project proposal |
| Friday, February 19 | Module 2 quiz. CS 591: critique 2 |
| Tuesday, March 9 and Thursday, March 11 | Midterm project demonstrations, in class |
| Friday, March 12 | Midterm project repository; teammate evaluations; Module 3 quiz. CS 591: critique 3 |
| March 14 to March 21 | Spring Break, no class |
| Friday, March 26 | Final project proposal |
| Friday, April 9 | Module 4 quiz. CS 591: critique 4 |
| Friday, April 16 | Final project progress check-in |
| Friday, April 30 | Module 5 quiz. CS 591: critique 5 |
| Tuesday, May 4 and Thursday, May 6 | Final project demonstrations begin |
| Final meeting: expected Tuesday, May 11, 2027, 12:30 to 2:30 p.m.; confirm in Canvas | Remaining final project demonstrations. The final project repository, the teammate evaluations and the CS 591 additional paper are due that day |

??? note "Where this course came from"

    This course grew out of *AI Automation & Agents*, a course developed at
    the University of Arizona. The
    [University of Arizona syllabus (v2.0, April 2026)](../assets/files/AI_Automation_Agents_Syllabus_v2.pdf){target=_blank}
    is kept in this repository as the origin document. It describes the
    original non-credit, self-paced course, with Modules 2 to 5 under their
    original titles, centred on Claude Cowork, n8n, MCP and Claude Code.
    Nothing in it sets a requirement for CS 491 or CS 591. The module pages
    on this site are the current course content, and the syllabus in Canvas
    governs. See
    [License and attribution](../about/license-and-attribution.md) for the
    full history.
