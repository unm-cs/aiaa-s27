---
title: Module 2 Activities
description: 'Module 2 activity guide: self-check prompts on reasoning paradigms, a guided Jupyter notebook lab building a multi-tool LangChain ReAct agent, a hands-on project adding a custom tool, and a project-proposal discussion with peer review.'
type: Activity
tags:
- module-2
- student-facing
- activities
- reasoning-paradigms
- react
- langchain
- tool-use
- prompt-engineering
- jupyter
module: 2
status: draft
stale_after: '2027-09-01T00:00:00Z'
generated:
  by: process:scripts/migrate_wiki.py
  at: '2026-09-08T00:00:00Z'
sources:
- id: wiki-v2
  resource: https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-2:-Activities
  title: 'AI Automation and Agents v2 wiki: Module-2:-Activities'
  author: Michele Cosi; Carlos Lizárraga-Celaya; Michelle Yung
  last_modified: '2026-08-03T12:32:51-07:00'
authorship:
  created: '2026-05-13'
  updated: '2026-08-03'
  contributors:
  - C. Lizárraga
  - M. Yung
wiki_page: Module-2:-Activities
---
# Module 2 Activities

!!! note "Draft"

    This page is still being written; content may change.

!!! info "In CS 491 and CS 591"

    The guided lab and the hands-on project (Add your own tool) on this page are homework, and the hands-on project is the main homework of Module 2. Commit each one to your course GitHub repository and turn it in through its Canvas assignment. The Canvas copy is the graded one. The self-check prompts are practice unless Canvas has an assignment for them. For every assignment and its due date, including the discussion post and peer reply, see Canvas. The project proposal on this page is this module's discussion post, which you write on your own. It is not the group midterm project or the group final project.

## Self-Check Prompts

Before moving on, answer the three prompts in a notes document or on a piece of paper. These won't be submitted or graded, they're meant to help you recall what you've  learned. If you're unsure how to answer, revisit the relevant reading before continuing.

1. In your own words, explain the key structural difference between Chain-of-Thought and ReAct. What specific capability does ReAct add, and what is the computational cost of that addition?
2. Sketch a diagram showing the information flow through a tool-calling agent during a single reasoning episode. Your diagram must include: (a) the LLM backbone, (b) the tool registry, (c) the action executor, (d) the memory module, and (e) the direction and content of information passing between each pair of components.
3. Identify two concrete task characteristics that would cause you to select Tree of Thoughts over ReAct. Explain your reasoning.

## Lab Exercise

!!! warning "Platform setup — read before starting"

    The lab is a Jupyter notebook. You run it in the GPU build of MESA JupyterLab, in a web browser, with your CyVerse account, so there is nothing to install. Running it in Jupyter on your own computer is optional. [Labs, notebooks, and API keys](../../start-here/labs-and-notebooks.md) has the steps. The notebook needs a language model. By default it uses the course model, `qwen3.5:9b`, through the Ollama server in the GPU build of MESA JupyterLab, so you need no API key for the model. Before you start, open a terminal in the app and run `ollama-setup`. Do this once per session: it downloads the model, which is deleted when the app ends. Launching a GPU build needs GPU access on your CyVerse account. You get it by enrolling in the course's [CyVerse workshop](https://user.cyverse.org/workshops/221){target=_blank}. The notebook can also be set to OpenAI, which needs an OpenAI API key. That is optional. Any paid tools for the labs are announced in Canvas.

In this lab, you will build a working multi-tool
LangChain ReAct agent from the provided skeleton code.

Do not modify the pre-written code outside
the designated extension zones: the scaffolding is designed to isolate the learning objective of
each step, and modifying it will obscure which design decision produced which behavioral
outcome.

**Open the lab notebook:** [Module-2-Guided-Lab-Notebook.ipynb](lab-notebook.md)

### Notebook Flow Summary

The notebook walks you through a complete ReAct agent build sequence in four phases:

1. Environment setup and first run of a baseline single-tool agent.
2. Multi-tool extension by adding a Python REPL and testing tool selection behavior.
3. Error-handling implementation to improve failure recovery and robustness.
4. Prompt engineering refinements using system instructions and few-shot demonstrations.

All detailed instructions, checks, and logging prompts are embedded directly in the notebook.

!!! info "What to submit"

    **GitHub and Canvas**: This is homework, so it goes in two places. Commit the notebook to your course GitHub repository, and turn it in through its Canvas assignment. The Canvas copy is the graded one. See Canvas for the assignment and its due date. Submit the `.ipynb` file with your completed extension code (all four steps). All cells must be executed with output visible — do not submit a notebook with empty output cells. Filename: `Module2_Lab_[YourName].ipynb`.

## Hands-on Project: Add Your Own Tool

