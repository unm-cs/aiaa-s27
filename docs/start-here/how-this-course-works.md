---
title: "How this course works"
description: "How CS 491 / CS 591 runs in Spring 2027: fifteen weeks and five modules, two meetings a week, homework turned in on GitHub and in Canvas, the two group projects, the grading weights and grade scale, what the quizzes on this site are for, and how each module's pages are laid out."
type: Guide
tags: [course, student-facing, schedule, homework, projects, groups, grading, canvas, github, workflow-audit]
time_estimate: "10 minutes"
status: stable
generated:
  by: "claude/fable-5-2"
  at: "2026-12-26T00:00:00Z"
sources:
  - id: canvas-syllabus
    resource: "https://canvas.unm.edu/courses/78449"
    title: "CS 491 / CS 591 AI Automation and Agents, Spring 2027: the syllabus of record in UNM Canvas (not public; UNM sign-in required; the CS 591 course is canvas.unm.edu/courses/78448)"
    author: "Tyson Swetnam"
  - id: wiki-home
    resource: "https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki"
    title: "AI Automation and Agents v2 wiki: Home (module page set)"
    author: "Carlos Lizárraga-Celaya; Michelle Yung"
    last_modified: "2026-08-28T19:24:31-07:00"
  - id: wiki-m1-overview
    resource: "https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Overview"
    title: "AI Automation and Agents v2 wiki: Module-1:-Overview (Workflow Audit, diagnostic self-survey)"
    author: "Carlos Lizárraga-Celaya; Michelle Yung"
    last_modified: "2026-07-22T16:32:11-07:00"
  - id: wiki-m2-overview
    resource: "https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-2:-Overview"
    title: "AI Automation and Agents v2 wiki: Module-2:-Overview (module checklist)"
    author: "Carlos Lizárraga-Celaya; Michelle Yung"
  - id: idss-mesa
    resource: "https://idss-mesa.github.io/"
    title: "MESA: Multidisciplinary Environment for Scientific Advancement (documentation and trainings: signing in to the MESA Portal)"
    author: "team:idss-mesa"
  - id: unm-nebulaone
    resource: "https://nebulaone-ai.unm.edu/"
    title: "nebulaONE at UNM (viewed 2026-12-24: the address shows only a Sign in with Microsoft button). That it is expected to open to students in January 2027 is the instructor's statement of 2026-12-24"
    author: "University of New Mexico"
---

# How this course works

*AI Automation and Agents* (CS 491 and CS 591) meets in person for fifteen
weeks in Spring 2027. You work through five modules, do homework for nearly
every class meeting, and build two projects with a group. This page describes
the term, the weekly rhythm, where your work is turned in, how the course is
graded, and how the module pages on this site are laid out.

