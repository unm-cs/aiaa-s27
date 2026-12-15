---
title: Module 3 Activities
description: 'Step-by-step activity guide for Module 3: self-check prompts, the guided LangChain RAG lab in a Jupyter notebook, a chunking and retrieval optimization project, and a domain-focused peer discussion.'
type: Activity
tags:
- module-3
- student-facing
- activities
- memory
- rag
- langchain
- chroma
- ragas
- jupyter
module: 3
status: stable
stale_after: '2027-09-01T00:00:00Z'
generated:
  by: process:scripts/migrate_wiki.py
  at: '2026-09-08T00:00:00Z'
sources:
- id: wiki-v2
  resource: https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-3:-Activities
  title: 'AI Automation and Agents v2 wiki: Module-3:-Activities'
  author: Michele Cosi; Michelle Yung; Carlos Lizárraga-Celaya
  last_modified: '2026-08-11T06:27:25-07:00'
authorship:
  created: '2026-05-14'
  updated: '2026-08-10'
  contributors:
  - C. Lizárraga
  - M. Yung
wiki_page: Module-3:-Activities
---
# Module 3 Activities

The four activities run in sequence — self-check prompts (~30 min), the guided RAG lab (~2 hrs), the four-run chunking experiment (~2 hrs), and the peer discussion (~60 min) — with the lab and experiment sharing one notebook and the experiment's results feeding the discussion post.

```mermaid
flowchart TD
  A["Self-check prompts"] --> B["Guided RAG lab"]
  B -- same notebook --> C["Four-run chunking experiment"]
  C -- cite a run result --> D["Discussion post"]
  D --> E["Peer reply"]
  C -- completed notebook --> F["GitHub and Canvas"]
  D --> G["Canvas discussion"]
  E --> G
```

!!! info "In CS 491 and CS 591"

    The guided lab and the hands-on project (the retrieval optimization experiment) on this page are homework, and the hands-on project is the main homework of Module 3. Commit each one to your course GitHub repository and turn it in through its Canvas assignment. The Canvas copy is the graded one. The self-check prompts are practice unless Canvas has an assignment for them. For every assignment and its due date, including the discussion post and peer reply, see Canvas.

## Self-Check Prompts

*Estimated time: ~30 minutes*

Before moving on, answer the three prompts in a notes document or on a piece of paper. These won't be submitted or graded, they're meant to help you recall what you've learned. If you're unsure how to answer, revisit the relevant reading before continuing.

#### Prompt 1 - Parametric vs. Non-Parametric Memory

In your own words, explain the difference between parametric and non-parametric memory. Give one concrete example from a professional domain (healthcare, legal, education, etc.) where non-parametric memory would be essential.

#### Prompt 2 - Six-Stage RAG Pipeline

Name each of the six functional stages of a RAG pipeline with a brief description of what happens at each stage.

#### Prompt 3 - RAGAS Diagnostic Interpretation

Your RAG system scores high on context recall but low on faithfulness. Is the problem in retrieval, generation, or both? Identify the specific failure mode this indicates, and describe one remediation you would try first.

## Guided Lab Exercise - RAG Pipeline

*Estimated time: ~2 hrs*

!!! warning "Platform setup — read before starting"

    The lab is a Jupyter notebook. You run it in the GPU build of MESA JupyterLab, in a web browser, with your CyVerse account, so there is nothing to install. Running it in Jupyter on your own computer is optional. [Labs, notebooks, and API keys](../../start-here/labs-and-notebooks.md) has the steps. The notebook needs an embedding model and a language model. By default it makes the embeddings inside the notebook with a small `sentence-transformers` model, and for the language model it uses the course model, `qwen3.5:9b`, through the Ollama server in the GPU build of MESA JupyterLab, so you need no API key for the model. Before you start, open a terminal in the app and run `ollama-setup`. Do this once per session: it downloads the model, which is deleted when the app ends. Launching a GPU build needs GPU access on your CyVerse account. You get it by enrolling in the course's [CyVerse workshop](https://user.cyverse.org/workshops/221){target=_blank}. The notebook can also be set to OpenAI for both models, which needs an OpenAI API key. That is optional. Any paid tools for the labs are announced in Canvas.

In this lab, you will build a working RAG pipeline using LangChain, from document loading through retrieval-augmented question answering over a multi-document corpus.

**Open the lab notebook:** [Module-3-Lab.ipynb](lab-notebook.md)

The corpus is NIST's AI Risk Management Framework ([NIST AI 100-1](../../materials/module3/NIST.AI.100-1.pdf)) and its Generative AI Profile ([NIST AI 600-1](../../materials/module3/NIST.AI.600-1.pdf)), both public-domain US government publications. The notebook downloads them for you.

### Guided lab notebook flow

The notebook walks you through a complete RAG pipeline build sequence in four phases:

