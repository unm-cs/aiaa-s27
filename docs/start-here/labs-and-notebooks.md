---
title: "Labs, notebooks, and API keys"
description: "How to run the four guided lab notebooks in MESA JupyterLab with your CyVerse account or in Jupyter on your own computer, how to keep API keys out of a notebook, which model providers each notebook can be set to, where model access is announced, and how to turn in a finished lab."
type: Guide
tags: [course, student-facing, labs, notebooks, jupyter, mesa, cyverse, langchain, langgraph, crewai, langsmith, ollama, api-keys, homework]
time_estimate: "15 minutes"
status: stable
stale_after: "2027-09-01T00:00:00Z"
generated:
  by: "claude/fable-5-2"
  at: "2026-12-13T00:00:00Z"
sources:
  - id: nb-module2
    resource: "https://github.com/unm-cs/aiaa-s27/blob/main/docs/materials/module2/Module-2-Guided-Lab-Notebook.ipynb"
    title: "Module 2 Guided Lab: Building a Multi-Tool ReAct Agent (notebook)"
    author: "UA-AI2S course team"
  - id: nb-module3
    resource: "https://github.com/unm-cs/aiaa-s27/blob/main/docs/materials/module3/Module-3-Lab.ipynb"
    title: "Module 3 Lab — Building a RAG Pipeline with LangChain + Chroma (notebook)"
    author: "UA-AI2S course team"
  - id: nb-module4
    resource: "https://github.com/unm-cs/aiaa-s27/blob/main/docs/materials/module4/Module4_Learner_Starter.ipynb"
    title: "Module 4 Lab (Learner Starter) — Three-Role Pipeline in LangGraph and CrewAI (notebook)"
    author: "UA-AI2S course team"
  - id: nb-module5
    resource: "https://github.com/unm-cs/aiaa-s27/blob/main/docs/materials/module5/Module5_Learner_Starter.ipynb"
    title: "Module 5 Lab (Learner Starter) — LangSmith Tracing and a Comparative Observability Study (notebook)"
    author: "UA-AI2S course team"
  - id: wiki-m2-activities
    resource: "https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-2:-Activities"
    title: "AI Automation and Agents v2 wiki: Module-2:-Activities (platform setup; the same boxes appear on the Module 3-5 activities pages)"
    author: "Carlos Lizárraga-Celaya; Michelle Yung"
  - id: idss-mesa
    resource: "https://idss-mesa.github.io/"
    title: "MESA: Multidisciplinary Environment for Scientific Advancement (trainings: launch MESA JupyterLab, upload a file, download a file, save your work, stop an app, keep tokens and passwords out of saved files; documentation: the MESA JupyterLab app)"
    author: "team:idss-mesa"
  - id: canvas-syllabus
    resource: "https://canvas.unm.edu/courses/78449"
    title: "CS 491 / CS 591 AI Automation and Agents, Spring 2027: the syllabus of record in UNM Canvas (not public; UNM sign-in required; the CS 591 course is canvas.unm.edu/courses/78448)"
    author: "Tyson Swetnam"
---

# Labs, notebooks, and API keys

Modules 2 to 5 each have one guided lab that you complete in a Jupyter
notebook. You run the notebook in **MESA JupyterLab**, in a web browser, with
the CyVerse account you create in week 1, so there is nothing to install.
Running it in Jupyter on your own computer is optional. This course does not
use Google Colab. For most labs you also need access to a language model.
This page says where the notebooks are, how to run one, how to handle API
keys safely, where model access is announced, and how to turn in a finished
lab.

!!! info "Model access is announced in Canvas"

    Model access and any paid tools for the labs are announced in Canvas.
    Wait for that announcement before you pay for a model provider or a
    tool.