!!! info "Canvas governs"

    The syllabus of record is in Canvas, with the grading, the due dates and
    the course policies. This page describes how the work is done, and
    [Grading](#grading) repeats the weights and the grade scale from the
    syllabus. It states no other policy. Where this site and Canvas disagree,
    follow Canvas and tell the instructor.
    [Course information and syllabus](syllabus.md) lists the settled facts
    and the key dates.

## The term

Class meets on Tuesday and Thursday, 11:00 a.m. to 12:15 p.m., from Tuesday,
January 19 to Thursday, May 6, 2027. That is 30 regular class meetings in 15
weeks of instruction.

| Weeks | Dates | What runs |
| :--: | :-- | :-- |
| 1-2 | January 19 to January 28 | [Module 1: From Prompts to Pipelines](../modules/module-1/overview.md) |
| 3-5 | February 2 to February 18 | [Module 2: Agent Reasoning Architectures and Tool Integration](../modules/module-2/overview.md) |
| 6-8 | February 23 to March 11 | [Module 3: Memory Architectures and Retrieval-Augmented Generation](../modules/module-3/overview.md). Midterm project demonstrations on March 9 and March 11 |
| - | March 14 to March 21 | Spring Break, no class |
| 9-11 | March 23 to April 8 | [Module 4: Multi-Agent Systems](../modules/module-4/overview.md) |
| 12-14 | April 13 to April 29 | [Module 5: Responsible Agentic AI](../modules/module-5/overview.md) |
| 15 | May 4 and May 6 | Final project demonstrations begin |
| Final meeting | Expected Tuesday, May 11, 2027, 12:30 to 2:30 p.m.; confirm in Canvas | Remaining final project demonstrations |

There is no midterm examination and no final examination. The class uses the
final meeting for project demonstrations.

## A week in the course

- **Two class meetings.** This is an in-person, hands-on class. Bring your
  laptop to every meeting.
- **Homework.** Homework is assigned for nearly every class meeting. See
  Canvas for each assignment and its due date.
- **The module's pages on this site.** The lessons, reading guides, labs and
  activities for the week are here. The schedule in the Canvas syllabus says
  which topics each week covers.
- **A module quiz in Canvas** at the end of each module.
- **Project work with your group**, once the groups are announced in week 3.
- **If you are in CS 591**, a short critique of a research paper for each
  module, and one paper discussion that you lead in class. See Canvas for
  the list of papers, the discussion schedule and each assignment.

## Homework

Homework builds the skills that the projects need. It is made up of:

- the module labs: two labs in Module 1 that you do in MESA Paseo with your
  CyVerse account (see [Work in MESA Paseo](mesa-paseo.md)), and one lab in a
  Jupyter notebook in each of Modules 2 to 5, which you open in MESA
  JupyterLab with the same account;
- the activities and worksheets on this site;
- a short quiz in Canvas at the end of each module.

Each module has one main homework. The module pages call these *hands-on
projects*.

| Module | Main homework | What you do |
| :--: | :-- | :-- |
| 1 | [Workflow Audit](../modules/module-1/workflow-audit.md) | Map three repetitive workflows from your own work or studies, score each one for how rule-based it is and how serious an error would be, and justify which automation approach fits |
| 2 | [Add your own tool](../modules/module-2/activities.md) | Extend the lab's LangChain agent with a tool that you define, test it with three prompts, and compare the agent's behavior before and after |
| 3 | [Retrieval optimization experiment](../modules/module-3/activities.md) | Run a controlled set of changes to a RAG pipeline, score the answers, keep an experiment log, and interpret RAGAS scores |
| 4 | [Framework comparison](../modules/module-4/activities.md) | Build the same three-role pipeline (Researcher, Analyst, Critic) in LangGraph and in CrewAI, and write a comparison report |
| 5 | [Comparative observability study](../modules/module-5/activities.md) | Run one agent under two or three configurations, analyze the traces in LangSmith, and recommend a configuration |

Every graded homework has a Canvas assignment, which says what to turn in and
when. An item on this site that has no Canvas assignment is practice.

### Turn in every homework in two places

Every homework has two steps, and both are required:

1. **Commit it to your course GitHub repository** and push it, so that it
   appears on GitHub.
2. **Turn it in through its Canvas assignment.** Upload the work in the form
   the assignment asks for, and include the link to the commit or folder in
   your repository.

Homework that is only on GitHub, or only in Canvas, is not turned in. The
Canvas copy is the graded one, and your grade and feedback come back to you
in Canvas. The GitHub copy is the open one. Module quizzes are the exception:
you take them in Canvas only, and nothing from a quiz goes on GitHub.

### Homework is open

Your course repository is public, so you can read your classmates' homework
and they can read yours. You may learn from a classmate's homework. When you
refer to it while you do your own, say so in your assignment: name the person
and say what you used, so that they get credit. In the GitHub copy, which is
public, use the person's GitHub username instead of their name.

### Homework and project work carry an AI-use note

You will use AI tools throughout this course. Every homework and every
project deliverable that you turn in includes a short AI-use note: which
tools you used, what you used them for, and what you checked. In CS 591 the
same goes for every paper critique and for the additional paper. If you have
nothing to disclose, say so in one line. Module quizzes and teammate
evaluations do not need a note. The generative AI rules are in the Canvas
syllabus. The University's principles for the use of AI are in UNM's
[Statement of Values, Ethics, and Principles for Artificial Intelligence at UNM](https://ai.unm.edu/guidelines-policies/statement-of-values-ethics-and-principles-for-artificial-intelligence-at-unm.pdf){target=_blank}
(PDF).

## The quizzes and the survey on this site are practice

| On this site | What it is in CS 491 and CS 591 |
| :-- | :-- |
| The practice questions at the end of each Module 1 lesson, and the chapter quizzes of Modules 2 to 5 | Ungraded practice. The answers and feedback are on the page, collapsed under *Show answer and feedback* |
| [Module 1 concept quiz](../modules/module-1/concept-quiz.md) | Ungraded practice, scored in your browser. Nothing is recorded |
| [Diagnostic survey](../modules/module-1/diagnostic-survey.md) | A preview copy. You take the survey itself in Canvas in week 1. It is ungraded |

The graded quizzes are in Canvas, one at the end of each module. See Canvas
for each quiz and its due date.

## The two projects and your group

You do both projects in a group of three to five students. Each group mixes
CS 491 and CS 591 students.

- **Interest statement.** You turn in a project interest statement through
  Canvas by Friday, January 29: your skills, your interests, and any dataset
  or partner that you bring.
- **Groups and leads.** The groups and their leads are announced in week 3.
  Each group has a lead. Graduate students are expected to lead groups.
  Undergraduates are not expected to lead a group, but may volunteer.
- **A repository on real datasets.** Every project is a GitHub repository
  built on real datasets. Your group creates its repository from the
  [team project template](https://github.com/unm-cs/aiaa-s27-team-project){target=_blank}.
- **Teammate evaluations.** After each project you evaluate the contribution
  of every teammate in a short, private Canvas form.

| Part | Midterm project | Final project |
| :-- | :-- | :-- |
| Covers | Modules 1 to 3: designing an agent system, reasoning and tool use, memory and retrieval | What Modules 4 and 5 teach: multi-agent coordination where it is warranted, evaluation, observability and responsible-AI documentation |
| Proposal | Friday, February 12 | Friday, March 26 |
| Progress check-in | Not a part | Friday, April 16 |
| Demonstration | In class on Tuesday, March 9 and Thursday, March 11 | In class on Tuesday, May 4 and Thursday, May 6, and in the final meeting |
| Repository | Friday, March 12 | The day of the final meeting, expected Tuesday, May 11, 2027; confirm in Canvas |

**Partners.** A group led by a graduate student does its final project for a
real partner and uses the partner's real datasets. A partner is a UNM faculty
member, a UNM center, or an early-adopter community member of
[MESA](https://idss-mesa.github.io/){target=_blank}, the Multidisciplinary
Environment for Scientific Advancement, an open-source, agentic AI platform
for research data. The guest lecture
[Agentic AI for Engineering Research](../guest-lectures/agentic-ai-for-engineering-research.md)
describes MESA and its tools. The instructor helps match groups with
partners. If you are a graduate student with your own thesis or laboratory
data, you may propose your advisor as the partner.

Each part of a project has a Canvas assignment, which says what to submit.

## Grading

Your final grade is a percentage from 0 to 100. It is the weighted sum of the
components below: the course does not add up points across components. The
percentage converts to a letter grade on the [grade scale](#grade-scale).

### Weights

| Component | CS 491 | CS 591 |
| :-- | :-: | :-: |
| Homework | 20% | 18% |
| Midterm project | 30% | 27% |
| Final project | 35% | 31.5% |
| Class participation | 15% | 13.5% |
| Graduate component (additional paper, mentoring, project leadership) | Not required | 10% |
| **Total** | **100%** | **100%** |

In CS 591, the four shared components keep the same proportions as in CS 491
and together make up 90% of the grade. The graduate component is the other
10%.

Module quizzes count as homework items. In CS 591, the five paper critiques
also count as homework, and the paper discussion that you lead counts toward
class participation. See Canvas for how the items inside a component are
counted, for example the homework items.

### How the projects are scored

Each project is scored in parts. The shares below are shares of that
project's grade, not of the course grade.

| Part | Midterm project | Final project |
| :-- | :-: | :-: |
| Proposal | 10% | 10% |
| Progress check-in | Not a part | 10% |
| Repository | 60% | 50% |
| Demonstration | 30% | 30% |
| **Total** | **100%** | **100%** |

The result is the group's grade on the project. Your own grade on the project
is the group's grade adjusted by your teammates' evaluations of you.

### Grade scale

UNM uses plus and minus letter grades. Your final percentage converts to a
letter grade as shown below. UNM does not assign the grades C-, D+, D or D-
to graduate students, so in CS 591 a final percentage below 73 is an F.

| Letter grade | CS 491: minimum percent | CS 591: minimum percent |
| :-- | :-: | :-: |
| A+ | 97 | 97 |
| A | 93 | 93 |
| A- | 90 | 90 |
| B+ | 87 | 87 |
| B | 83 | 83 |
| B- | 80 | 80 |
| C+ | 77 | 77 |
| C | 73 | 73 |
| C- | 70 | Not assigned |
| D+ | 67 | Not assigned |
| D | 63 | Not assigned |
| D- | 60 | Not assigned |
| F | Below 60 | Below 73 |

The instructor may lower these cut-offs and will never raise them. Apart from
that, percentages are not rounded up: 89.9 is below the cut-off of 90.

### Credit/no credit, Incomplete and audit

UNM's rules for these are in the
[UNM Catalog](https://catalog.unm.edu){target=_blank}. The dates that apply
this term are on the
[Registrar's semester deadline dates page](https://registrar.unm.edu/semester-deadline-dates/index.html){target=_blank}.
In brief:

- A grade of credit (CR) under credit/no credit (CR/NC) grading is the
  equivalent of at least a C.
- For graduate students, no more than 6 credit hours with a grade of C, C+ or
  CR count toward a graduate degree.
- A grade of Incomplete (I) is given only when circumstances beyond your
  control prevent you from finishing the work within the term.
- Auditing the course requires the instructor's written permission.

Talk with the instructor and with your advisor before you change your grade
mode (letter grade, credit/no credit or audit) or withdraw.

The late-work policy, regrade requests and the other course policies are in
the Canvas syllabus.

## Your course repository

In week 1 you create your course repository on your own GitHub account from
the
[course portfolio template](https://github.com/unm-cs/aiaa-s27-portfolio){target=_blank}.
The repository is public, and it publishes your course website with GitHub
Pages. The template's README has the setup steps. You turn in the address of
your repository and of your website through a Canvas assignment in week 1.

Because the repository is public, keep API keys, restricted data and other
people's private information out of it. If you have a concern about your work
being public under your name, talk with the instructor before you create the
repository. The [GitHub setup page](github-portfolio-setup.md) has more.

## How a module is laid out on this site

Module 1 is laid out by lesson, in the order of its class meetings. Modules 2
to 5 are laid out by type of page.

### Module 1: by lesson { #module-1-by-lesson }

Start from the [Module 1 overview](../modules/module-1/overview.md). It is
the pathway through the module: what to do for each class meeting, in order.

```mermaid
flowchart LR
  A[Overview:<br>the pathway] --> B[Lecture] --> C[Lessons<br>1 to 5] --> D[Labs<br>A and B] --> E[Workflow<br>Audit]
```

1. **Overview** - the pathway, the module's learning objectives, and what is
   homework and what is practice.
2. **Lectures** - the slides for a class meeting.
3. **Lessons** - five pages, one for each idea. Every lesson has the same
   parts: what you will be able to do, what you need first, the idea in one
   sentence, the lesson, what to read and watch, a reading guide, and
   practice questions under *Check your understanding*.
4. **Labs** - [Lab A](../modules/module-1/labs/lab-a-run-a-language-model.md)
   and [Lab B](../modules/module-1/labs/lab-b-hand-a-task-to-an-agent.md), one
   page each. Every lab has the same parts: what you will have done, what you
   need, numbered steps that each say what you should see, a check that it
   worked, what to do if it didn't, and how to turn it in. The two labs have
   no notebook. You do them with your CyVerse account, through MESA. Which
   MESA app the class uses, and the steps for it, are given in class and
   posted in Canvas. The install steps on the lab pages are for students who
   choose to run the labs on their own computer.
5. **The Workflow Audit** - the module's main homework, with its rubric and
   its discussion post and peer reply.

Module 1 also has the
[diagnostic survey](../modules/module-1/diagnostic-survey.md), three
**readings** (what an agent is, an automation-and-multi-agent-frameworks
comparison, and a summary of Wooldridge and Jennings' *Intelligent Agents*),
two **worksheets** (the AI agents glossary and the automation paradigms
comparison), the
[Module 1 concept quiz](../modules/module-1/concept-quiz.md), and a page of
additional resources. The pathway says where each one fits.

### Modules 2 to 5: by type of page { #modules-2-to-5 }

Modules 2 to 5 each have the same set of pages.

```mermaid
flowchart LR
  A[Overview] --> B[Foundational<br>concepts] --> C[Reading<br>guides] --> D[Activities] --> E[Lab<br>notebook] --> F[Chapter<br>quizzes] --> G[Additional<br>resources]
```

The navigation sidebar lists the pages in this order.

1. **Overview** - the module's introduction, topics, learning objectives and
   a checklist table of its chapters and deliverables. Read it first and come
   back to it as your checklist.
2. **Foundational concepts** - the five chapter lessons. Each chapter ends
   with its learning resources and a button to that chapter's practice quiz.
3. **Reading guides** - structured guides to the readings and videos each
   chapter draws on, with the questions you should be able to answer
   afterwards.
4. **Activities** - self-check prompts, the guided lab instructions, the
   module's main homework with its rubric, and the discussion post and peer
   reply.
5. **Lab notebook** - the Jupyter notebook for the guided lab,
   rendered as a page with a download button and a link to the file on
   GitHub. You run it in the GPU build of MESA JupyterLab or in Jupyter on
   your own computer. By default the notebook uses the course model,
   `qwen3.5:9b`, through the Ollama server in that build, with no API key
   for the model. See [Labs, notebooks, and API keys](labs-and-notebooks.md)
   before your first lab.
6. **Chapter quizzes** - five practice quizzes for the module. Commit to an
   answer before you open *Show answer and feedback*.
7. **Additional resources** (Modules 2 and 3) - optional further reading and
   tools.

!!! note "Words the module pages use"

    The module pages were written before this course became CS 491 and
    CS 591, and a few of their words mean something specific here.

    - A **hands-on project** on a module page is that module's main homework.
      In this course, *project* means the group midterm project or the group
      final project.
    - A **capstone** or a **project proposal** on a module page means that
      module's discussion post, which you write on your own. It is not the
      midterm project or the final project.
    - A **learner** is you, and **the LMS** is Canvas.

## The Workflow Audit

The Module 1 main homework is the
[**Workflow Audit**](../modules/module-1/workflow-audit.md), and the later
modules return to it. You identify three repetitive tasks from your own work or
studies, map each one with the Workflow Mapping Template (trigger, steps,
tools, conditional branches, output), score them on two dimensions (how
rule-based the task is and how severe the consequences of an error would be),
rank them by automation potential, and reflect on which automation paradigm
fits your top-ranked task.

Module 2 begins with your top-ranked workflow, and Modules 3 and 4 ask you to
design retrieval and multi-agent systems for your own domain. The diagnostic
survey's open-ended question ("Name one repetitive task at work or school
that you wish you could hand off") is where the audit starts. Choose genuine
workflows from your own practice, not generic examples.

## Tools you will use

Module 1 is deliberately tool-light, and the frameworks are introduced one at
a time afterwards.

| Tool | Where you use it |
| :-- | :-- |
| [GitHub](https://github.com/){target=_blank} | Your course repository and your group's project repositories, all term |
| A [CyVerse account](https://user.cyverse.org){target=_blank} and the [MESA Portal](https://mesa.cyverse.org){target=_blank} | The Module 1 labs and the lab notebooks of Modules 2-5: you sign in to the MESA Portal with your CyVerse account and work in a web browser, with nothing to install |
| [MESA Paseo](mesa-paseo.md) | The app the class works in, from week 1: coding agents, a terminal and a file browser on one screen, in a web browser. You do the Module 1 labs in it. Installing [Paseo](https://paseo.sh/){target=_blank} on your own computer is optional |
| [Ollama](https://ollama.com/){target=_blank} | Module 1 Lab A: you run a language model and observe what it can and cannot do without tools. Modules 2-5: the Ollama server in the GPU build of a MESA app runs the course model, `qwen3.5:9b`, for the lab notebooks. Installing Ollama on your own computer is optional |
| [Openwork](https://openworklabs.com/){target=_blank} | Module 1 Lab B, as the lab page is written: an open-source agent interface, pointed at an Ollama model. Installing Openwork on your own computer is optional |
| [Claude Desktop](https://claude.ai/download){target=_blank} (Cowork and Code) and n8n | Introduced and compared in Module 1 |
| [Jupyter](https://jupyter.org/){target=_blank} notebooks | The guided labs in Modules 2-5: you run each notebook in the GPU build of MESA JupyterLab with your CyVerse account, or in Jupyter on your own computer, which is optional |
| [LangChain](https://www.langchain.com/){target=_blank} | Module 2 (an agent with tools) and Module 3 (a RAG pipeline with Chroma) |
| [LangGraph](https://www.langchain.com/langgraph){target=_blank} | Module 4 (three-role pipeline) and Module 5 (instrumented agent) |
| [CrewAI](https://crewai.com/){target=_blank} | Module 4 (the same pipeline, for a framework comparison) |
| [LangSmith](https://smith.langchain.com){target=_blank} | Module 5 (tracing and evaluation); needs a LangSmith account and its API key |
| [nebulaONE](https://nebulaone-ai.unm.edu/){target=_blank} | UNM's own AI service, expected to open to students in January 2027. Its sign-in page asks you to sign in with Microsoft. It is optional: no lab or homework on this site needs it. If you use it for coursework, name it in your [AI-use note](#homework-and-project-work-carry-an-ai-use-note) |

You are not required to install Ollama, Openwork, Jupyter or any other
software on your own computer: a laptop with a current web browser is enough.
Installing Ollama, Openwork, Jupyter or
[Paseo](https://paseo.sh/){target=_blank} on your own computer is optional,
and nothing graded requires it. Paseo is an open-source
app that runs coding agents such as Claude Code, Codex and OpenCode behind
one interface. If you install Ollama, the course model, `qwen3.5:9b`, is a
download of about 6.6 to 7.6 GB, depending on the computer, and `qwen3.5:4b`
is a smaller choice at about 3.3 to 4.0 GB.

The labs use one open language model, `qwen3.5:9b`. In MESA, the Ollama
server in the GPU build of an app runs it, so you need no API key for the
model. Launching a GPU build needs GPU access on your CyVerse account. You
get it by enrolling in the course's
[CyVerse workshop](https://user.cyverse.org/workshops/221){target=_blank}.
A hosted model provider is an
optional alternative in the lab notebooks and needs its own API key. Any
paid tools for the labs are announced in Canvas.
[Labs, notebooks, and API keys](labs-and-notebooks.md) explains how the lab
notebooks run and how to handle API keys safely.

## Where to go next

- Open Canvas for your section and read the syllabus there. Then read
  [Course information and syllabus](syllabus.md) for the settled facts and
  the key dates.
- Create your course repository: see the
  [GitHub setup page](github-portfolio-setup.md).
- Create your CyVerse account and enroll in the course's CyVerse workshop:
  see [What you need](syllabus.md#what-you-need).
- Start with the [Module 1 overview](../modules/module-1/overview.md).
- Module overviews: [Module 1](../modules/module-1/overview.md) -
  [Module 2](../modules/module-2/overview.md) -
  [Module 3](../modules/module-3/overview.md) -
  [Module 4](../modules/module-4/overview.md) -
  [Module 5](../modules/module-5/overview.md).
- Before Module 2, read
  [Labs, notebooks, and API keys](labs-and-notebooks.md).
