---
title: Module 5 Activities
description: Self-check prompts, the LangSmith observability guided lab and comparative observability project, and the capstone Responsible Deployment Plan peer discussion for Module 5.
type: Activity
tags:
- module-5
- student-facing
- activities
- production
- evaluation
- langsmith
- owasp
- eu-ai-act
- nist-ai-rmf
- jupyter
module: 5
status: stable
stale_after: '2027-09-01T00:00:00Z'
generated:
  by: process:scripts/migrate_wiki.py
  at: '2026-09-08T00:00:00Z'
sources:
- id: wiki-v2
  resource: https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-5:-Activities
  title: 'AI Automation and Agents v2 wiki: Module-5:-Activities'
  author: Carlos Lizárraga-Celaya; Michelle Yung
  last_modified: '2026-08-19T17:28:38-07:00'
authorship:
  created: '2026-05-15'
  updated: '2026-08-19'
  contributors:
  - C. Lizárraga
  - M. Yung
wiki_page: Module-5:-Activities
---
# Module 5 Activities

The Module 5 activities in order. The guided lab and the comparative study share one notebook, which you commit to your course GitHub repository and turn in through Canvas under the same filename.

```mermaid
flowchart TD
    A["Self-check prompts"] --> B["Guided lab"]
    B -- same notebook --> C["Comparative study"]
    B --> G["GitHub and Canvas"]
    C --> G
    C --> D["Capstone post"]
    D --> E["Peer reply"]
    D --> L["Canvas discussion"]
    E --> L
```

!!! info "In CS 491 and CS 591"

    The guided lab and the hands-on project (the comparative observability study) on this page are homework, and the hands-on project is the main homework of Module 5. Commit each one to your course GitHub repository and turn it in through its Canvas assignment. The Canvas copy is the graded one. The self-check prompts are practice unless Canvas has an assignment for them. For every assignment and its due date, including the discussion post and peer reply, see Canvas. The capstone on this page is this module's discussion post, which you write on your own. It is not the group midterm project or the group final project.

## Self-Check Prompts

*Estimated time: ~20 minutes*

Before moving on, answer the three prompts in a notes document or on a piece of paper. These won't be submitted or graded, they're meant to help you recall what you've learned. If you're unsure how to answer, revisit the relevant reading before continuing.

#### Prompt 1 - Where a Human Has to Approve

Pick an agent you have built or proposed in this course and find its riskiest action — the one that would be hardest to undo. Would you let it run unattended? If not, what does the reviewer need to see in order to approve it responsibly? ("The agent's final answer" is usually not enough.)

#### Prompt 2 - What the Trace Tells You That the Output Doesn't

Your agent returns a correct answer, but it takes 40 seconds and costs four times what you expected. The final output alone cannot tell you why. Name three specific things you would look for in the trace, and what each one would point to as the cause.

#### Prompt 3 - Why One Metric Isn't Enough

Describe a change to an agent that would improve one evaluation dimension while making another worse. Use two of the six dimensions (task accuracy, safety, resource efficiency, robustness, fairness, observability) and be concrete about the change. Then say which dimension you would protect with an automated test, and which one you would not trust a test to judge.

## Guided Lab Exercise — LangSmith Observability

*Estimated time: ~60 minutes*