Module 1's two labs are different: they are written for
[Ollama](https://ollama.com/){target=_blank} and
[Openwork](https://openworklabs.com/){target=_blank} and need no notebook.
You do them with your CyVerse account, through
[MESA](https://idss-mesa.github.io/){target=_blank}, the Multidisciplinary
Environment for Scientific Advancement. You are not required to install
Ollama or Openwork on your own computer. The steps for doing the Module 1
labs with your CyVerse account are given in class and posted in Canvas, and
[Course information and syllabus](syllabus.md#what-you-need) says how to
create the account. The labs are described on the
[Module 1 activities page](../modules/module-1/activities.md). Its install
steps are for students who choose to run the labs on their own computer.

## The four lab notebooks

Each lab has a page on this site with the notebook rendered as text and two
buttons: *Download the notebook (.ipynb)* and *View on GitHub*. Read the
module's activities page first; it holds the *Platform setup* box and the
lab instructions.

| Module | Lab page and notebook | What you build | Frameworks | Time |
| :-- | :-- | :-- | :-- | :-- |
| 2 | [Module 2 lab](../modules/module-2/lab-notebook.md) - [`Module-2-Guided-Lab-Notebook.ipynb`](../materials/module2/Module-2-Guided-Lab-Notebook.ipynb) | A LangChain agent that searches the web (DuckDuckGo) and runs Python, then hardened with error handling and prompt engineering; you keep an *Agent Instruction Log* alongside it | LangChain 1.4.0 (`create_agent`) | Lab ~2 hours, project ~2 hours |
| 3 | [Module 3 lab](../modules/module-3/lab-notebook.md) - [`Module-3-Lab.ipynb`](../materials/module3/Module-3-Lab.ipynb) | A retrieval-augmented generation pipeline: load a PDF corpus, chunk, embed and persist to Chroma, run a retrieval QA chain, add a second corpus and compare; then a four-run retrieval experiment and a RAGAS interpretation | LangChain 1.4.0 (pinned), Chroma, pypdf | Lab ~2 hours, project ~2 hours |
| 4 | [Module 4 lab](../modules/module-4/lab-notebook.md) - [`Module4_Learner_Starter.ipynb`](../materials/module4/Module4_Learner_Starter.ipynb) | The same Researcher -> Analyst -> Critic pipeline implemented twice, in LangGraph and in CrewAI, with structured logs and a framework comparison | LangGraph, CrewAI, LiteLLM | Lab ~2 hours, project ~2 hours |
| 5 | [Module 5 lab](../modules/module-5/lab-notebook.md) - [`Module5_Learner_Starter.ipynb`](../materials/module5/Module5_Learner_Starter.ipynb) | Lab A instruments a two-tool ReAct agent with LangSmith tracing and analyzes ten runs; Lab B runs the same agent under two or three configurations and recommends one from the trace data | LangChain 1.4.0, LangGraph 1.2.11, LangSmith 0.12.4, LiteLLM | Lab ~1 hour, project ~2 hours |

The times are the activities pages' estimates for the guided lab and for the
module's main homework, which the module pages call the *hands-on project*.
See Canvas for each assignment and its due date.

## Run a lab in MESA JupyterLab

MESA JupyterLab is one of the featured apps of the
[MESA Portal](https://mesa.cyverse.org){target=_blank}. Your CyVerse account
must already have access to interactive apps:
[What you need](syllabus.md#what-you-need) says how to send that one-time
request. Any step that is specific to this class is given in class and
posted in Canvas.

1. **Download the notebook** from its lab page with the *Download the
   notebook (.ipynb)* button.
2. **Put it in your Data Store.** In the portal's sidebar, click *Data
   Browser*, then *My Files*, then *Upload*. In the *Upload Files* window,
   click *Choose Files*, pick the notebook and click *Upload*. The
   [upload a file tutorial](https://idss-mesa.github.io/trainings/tutorials/upload-a-file/){target=_blank}
   shows each screen. Inside an app, the file is then under
   `~/data-store/home/<your CyVerse username>/`.
3. **Launch MESA JupyterLab.** In the sidebar, click *Applications*, then
   *Instant Launch* on the MESA JupyterLab card. Starting takes from half a
   minute to about five minutes. JupyterLab opens in a browser tab with a
   file browser and a Launcher. See the
   [launch JupyterLab tutorial](https://idss-mesa.github.io/trainings/tutorials/launch-jupyterlab/){target=_blank}.
4. **Open the notebook.** In the file browser, open `home`, then the folder
   named after your CyVerse username, and double-click the notebook. If
   JupyterLab asks you to select a kernel, choose *Python 3 (ipykernel)*:
   the box starts on another language.
5. **Read the top cells.** Each notebook explains its structure, its
   deliverables and the cells you are expected to edit (`# STUDENT EXTENSION
   POINT` or `TODO` markers). Do not change the scaffolding outside those
   zones.
6. **Run the install cell and wait.** The first code cell installs the
   packages the lab needs, which can take a few minutes. The Module 3
   install is the largest. On Linux, which includes MESA JupyterLab, it
   downloads PyTorch and its GPU libraries, about 3 GB, unless PyTorch is
   already installed, so allow more time for it. If an import fails
   afterwards, restart the kernel (*Kernel > Restart Kernel...*) and run
   again from the top.
7. **Work top to bottom.** Later cells depend on variables defined earlier.
   Once your `TODO` cells are complete, *Run > Run All Cells* re-executes
   the whole notebook, which is how it must look when you turn it in.
8. **Save, and keep outputs visible.** Save with *File > Save Notebook*.
   Several labs ask you to interpret the printed output, so turn in the
   notebook with its outputs.
9. **Stop the app when you finish.** If the lab is complete, first do steps
   1 to 3 of [Turning in a finished lab](#turning-in-a-finished-lab). Then
   stop the app, as the
   [stop an app tutorial](https://idss-mesa.github.io/trainings/tutorials/stop-app-find-results/){target=_blank}
   shows. Your notebook stays in *My Files*.

!!! warning "Your work is kept only under `~/data-store`"

    A MESA app runs in a temporary container. When the app ends, everything
    in it is deleted except what is under `~/data-store`, which is your
    CyVerse Data Store. Keep the notebook and every file a lab writes in
    your own folder, `~/data-store/home/<your CyVerse username>/`. See the
    [save your work tutorial](https://idss-mesa.github.io/trainings/tutorials/save-your-work/){target=_blank}.

## Run a lab in Jupyter on your own computer (optional)

This route is optional, and nothing graded requires it. You need Python 3.10
to 3.13. The Module 4 notebook installs CrewAI, which does not install on
Python 3.14 or newer. Check your version, create a virtual environment,
install JupyterLab in it and start it, all from the folder that holds the
notebook.

On macOS or Linux, in a terminal:

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
pip install jupyterlab
jupyter lab
```

On Windows, in Command Prompt:

```text
py --version
py -m venv .venv
.venv\Scripts\activate
pip install jupyterlab
jupyter lab
```

If the first command prints a version outside 3.10 to 3.13, install one that
is in that range, for example from
[python.org](https://www.python.org/downloads/){target=_blank}, before you
go on. If `py` is not found on Windows, use `python`. On Debian or Ubuntu,
install the `python3-venv` package first if the second command fails.

JupyterLab opens in your browser. Open the notebook you downloaded and
follow steps 5 to 8 above. The notebook's first code cell installs its own
packages into that environment. VS Code can also open `.ipynb` files.

## API keys: environment variables and `getpass`

!!! warning "Never paste a key into a notebook cell"

    A key typed into a code cell, or printed by one, is saved in the notebook
    file, and your notebook ends up in your **public** course repository.
    Anyone who finds it can use the key. If a key ever does leak, revoke it
    in the provider's dashboard and create a new one. Deleting the file is
    not enough, because the key stays in the repository's history.

You do not edit a cell to enter a key. Each notebook's setup cell uses the
key's environment variable (for example `OPENAI_API_KEY`, `HF_TOKEN`,
`GROQ_API_KEY`, `NVIDIA_API_KEY` or `LANGSMITH_API_KEY`) if it is already
set. Otherwise it asks for the key with a hidden prompt, so nothing is
written into the file:

```python
import os
from getpass import getpass

if not os.environ.get("OPENAI_API_KEY"):
    os.environ["OPENAI_API_KEY"] = getpass("Enter OPENAI_API_KEY (input is hidden): ")
```

- **A hidden prompt** works everywhere, and it is the method to use in MESA
  JupyterLab. You paste the key into the prompt each time you start the
  kernel. See the
  [keep tokens out of saved files tutorial](https://idss-mesa.github.io/trainings/tutorials/keep-secrets-out-of-files/){target=_blank}.
- **An environment variable** also works in Jupyter on your own computer, if
  you already know how to set one in your terminal before you run
  `jupyter lab`. The notebook reads it with `os.environ`. If you are not
  sure how, use the hidden prompt.

Never print a key, and before you commit a notebook, check its outputs. If
an output shows a key, clear that output (*Edit > Clear Cell Output*), save,
and replace the key with a new one at the provider. Do not put an API key
into an AI tool either, and keep keys out of every file you commit. The
[GitHub setup page](github-portfolio-setup.md) lists what never to commit.

## Model access and model providers

Which provider the class uses, and any paid tools the labs need, are
announced in Canvas. Each notebook has a configuration cell where the model
provider is chosen. The table lists what each notebook's code supports. It
is not a recommendation, and this site does not quote prices because they
change. You are not required to run a model on your own computer.

| Module | Hosted providers (each needs an API key) | Models that run on the same machine as the notebook |
| :-- | :-- | :-- |
| 2 | OpenAI (`gpt-4o-mini`), key `OPENAI_API_KEY` | Ollama (`llama3.1`, which supports tool calling) via `langchain-ollama` |
| 3 | OpenAI embeddings (`text-embedding-3-small`) and chat (`gpt-4o-mini`) | Local `sentence-transformers/all-MiniLM-L6-v2` embeddings (first run downloads about 90 MB) with a small local generator (`Qwen/Qwen2.5-0.5B-Instruct`) or Ollama (`llama3.1`); a `"none"` setting runs retrieval only |
| 4 | Hugging Face Inference Providers (default; token `HF_TOKEN`), Groq (`GROQ_API_KEY`), OpenAI (`gpt-4.1-mini`, `OPENAI_API_KEY`) | Ollama (`qwen3:8b`), no key |
| 5 | NVIDIA API (default; `NVIDIA_API_KEY`), Hugging Face (`HF_TOKEN`), Groq, OpenAI - plus a **LangSmith API key** (account at [smith.langchain.com](https://smith.langchain.com){target=_blank}) for tracing | Ollama (`qwen3:8b`) for the model; tracing still needs the LangSmith key |

!!! note "Module 3 needs two PDF corpora"

    The Module 3 notebook works from two NIST publications, AI 100-1 and AI
    600-1 (`CORPUS_1` and `CORPUS_2` in the configuration cell). Its
    configuration step downloads them, from this site first and from NIST if
    that fails, and checks each against the lab's reference copy. If the
    notebook cannot reach either source, download the two PDFs yourself and
    put them in the same folder as the notebook. JupyterLab's file browser
    has an upload button.

Limits worth knowing:

- **MESA JupyterLab**: what is deleted when the app ends includes the
  packages a notebook installed, so run the install cell again in a new
  session.
- **OpenAI, Groq, NVIDIA**: usage is billed or metered to the account that
  owns the key.
- **Hugging Face Inference Providers**: the default in Module 4 and an option
  in Module 5, whose default is the NVIDIA API. The notebooks note that a
  token's credits and quotas can change.
- **Ollama**: the notebooks' Ollama option expects an Ollama server on the
  machine where the notebook runs. Installing Ollama on your own computer is
  optional. Models are 2-5 GB downloads, and small models are slower and
  less capable than hosted ones.
- **LangSmith**: the Module 5 traces need a LangSmith account and its API
  key.

## Turning in a finished lab

Every homework is turned in in two places: you commit it to your course
GitHub repository, and you turn it in through its Canvas assignment. The
Canvas copy is the graded one. See
[How this course works](how-this-course-works.md) for the rule.

1. Confirm every cell has run and its output is visible (*Run > Run All
   Cells*), then save (*File > Save Notebook*).
2. Rename the notebook (*File > Rename Notebook...*) the way its own
   submission checklist asks:
   `Module2_Lab_[YourName].ipynb`, `Module3_Lab_[YourName].ipynb`,
   `Module4_Lab_[YourName].ipynb` or `Module5_Lab_[YourName].ipynb`. If the
   Canvas assignment asks for a different name or form, follow Canvas. The
   copy you commit is public, so in its file name `[YourName]` can be your
   GitHub username. If the app is already stopped, rename the file on your
   computer after you download it.
3. If you worked in MESA JupyterLab, copy the file to your computer with
   *File > Download*, or from the portal as the
   [download a file tutorial](https://idss-mesa.github.io/trainings/tutorials/download-a-file/){target=_blank}
   shows.
4. Check the file before you commit it: no API keys, and no personal data in
   the outputs.
5. Commit the file to that module's work folder in your course repository,
   together with any companion document the lab asks for (the Module 2
   *Agent Instruction Log*, the Module 5 *Observability Report*). You can do
   this in GitHub's web interface with no software: open the folder, choose
   *Add file > Upload files*, and commit. The README of your course
   repository says where each module's files go.
6. Turn it in through the Canvas assignment: upload the work in the form the
   assignment asks for, and include the link to the commit or folder in your
   repository. Add your AI-use note, and credit any classmate whose homework
   you referred to.

There are no solution notebooks for the labs, on this site or in its
repository. If you are stuck, ask in class, or see Canvas for how to reach
the instructor.
