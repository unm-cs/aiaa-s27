---
title: "Labs, notebooks, and API keys"
description: "How to run the four guided lab notebooks in the GPU build of MESA JupyterLab or in Jupyter on your own computer, how they reach the course model (qwen3.5:9b on Ollama, with no API key for the model), how to keep API keys out of a notebook, the hosted alternatives, and how to turn in a finished lab."
type: Guide
tags: [course, student-facing, labs, notebooks, jupyter, mesa, cyverse, langchain, langgraph, crewai, langsmith, ollama, api-keys, homework]
time_estimate: "15 minutes"
status: stable
stale_after: "2027-09-01T00:00:00Z"
generated:
  by: "claude/fable-5-2"
  at: "2026-12-16T00:00:00Z"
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
    title: "MESA: Multidisciplinary Environment for Scientific Advancement (trainings: launch MESA JupyterLab, upload a file, download a file, save your work, stop an app, keep tokens and passwords out of saved files; documentation: the MESA JupyterLab app, CPU and GPU builds of an app, local models on a GPU)"
    author: "team:idss-mesa"
  - id: ollama-qwen35
    resource: "https://ollama.com/library/qwen3.5"
    title: "Ollama library: qwen3.5 (tags, download sizes, capabilities)"
    author: "Ollama"
  - id: ollama-docs
    resource: "https://docs.ollama.com/context-length"
    title: "Ollama documentation: context length (default sizes, OLLAMA_CONTEXT_LENGTH, ollama ps)"
    author: "Ollama"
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
use Google Colab. Every lab also needs a language model. By default each
notebook uses `qwen3.5:9b`, an open model that
[Ollama](https://ollama.com/){target=_blank} runs inside the GPU build of
MESA JupyterLab, so you need no API key for the model. This page says where
the notebooks are, how to run one, how the notebooks reach a model, how to
handle API keys safely, and how to turn in a finished lab.

The app the class works in for everything else is MESA Paseo (see
[Work in MESA Paseo](mesa-paseo.md)). Paseo opens a notebook file as plain
text, not as cells that you run one at a time, so you open the lab notebooks
in MESA JupyterLab. Both apps are in the MESA Portal, and you launch them
the same way with the same account.

!!! info "The course model is `qwen3.5:9b`, run by Ollama in MESA"

    All four lab notebooks use the same model by default: Qwen3.5 with 9
    billion parameters, which Ollama names `qwen3.5:9b`. An Ollama server is
    part of the GPU build of every MESA app, and the notebooks talk to that
    server. You need no API key for the model. The hosted providers listed
    under
    [Model access and model providers](#model-access-and-model-providers) are
    optional alternatives. Module 5 still needs a LangSmith API key, for
    tracing.

    Launching a GPU build needs GPU access on your CyVerse account. You get
    it by enrolling in the course's
    [CyVerse workshop](https://user.cyverse.org/workshops/221){target=_blank}.
    Any paid tools for the labs are announced in Canvas.

!!! warning "Not yet run with this model"

    The course model was chosen on December 14, 2026. The four notebooks
    have not yet been run with `qwen3.5:9b`, and they have not yet been run
    in MESA. If a step on this page does not match what you see, ask in
    class.

Module 1's two labs are different: they are written for Ollama and
[Openwork](https://openworklabs.com/){target=_blank} and need no notebook.
Lab A runs the same model, `qwen3.5:9b`, from a terminal.
You do them with your CyVerse account, through
[MESA](https://idss-mesa.github.io/){target=_blank}, the Multidisciplinary
Environment for Scientific Advancement. You are not required to install
Ollama or Openwork on your own computer. The steps for doing the Module 1
labs with your CyVerse account are given in class and posted in Canvas, and
[Course information and syllabus](syllabus.md#what-you-need) says how to
create the account and enroll in the course's CyVerse workshop. Each lab has
its own page:
[Lab A: Run a language model with Ollama](../modules/module-1/labs/lab-a-run-a-language-model.md)
and
[Lab B: Hand a task to an agent with Openwork](../modules/module-1/labs/lab-b-hand-a-task-to-an-agent.md).
The install steps on those pages are for students who choose to run the labs
on their own computer.

## The four lab notebooks

Each lab has a page on this site with the notebook rendered as text and two
buttons: *Download the notebook (.ipynb)* and *View on GitHub*. Read the
module's activities page first; it holds the *Platform setup* box and the
lab instructions.

| Module | Lab page and notebook | What you build | Frameworks |
| :-- | :-- | :-- | :-- |
| 2 | [Module 2 lab](../modules/module-2/lab-notebook.md) - [`Module-2-Guided-Lab-Notebook.ipynb`](../materials/module2/Module-2-Guided-Lab-Notebook.ipynb) | A LangChain agent that searches the web (DuckDuckGo) and runs Python, then hardened with error handling and prompt engineering; you keep an *Agent Instruction Log* alongside it | LangChain 1.4.0 (`create_agent`) |
| 3 | [Module 3 lab](../modules/module-3/lab-notebook.md) - [`Module-3-Lab.ipynb`](../materials/module3/Module-3-Lab.ipynb) | A retrieval-augmented generation pipeline: load a PDF corpus, chunk, embed and persist to Chroma, run a retrieval QA chain, add a second corpus and compare; then a four-run retrieval experiment and a RAGAS interpretation | LangChain 1.4.0 (pinned), Chroma, pypdf |
| 4 | [Module 4 lab](../modules/module-4/lab-notebook.md) - [`Module4_Learner_Starter.ipynb`](../materials/module4/Module4_Learner_Starter.ipynb) | The same Researcher -> Analyst -> Critic pipeline implemented twice, in LangGraph and in CrewAI, with structured logs and a framework comparison | LangGraph, CrewAI, LiteLLM |
| 5 | [Module 5 lab](../modules/module-5/lab-notebook.md) - [`Module5_Learner_Starter.ipynb`](../materials/module5/Module5_Learner_Starter.ipynb) - optional replay [`evidence-check.mjs`](../materials/module5/evidence-check.mjs) | Lab A instruments a two-tool ReAct agent with LangSmith tracing and analyzes ten runs; Lab B runs the same agent under two or three configurations and recommends one from the trace data | LangChain 1.4.0, LangGraph 1.2.11, LangSmith 0.12.4, LiteLLM |

See Canvas for each assignment and its due date.

## Run a lab in MESA JupyterLab

MESA JupyterLab is one of the featured apps of the
[MESA Portal](https://mesa.cyverse.org){target=_blank}. It comes in two
builds, a standard (CPU) build and a GPU build. The labs use the **GPU
build**, because only the GPU build runs the Ollama server that the
notebooks use by default. Launching a GPU build needs GPU access on your
CyVerse account. You get it by enrolling in the course's
[CyVerse workshop](https://user.cyverse.org/workshops/221){target=_blank}.
You do not send a separate access request.
[What you need](syllabus.md#what-you-need) has the steps for creating the
account and enrolling. Any step that is specific to this class is given in
class and posted in Canvas.

1. **Download the notebook** from its lab page with the *Download the
   notebook (.ipynb)* button.
2. **Put it in your Data Store.** In the portal's sidebar, click *Data
   Browser*, then *My Files*, then *Upload*. In the *Upload Files* window,
   click *Choose Files*, pick the notebook and click *Upload*. The
   [upload a file tutorial](https://idss-mesa.github.io/trainings/tutorials/upload-a-file/){target=_blank}
   shows each screen. Inside an app, the file is then under
   `~/data-store/home/<your CyVerse username>/`.
3. **Launch the GPU build of MESA JupyterLab.** In the sidebar, click
   *Applications* and find the MESA JupyterLab card. The card has a
   *CPU | GPU* switch above its launch buttons. Pick **GPU**, then click
   *Instant Launch*. MESA's tutorial gives half a minute to about five
   minutes for the standard build to start. The GPU build has not been
   timed. JupyterLab opens in a browser tab with a file browser and a
   Launcher. See the
   [launch JupyterLab tutorial](https://idss-mesa.github.io/trainings/tutorials/launch-jupyterlab/){target=_blank}
   and the MESA page on
   [CPU and GPU builds](https://idss-mesa.github.io/docs/portal/applications/){target=_blank}.
   The tutorial shows the standard build and does not mention the switch,
   so pick **GPU** on the card before you click *Instant Launch*. To check
   which build is running, click *Analyses* in the sidebar: MESA's page
   says the analysis is named after the build, for example *MESA JupyterLab
   (GPU)*. If the launch fails, do not send the access request that the
   launch tutorial describes. Check that you have enrolled in the course's
   CyVerse workshop, and tell the instructor.
4. **Pull the course model.** Open a terminal with *File > New > Terminal*
   and run `ollama-setup`. It downloads `qwen3.5:9b`, which is 6.6 GB. Wait
   for it to finish. Do this once in every session: a pulled model is kept
   on the app's own disk, so it is deleted when the app ends.
5. **Open the notebook.** In the file browser, open `home`, then the folder
   named after your CyVerse username, and double-click the notebook. If
   JupyterLab asks you to select a kernel, choose *Python 3 (ipykernel)*:
   the box starts on another language.
6. **Read the top cells.** Each notebook explains its structure, its
   deliverables and the cells you are expected to edit (`# STUDENT EXTENSION
   POINT` or `TODO` markers). Do not change the scaffolding outside those
   zones.
7. **Run the install cell and wait.** The first code cell installs the
   packages the lab needs, which can take a few minutes. The Module 3
   install is the largest, because its embeddings need PyTorch. The GPU
   build of MESA JupyterLab already has PyTorch. On a Linux machine that
   does not have it, the install downloads PyTorch and its GPU libraries,
   about 3 GB, so allow more time there. If an import fails afterwards,
   restart the kernel (*Kernel > Restart Kernel...*) and run again from the
   top.
8. **Work top to bottom.** Later cells depend on variables defined earlier.
   Before its first model call, each notebook checks that the Ollama server
   answers and that the model is pulled, and it stops with a short message
   if not. The first reply after the model loads is slower than later ones.
   Once your `TODO` cells are complete, *Run > Run All Cells* re-executes
   the whole notebook, which is how it must look when you turn it in.
9. **Save, and keep outputs visible.** Save with *File > Save Notebook*.
   Several labs ask you to interpret the printed output, so turn in the
   notebook with its outputs.
10. **Stop the app when you finish.** If the lab is complete, first do steps
    1 to 3 of [Turning in a finished lab](#turning-in-a-finished-lab). Then
    stop the app, as the
    [stop an app tutorial](https://idss-mesa.github.io/trainings/tutorials/stop-app-find-results/){target=_blank}
    shows. Your notebook stays in *My Files*.

!!! tip "Check that the model runs on the GPU"

    After a notebook's first model call, go back to the terminal and run
    `ollama ps`. It lists the model that is loaded. The `PROCESSOR` column
    should read `100% GPU`. The server unloads a model five minutes after
    its last use, so run the command soon after a model call. If the column
    reads anything else, ask in class.

    If a notebook stops and says that no Ollama server answered, the app is
    most likely the CPU build, which has no Ollama server: stop it and launch
    the GPU build. If it says the model is not on the server yet, run
    `ollama-setup` in a terminal and then run the cell again.

!!! warning "Your work is kept only under `~/data-store`"

    A MESA app runs in a temporary container. When the app ends, everything
    in it is deleted except what is under `~/data-store`, which is your
    CyVerse Data Store. Keep the notebook and every file a lab writes in
    your own folder, `~/data-store/home/<your CyVerse username>/`. See the
    [save your work tutorial](https://idss-mesa.github.io/trainings/tutorials/save-your-work/){target=_blank}.
    The model you pulled and the packages a notebook installed are deleted
    too. In a new session, run `ollama-setup` and the notebook's install
    cell again.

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

JupyterLab opens in your browser. Before you run the notebook, set up the
model: [The model on your own computer](#the-model-on-your-own-computer),
below, has the steps. Then open the notebook you downloaded and follow
steps 6 to 9 above. The notebook's first code cell installs its own
packages into that environment. VS Code can also open `.ipynb` files.

### The model on your own computer

On your own computer the notebooks look for an Ollama server at
`http://localhost:11434`, the same address as in MESA. Installing Ollama is
optional too. If you do not install it, choose a hosted provider in the
notebook's configuration cell (see
[Model access and model providers](#model-access-and-model-providers)), or
run the lab in MESA.

1. **Install Ollama** from [ollama.com](https://ollama.com/){target=_blank}.
   This model needs Ollama 0.30.0 or later.
2. **Pull the model.** In a terminal, run `ollama pull qwen3.5:9b`. The
   download is about 6.6 to 7.6 GB, depending on the computer. A smaller
   choice is `qwen3.5:4b`, about 3.3 to 4.0 GB: run
   `ollama pull qwen3.5:4b`, then change the model name in the notebook's
   configuration cell from `qwen3.5:9b` to `qwen3.5:4b`. In Module 2 that
   is the line `OLLAMA_MODEL`, and in Module 3 it is `OLLAMA_CHAT_MODEL`.
   In Modules 4 and 5 the name is written twice in the `"ollama"` entry of
   `MODEL_CONFIGS`, on the `"model"` line and on the `"display_model"`
   line: change both, and keep the `ollama_chat/` prefix on the `"model"`
   line.
3. **Give the server a 32,768-token context window.** On a computer
   whose GPU has less than 24 GB of memory, Ollama's default context window
   is about 4,000 tokens. That is too small for an agent, which sends the
   whole conversation and every tool result back to the model on each step.
   The setting is the environment variable `OLLAMA_CONTEXT_LENGTH`. How you
   set it depends on the operating system.

    **macOS.** Quit Ollama if it is running: click the Ollama icon in the
    menu bar, then *Quit Ollama*. Then start the server from a terminal:

    ```bash
    OLLAMA_CONTEXT_LENGTH=32768 ollama serve
    ```

    Leave that terminal open while you work.

    **Linux.** Do not run `ollama serve` here. The Ollama installer sets
    Ollama up as a service that is already running, and the model you
    pulled in step 2 is kept by that service. A second server that you
    start by hand cannot use the same port and does not have the model.
    Give the setting to the service, as
    [Ollama's FAQ](https://docs.ollama.com/faq){target=_blank} describes.
    Run `sudo systemctl edit ollama.service`. In the editor that opens, add
    these two lines, then save and exit:

    ```ini
    [Service]
    Environment="OLLAMA_CONTEXT_LENGTH=32768"
    ```

    Then restart the service:

    ```bash
    sudo systemctl daemon-reload
    sudo systemctl restart ollama
    ```

    If the first command says there is no `ollama.service`, your computer
    does not run Ollama as a service. In that case stop the Ollama server
    you started, and start it again with the macOS command.

    **Windows.** Quit Ollama, add a user environment variable named
    `OLLAMA_CONTEXT_LENGTH` with the value `32768` (search the Settings app
    for *environment variables*), and start Ollama again.

    The Ollama app also has a context length slider in its settings. MESA
    sets this value for you. The Module 2 and Module 3 notebooks also ask
    for this size themselves on every model call. The Module 4 and Module 5
    notebooks do not, so they depend on this setting.

After a model call, `ollama ps` shows the loaded model. Its `CONTEXT` column
should read `32768`.

## API keys: environment variables and `getpass`

!!! warning "Never paste a key into a notebook cell"

    A key typed into a code cell, or printed by one, is saved in the notebook
    file, and your notebook ends up in your **public** course repository.
    Anyone who finds it can use the key. If a key ever does leak, revoke it
    in the provider's dashboard and create a new one. Deleting the file is
    not enough, because the key stays in the repository's history.

On the default path, no notebook asks for a key for the model. You meet a
key in two cases:

- **Module 5** traces its agent in LangSmith, which needs a LangSmith API
  key (`LANGSMITH_API_KEY`) whichever model you use.
- **A hosted provider**, if you choose one in a notebook's configuration
  cell in place of Ollama, needs that provider's key (`OPENAI_API_KEY`,
  `HF_TOKEN`, `GROQ_API_KEY` or `NVIDIA_API_KEY`).

You do not edit a cell to enter a key. The notebook uses the key's
environment variable if it is already set. Otherwise it asks for the key
with a hidden prompt, so nothing is written into the file:

```python
import os
from getpass import getpass

if not os.environ.get("LANGSMITH_API_KEY"):
    os.environ["LANGSMITH_API_KEY"] = getpass("Enter LANGSMITH_API_KEY (input is hidden): ")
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

Each notebook has a configuration cell where the model provider is chosen.
The default in all four is Ollama with `qwen3.5:9b`, which needs no API key
for the model. The hosted providers are alternatives: you select one by
changing one variable in the configuration cell, and each needs its own API
key. You are not required to use one, and you are not required to run a
model on your own computer. This site does not quote prices because they
change.

| Module | Default: Ollama, no API key for the model | Hosted alternatives (each needs an API key) |
| :-- | :-- | :-- |
| 2 | Ollama (`qwen3.5:9b`) through `langchain-ollama`; `PROVIDER = "ollama"` | OpenAI (`gpt-6-luna`), key `OPENAI_API_KEY` |
| 3 | Local `sentence-transformers/all-MiniLM-L6-v2` embeddings (first run downloads about 90 MB) and Ollama (`qwen3.5:9b`) for the chat model; `EMBEDDING_PATH = "local"`, `LLM_PROVIDER = "ollama"` | OpenAI embeddings (`text-embedding-3-small`) and chat (`gpt-6-luna`), key `OPENAI_API_KEY` |
| 4 | Ollama (`qwen3.5:9b`): the LangGraph half calls it through LiteLLM, and the CrewAI half uses the same settings; `PROVIDER = "ollama"` | Hugging Face Inference Providers (`openai/gpt-oss-120b`, token `HF_TOKEN`), Groq (`openai/gpt-oss-120b`, `GROQ_API_KEY`), OpenAI (`gpt-6-luna`, `OPENAI_API_KEY`) |
| 5 | Ollama (`qwen3.5:9b`) for the model, through the server's OpenAI-compatible address with `langchain-openai`; `PROVIDER = "ollama"`. Tracing still needs a **LangSmith API key** (account at [smith.langchain.com](https://smith.langchain.com){target=_blank}) | NVIDIA API (`qwen/qwen4-35b-a3b`, `NVIDIA_API_KEY`), Hugging Face Inference Providers (`openai/gpt-oss-120b`, `HF_TOKEN`), Groq (`openai/gpt-oss-120b`, `GROQ_API_KEY`), OpenAI (`gpt-6-luna`, `OPENAI_API_KEY`); the LangSmith key is needed here too |

The Module 3 notebook has two more settings for a session with no GPU:
`LLM_PROVIDER = "local"` runs a very small generator
(`Qwen/Qwen2.5-0.5B-Instruct`) on the CPU, and `LLM_PROVIDER = "none"` runs
retrieval only. They are fallbacks, and the lab is written for the default.

None of the hosted alternatives has been run with a real key for this
course. Two of the model names are new on December 14, 2026, because the
providers retired or are retiring the models the notebooks named before.
OpenAI shuts down `gpt-4o-mini` and `gpt-4.1-mini` on January 14, 2027 and
recommends `gpt-6-luna`, which the notebooks now name. NVIDIA ended
`meta/llama-3.1-70b-instruct` on August 26, 2026, and the Module 5 notebook
now names `qwen/qwen4-35b-a3b` there.

!!! note "Module 3 needs two PDF corpora"

    The Module 3 notebook works from two NIST publications, AI 100-1 and AI
    600-1 (`CORPUS_1` and `CORPUS_2` in the configuration cell). Its
    configuration step downloads them, from this site first and from NIST if
    that fails, and checks each against the lab's reference copy. If the
    notebook cannot reach either source, download the two PDFs yourself and
    put them in the same folder as the notebook. JupyterLab's file browser
    has an upload button.

Limits worth knowing:

- **MESA JupyterLab**: what is deleted when the app ends includes the model
  you pulled and the packages a notebook installed, so run `ollama-setup`
  and the install cell again in a new session. The CPU build has no Ollama
  server.
- **Ollama in MESA**: the server keeps one model loaded at a time, with a
  context window of 32,768 tokens. A GPU session gets at most one GPU with
  16 GB of memory. MESA's documentation says that `qwen3.5:9b` fits on it
  and that a larger model spills onto the CPU. Because only one model is
  loaded at a time, the Module 3 notebook makes its embeddings with
  `sentence-transformers` and not with a second Ollama model: the server
  would swap the two models on every question.
- **Ollama on your own computer**: the default path expects an Ollama server
  on the machine where the notebook runs. Installing Ollama is optional.
  The model is a download of about 6.6 to 7.6 GB (`qwen3.5:9b`) or about 3.3
  to 4.0 GB (`qwen3.5:4b`).
- **A thinking model**: Qwen3.5 reasons before it answers unless it is told
  not to. The notebooks switch that off, because it makes every step slower
  and the labs read the reply text.
- **Tool calling**: an agent depends on the model asking for tools in the
  right form. How reliably `qwen3.5:9b` does that in these labs has not been
  tested. If an agent answers without using its tools, ask in class.
- **OpenAI, Groq, NVIDIA**: usage is billed or metered to the account that
  owns the key.
- **Hugging Face Inference Providers**: an option in Modules 4 and 5. The
  Module 4 notebook notes that credits and quotas can change.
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