!!! warning "Platform setup — read before starting"

    The lab is a Jupyter notebook. You run it in the GPU build of MESA JupyterLab, in a web browser, with your CyVerse account, so there is nothing to install. Running it in Jupyter on your own computer is optional. [Labs, notebooks, and API keys](../../start-here/labs-and-notebooks.md) has the steps. You will need a LangSmith account at [smith.langchain.com](https://smith.langchain.com){target=_blank} and its API key, for observability tracing, whichever model you use. The notebook needs a language model. By default it uses the course model, `qwen3.5:9b`, through the Ollama server in the GPU build of MESA JupyterLab, so you need no API key for the model. Before you start, open a terminal in the app and run `ollama-setup`. Do this once per session: it downloads the model, which is deleted when the app ends. Launching a GPU build needs GPU access on your CyVerse account. You get it by enrolling in the course's [CyVerse workshop](https://user.cyverse.org/workshops/221){target=_blank}. The notebook can also be set to the NVIDIA API, Hugging Face Inference Providers, Groq or OpenAI, each of which needs its own API key. That is optional. Any paid tools for the labs are announced in Canvas.

In this lab, you will instrument a two-tool agent with LangSmith tracing, run it on 10 test prompts spanning five categories (factual, calculation, multi-step, format and safety), and explore what the resulting traces reveal about how your agent actually behaves. The agent's search tool returns simulated results so that every run is reproducible; the notebook shows how to switch to a live DuckDuckGo search if you want one.

**Open the lab notebook:** [Module5_Learner_Starter.ipynb](lab-notebook.md)

### Guided lab notebook flow

The notebook walks you through a complete observability instrumentation sequence:

1. Build a ReAct agent with two tools, search and a calculator, using LangChain's `create_agent`, which runs on LangGraph.
2. Configure LangSmith tracing and verify traces appear in your dashboard.
3. Execute the agent on the 10 test prompts with structured metadata tags for filtering.
4. Compute observability metrics (latency distribution, token consumption, error rate) from trace data.
5. Interpret what the metrics and traces reveal about how your agent behaves.

All detailed instructions, code scaffolding, and reflection questions are embedded directly in the notebook.

!!! info "What to submit"

    **GitHub and Canvas**: This is homework, so it goes in two places. Commit the notebook to your course GitHub repository, and turn it in through its Canvas assignment. The Canvas copy is the graded one. See Canvas for the assignment and its due date. Submit the `.ipynb` file with Lab A complete — all cells executed with output visible, and all 10 traces confirmed in LangSmith. Filename: `Module5_Lab_[YourName].ipynb`.

## Hands-On Project: Comparative Observability Study

*Estimated time: ~2 hours*

In this project, you will continue in the same notebook from the guided lab to design and execute a controlled experiment comparing 2–3 agent configurations on the same prompts, then write an evidence-based recommendation report.

### Project notebook flow

The notebook walks you through a comparative observability study:

1. Define a hypothesis and experimental conditions — pick one variable to test (e.g., system prompt detail level, temperature, or tool availability) while keeping everything else constant.
2. Run each configuration on the same 10 test prompts from the guided lab, collecting traces and metrics for each condition.
3. Compute comparative metrics (average latency, p90 latency, average output length, success rate) across conditions.
4. Write a Recommendation Report with a trade-off analysis specifying which configuration to deploy under which conditions.

Detailed instructions are embedded directly in the notebook.

!!! info "What to submit"

    **GitHub and Canvas**: This is homework, so it goes in two places. Commit the notebook to your course GitHub repository, and turn it in through its Canvas assignment. The Canvas copy is the graded one. See Canvas for the assignment and its due date. Submit the completed `.ipynb` file (guided lab + hands-on project) with all cells executed and output visible. Your Comparative Observability Report must include: hypothesis, results table, analysis (minimum 200 words), and a deployment recommendation with trade-off matrix. Filename: `Module5_Lab_[YourName].ipynb`.

## Peer Discussion: Capstone — Responsible Deployment Plan

You have been carrying one agent system through the discussion posts since Module 2. In this final post, revise that design with what you now know and add a plan for deploying it responsibly.

### Part A: Discussion Post

Post to the Module 5 Discussion Forum addressing all four sections.

**Section 1 — Revised Design**

Restate your agent system in a few sentences: what it does, who uses it, what it produces. Then name two things you would change about your earlier design, and what you learned that changed your mind — your Module 3 or 4 results, the framework trade-offs from Chapter 2, or what the lab traces showed you. If nothing changed, defend your design against one alternative you rejected.

**Section 2 — Open Questions about Deployment**

Deployment is its own discipline, and this module only opened the door to it. So rather than a deployment plan, give us the questions you would still need answered — two or three of them, with where you would go to find each answer.

Aim for questions whose answers would change your design, not ones a tutorial would settle. Two examples: "Would my organization allow prompt content to leave its network, or do I need self-hosted observability?" and "How often does my source data change, and who is responsible for re-indexing it when it does?"

**Section 3 — Risk and Governance**

* Which EU AI Act tier does your system fall in? Justify it in two sentences, citing the criterion — and remember the tier depends on what your agent's output affects, not how it's built.
* Name your three biggest risks, using the NIST RMF functions (Govern, Map, Measure, Manage) as a checklist. For each: who is affected, how bad it would be, and one specific mitigation. "Add monitoring" is too vague to count.

**Section 4 — Oversight and Gates**

* **Where a human approves.** List the actions your agent takes that are hard to undo. Which need sign-off, and which would you automate? For the gated ones, what does the reviewer need to see to approve responsibly?
* **How you'd build it.** Name the mechanism — LangGraph's `interrupt()`, CrewAI's `@human_feedback`, or a custom gate — and whether your framework makes this easy.
* **What gets tested automatically.** Which evaluation dimensions would you gate on before a change ships, and what result blocks a deploy? Note anything a test can't judge for you.

### Part B: Peer Response

Reply to at least one classmate's post with something they could use. Things worth thinking about as you read:

* **Their risk tier.** Would you have classified it the same way? If your deployment context differs from theirs, say how that changes your read.
* **Their oversight decisions.** Where they chose to automate or gate an action, does that match your instinct? If you'd draw the line elsewhere, explain what you'd be worried about.
* **Their gates and tests.** Do the tests they described connect to the risks they named? If a risk seems hard to test for, that's worth naming — you may not have a solution, and that's fine.
* **Their open questions.** If you know something about one of them, or have faced it yourself, share what you learned.

A useful reply gives them something specific to think about. "Great post, I agree" doesn't.

!!! info "What to submit"

    **Discussion Initial Post**: Addresses all four sections. No file attachment needed. See Canvas for where to post it and for its due date.

    **Peer Reply**: substantive engagement (≥100 words) with at least one classmate's system design, governance analysis, or oversight plan.

<p class="course-provenance" markdown>Migrated from the [course wiki](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-5:-Activities){target=_blank} (wiki page last changed 2026-08-19). Spotted a problem? [Edit this page](https://github.com/unm-cs/aiaa-s27/edit/main/docs/modules/module-5/activities.md){target=_blank}.</p>