In this final lab extension, you will add a tool of your own choosing to the agent and test how it changes behavior. Choose a tool that could realistically support your own domain or workflow. A strong example is a document retrieval tool that searches a folder of PDFs, policy files, or contract documents. Other possibilities include a spreadsheet reader, calendar tool, or simple database lookup tool.

### What to do

1. Define a new tool with a clear purpose, input format, output format, and one failure condition.
2. Add a short tool description that helps the agent decide when to use it.
3. Connect the tool to the agent and run three prompts:
    - one where the tool should be used
    - one where it should not be used
    - one where the agent must choose between the new tool and an existing tool
4. Compare the agent's behavior before and after adding the tool, and note which description wording made the tool selection more reliable.

This project is designed to help you transfer the lab from the sample workflow to a more realistic use case in your own area of study or work.

!!! info "What to submit"

    **GitHub and Canvas**: This is homework, so it goes in two places. Commit the notebook to your course GitHub repository, and turn it in through its Canvas assignment. The Canvas copy is the graded one. See Canvas for the assignment and its due date. Submit the lab notebook with your new tool added: its definition and description, the three test prompts run with output visible, and your before-and-after comparison. The project has its own section at the end of the lab notebook, so the filename is the same: `Module2_Lab_[YourName].ipynb`.

## Project proposal and peer review

### Part 1: Discussion Post with Project Proposal

Your discussion post will be a Project Proposal Outline for your capstone project.  It should contain the following sections.

**Section 1 — Target Domain Agent Application**

* State the specific application (not just the domain). Not: 'a legal assistant'. Yes: 'an
agent that reviews employment contracts for non-compete clause enforceability under
California law'.

* Identify the intended user and use context: who will interact with this agent, in what
professional setting, and with what prior AI literacy level?

**Section 2 — Reasoning Architecture Selection with Preliminary Justification**

* Specify one of the four Module 2 paradigms (CoT, ReAct, ToT, LATS). Do not say 'I
haven't decided' — commit to a choice with a preliminary justification, even if you
expect to revise it after peer feedback.

* Provide a two-sentence justification that references at least one assigned reading.
Example: 'I selected ReAct because the task requires retrieval of real-time contract
precedents from legal databases, which requires tool invocation at each reasoning
step. As Yao et al. (2022) show, an agent that acts can retrieve facts the model does not hold, and its answers are more grounded in what it retrieved than chain-of-thought answers are...'

!!! note "What the ReAct paper reports"

    Cite the paper for what acting adds, not for a claim that ReAct beats Chain-of-Thought. In its Table 1 (PaLM-540B), ReAct scored higher than CoT on FEVER (60.9 against 56.3 accuracy) and slightly lower on HotpotQA (27.4 against 29.4 exact match). The best result on each benchmark came from combining ReAct with self-consistent CoT (35.1 on HotpotQA, 64.6 on FEVER). What the paper does show for ReAct is fewer hallucinated facts: in the correct HotpotQA answers the authors inspected, 6% of ReAct's rested on a hallucinated fact or reasoning step, against 14% of CoT's.

**Section 3 — Proposed Tool Set**

* List at minimum two tools with one-sentence descriptions each. Include: the tool name,
what external system it connects to, and the type of input it accepts.

* Identify one tool whose description you anticipate needing to iterate on — based on
your Task 1 experience — and explain why.

**Section 4 — Primary Architectural Trade-Off**

* Identify the single most significant trade-off you are accepting with your design choices.
A trade-off involves two competing properties — not just a limitation. Example: 'By
selecting ReAct over ToT, I prioritize lower token cost and faster inference time,
accepting a lower ceiling on reasoning depth for multi-hypothesis tasks. This is
appropriate given the intended deployment in a high-volume commercial context where
inference cost is a primary constraint.'

!!! tip "Hint"

    The most common Task 3 error is describing what the agent will do rather than why the architecture is appropriate for it. 'The agent will retrieve legal documents and analyze them for compliance issues' describes a capability. 'ReAct is more appropriate than CoT for this agent because compliance analysis requires iterative retrieval — each retrieved document may reveal a new clause requiring a subsequent targeted search — which CoT cannot support because it has no mechanism for tool invocation' describes an architectural justification. The rubric rewards the latter.

### Part 2: Give feedback to two classmates on their proposal

!!! warning "Under construction"

    Guidance on giving thoughtful feedback to two peers on their proposals is still being written.

!!! info "What to submit"

    **Discussion Initial Post**: 150–200 words. See Canvas for where to post it and for its due date.

    **Two Peer Replies**: each ≥100 words, substantive engagement as specified above. See Canvas for the due date.

<p class="course-provenance" markdown>Migrated from the [course wiki](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-2:-Activities){target=_blank} (wiki page last changed 2026-08-03). Spotted a problem? [Edit this page](https://github.com/unm-cs/aiaa-s27/edit/main/docs/modules/module-2/activities.md){target=_blank}.</p>