1. Environment setup and document loading using PyPDFLoader.
2. Text splitting with RecursiveCharacterTextSplitter and embedding generation into a Chroma vector store.
3. Retrieval and generation composed with LangChain Expression Language — a `k=4` retriever whose chunks are formatted into a prompt for a chat model, returning the answer and its source chunks together — then tested across five evaluation queries.
4. Multi-document extension by adding a second corpus and observing retrieval precision tradeoffs.

All detailed instructions, checks, and logging prompts are embedded directly in the notebook.

## Hands-On Project

*Estimated time: ~2 hours*

In this project, you will continue in the same notebook from the guided lab to conduct a controlled chunking and retrieval optimization experiment. You will vary one parameter at a time across four experiment runs, score answer quality on a 1–4 rubric against ten evaluation questions with reference answers, and write a mechanistic analysis of your results.

### Project notebook flow

Part B of the notebook walks you through a controlled 4-run parameter variation experiment on ten evaluation questions about the AI RMF, each with a reference answer and the page it comes from:

1. Run 1 — Small fixed-size chunking baseline (chunk_size=256, chunk_overlap=25, similarity search, k=4).
2. Run 2 — Larger fixed-size chunking (chunk_size=512, chunk_overlap=50) to observe context completeness vs. noise tradeoffs.
3. Run 3 — MMR retrieval (lambda_mult=0.5) to test diversity-based retrieval against similarity search.
4. Run 4 (optional) — Metadata-filtered retrieval on the two-document store from Step A4, to evaluate precision gains from source-level filtering.
5. Experiment log — the mean score for each run and a two-paragraph mechanistic conclusion, written before you check it against the notebook's retrieval evidence.
6. RAGAS metric interpretation — plain-language interpretation of four provided RAGAS metric scores for a non-technical stakeholder.

The rubric, the evaluation questions and the instructions for every step are in the notebook.

!!! info "What to submit"

    **GitHub and Canvas**: This is homework, so it goes in two places. Commit the notebook to your course GitHub repository, and turn it in through its Canvas assignment. The Canvas copy is the graded one. See Canvas for the assignment and its due date. Submit the completed `.ipynb` file (guided lab + hands-on project) with all cells executed and output visible. Filename: `Module3_Lab_[YourName].ipynb`.

## Peer Discussion: RAG Corpus Design for Your Domain

*Estimated time: ~60 minutes*

### Part 1: Discussion Post

*Estimated time: ~30 min*

Now that you have hands-on experience building and tuning a RAG pipeline, apply what you learned to your own domain. Post to the Module 3 Discussion Forum addressing the following:

**Section 1 — Domain and Document Sources**

Identify a specific domain where you would deploy a RAG system (your field of study, workplace, or a domain you're familiar with). List 2–3 document sources you would ingest into the knowledge base. For each source, specify: the document type (e.g., PDF reports, HTML documentation, spreadsheets, slide decks), approximate volume (number of documents or pages), and how frequently the content is updated.

**Section 2 — Document Characteristics and Pipeline Challenges**

Identify at least one characteristic of your documents that would require special handling in the RAG pipeline. Examples: dense tables or structured data that would be destroyed by naive text splitting; documents with headers/sections where semantic boundaries don't align with fixed character counts; mixed-format content (code + prose, or images with captions); domain-specific jargon that general-purpose embeddings may not represent well; multilingual content; legal or regulatory language where precise wording matters.

Explain how this characteristic would affect your chunking or retrieval strategy — referencing what you observed in your hands-on experiment.

**Section 3 — Configuration Choices Informed by Your Experiment**

Based on your experiment results, specify: (1) the chunking configuration you would start with and why; (2) the retrieval method (similarity search, MMR, or metadata-filtered) you would choose and what property of your corpus motivates that choice. Your justification must reference a specific observation from your experiment (e.g., "In Run 3, MMR improved scores on multi-faceted queries — my domain involves similar queries because...").

### Part 2: Peer Reply

*Estimated time: ~30 min*

Reply to at least one classmate's post. Your reply must do one of the following:

* **Identify a chunking or retrieval risk:** Based on the document characteristics they described, identify a specific failure mode their proposed configuration might encounter. Explain why that failure mode is likely given their corpus properties.
* **Suggest an alternative approach:** Propose a different chunking strategy, retrieval method, or preprocessing step that could better handle one of their document characteristics. Explain the tradeoff your suggestion introduces.

!!! info "What to submit"

    **Discussion Initial Post**: Addresses all three sections. See Canvas for where to post it and for its due date.

    **Peer Reply**: substantive engagement (≥100 words) identifying a risk or suggesting an alternative. See Canvas for the due date.

<p class="course-provenance" markdown>Migrated from the [course wiki](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-3:-Activities){target=_blank} (wiki page last changed 2026-08-11). Spotted a problem? [Edit this page](https://github.com/unm-cs/aiaa-s27/edit/main/docs/modules/module-3/activities.md){target=_blank}.</p>
