---
title: 'Lesson 1: What AI agents actually are'
description: 'Module 1 lesson on what an AI agent is: the four-stage agent loop, the four properties of an agent from Wooldridge and Jennings (1995), and why a chatbot, a script, an API call and a search engine are not agents; with a reading guide and five practice questions.'
type: Lesson
tags:
- module-1
- student-facing
- lesson
- ai-agents
- agent-loop
- wooldridge-jennings
module: 1
status: stable
generated:
  by: claude/fable-5-2
  at: '2026-12-23T00:00:00Z'
sources:
- id: wiki-v2-lesson
  resource: https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Foundational-Concepts
  title: 'AI Automation and Agents v2 wiki: Module-1:-Foundational-Concepts (the Chapter 1 lesson)'
  author: Michelle Yung; Carlos Lizárraga-Celaya
  last_modified: '2026-07-23T08:01:20-07:00'
- id: wiki-v2-addendum
  resource: https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1.2-Addendum
  title: 'AI Automation and Agents v2 wiki: Module-1.2-Addendum (Reading Guide 1 and the Chapter 1 quiz)'
  author: Carlos Lizárraga-Celaya
  last_modified: '2026-08-05T17:04:48-07:00'
- id: wiki-v2-activities
  resource: https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Activities
  title: 'AI Automation and Agents v2 wiki: Module-1:-Activities (the self-check prompts)'
  author: Michele Cosi; Michelle Yung; Carlos Lizárraga-Celaya
  last_modified: '2026-07-22T16:42:32-07:00'
---

# Lesson 1: What AI agents actually are

**You will:** be able to tell an AI agent from a chatbot, a rule-based script, an API call and a search engine, and say what happens at each of the four stages of the agent loop. This is Module 1 objective 1.

**You need:** nothing before this lesson. If you have not taken the [diagnostic survey](../diagnostic-survey.md) in Canvas, take it first.

!!! info "In CS 491 and CS 591"

    This lesson is reading. The questions under *Check your understanding* are ungraded practice for
    self-study. The graded Module 1 quiz is in Canvas: see Canvas for the assignment and its due date.

## The idea in one sentence

An AI agent is a system that acts on its own toward a goal by running a loop (perceive, plan, act, observe). A chatbot, a rule-based script, an API call and a search engine each fall short of that in a different way.

## The lesson

The four-stage agent loop that this lesson defines, and the point at which the agent leaves it.

```mermaid
flowchart TD
    A["Perceive"] -- environment state --> B["Plan"]
    B -- chosen action --> C["Act"]
    C -- tool output --> D["Observe"]
    D -- updated state --> E{"Task complete?"}
    E -- no --> A
    E -- yes --> F["Conclude"]
```

Public discourse around AI often confuses four structurally distinct entities: chatbots,
search engines, rule-based automation scripts, and AI agents. This is not a minor
terminological imprecision — it leads to fundamental errors in system design, risk assessment,
and organizational decision-making. Module 1 begins by resolving this confusion with analytical
precision.

### The four-stage agent loop

Wooldridge and Jennings (1995) — the foundational theoretical paper on intelligent agents —
define an agent as a computer system capable of autonomous action in an environment in
order to meet its design objectives. The critical word is 'autonomous': an agent acts without
continuous human direction. The LangChain Conceptual Guide operationalizes this definition in
contemporary practice through a four-stage agent loop:

| Stage | What the Agent Does | Technical Mechanism | Professional Analogy |
| --- | --- | --- | --- |
| **PERCEIVE** | Reads the current environment state | Processes context window: instructions, tool outputs, history | A consultant reads the brief, prior meeting notes, and available data before responding |
| **PLAN** | Decides what action to take next | LLM reasoning step: selects the next tool or determines task completion | The consultant drafts a response strategy, selecting which of their available resources to deploy |
| **ACT** | Executes the chosen action via a tool call | Issues a structured tool call (web search, code execution, file write, API request) | The consultant executes: sends an email, retrieves a document, runs a calculation |
| **OBSERVE** | Reads the tool output and updates state | Parses tool response; decides whether to loop again or conclude | The consultant reads the result, determines whether the task is complete, and acts accordingly |

### Four properties that define a true agent (Wooldridge & Jennings, 1995)

* **Autonomy:** The agent operates without continuous human direction. It makes decisions based
on its own internal state and goals, not external prompts at each step.

* **Reactivity:** The agent perceives its environment and responds to changes in that environment
in a timely fashion — it is not executing a fixed script.

* **Pro-activeness:** The agent does not merely react to stimuli; it exhibits goal-directed behavior,
taking initiative to achieve design objectives.

* **Social ability:** The agent can interact with other agents (and humans) using defined
communication protocols — essential for multi-agent systems introduced in Module 4.

### What is not an AI agent

| System Type | Why It Is Not an AI Agent |
| --- | --- |
| **Chatbot** | Responds to a single prompt; has no persistent state across the conversation turn; cannot take actions in external systems; does not loop. |
| **Rule-based script** | Executes a fixed sequence of steps; has no capacity to reason, adapt, or select actions based on context; has no LLM component. |
| **API call** | A single request-response transaction with no reasoning, planning, or state — a tool that an agent might use, not an agent itself. |
| **Search engine** | Retrieves information based on a query; does not plan, act, or use tools autonomously; has no goal-directed behavior. |

!!! note "Why this matters"

    Every design decision in the course — from tool selection to memory architecture to
    responsible deployment — depends on whether you are working with a true agent or one of
    its lookalikes. Misclassifying a system as an 'agent' when it is a script leads to unrealistic
    expectations, inappropriate risk assessments, and flawed evaluation frameworks. Precision
    here is not pedantry; it is professional practice.

## Read and watch { #read-and-watch }

* [LangChain - What are Agents?](https://docs.langchain.com/oss/python/langchain/agents){target=_blank}
* Wooldridge, M., & Jennings, N. R. (1995). [Intelligent agents: Theory and practice](../readings/intelligent-agents-wooldridge-jennings.md). The knowledge engineering review, 10(2), 115-152.
* [Video 1: "What are Agents?"](https://www.youtube.com/watch?v=F8NKVhkZZWI){target=_blank} - IBM Technology

**If you have more time**, on this site:

* [What Is an AI Agent?](../readings/what-is-an-agent.md): a reading that sets LangChain's engineering definition beside Wooldridge and Jennings' theoretical one.
* [AI Agents Glossary worksheet](../worksheets/ai-agents-glossary.md): fill it in as you read.

## Reading guide { #reading-guide }

Work through the guiding questions as you read. They point at the ideas that the practice questions below, and the module quiz, ask about.

**Sources covered:**

- Wooldridge, M., & Jennings, N. R. (1995). Intelligent agents: Theory and practice. *The Knowledge Engineering Review, 10*(2), 115–152.
- LangChain Conceptual Guide: What are Agents?
- Video: "What are Agents?" — IBM Technology

**Chapter connection:** These three sources together bridge the foundational theoretical definition of an agent (Wooldridge & Jennings) with its contemporary engineering implementation (LangChain) and a practitioner-accessible overview (IBM video). Read them in the order listed: theory first, then practice.

### Overview

Wooldridge and Jennings (1995) is the canonical theoretical treatment of intelligent agents. Written before the modern deep-learning era, it nonetheless defines properties — autonomy, reactivity, pro-activeness, and social ability — that remain the standard analytical vocabulary for evaluating whether a system qualifies as a "true" agent. The LangChain Conceptual Guide operationalizes these properties for contemporary LLM-based agent systems, grounding them in the four-stage agent loop (perceive → plan → act → observe) that every automation framework in this course implements. The IBM Technology video serves as a visual synthesis of both sources, suitable for review after reading.

### Key Terms and Concepts

| Term | Working Definition |
|---|---|
| **Intelligent agent** | A computer system capable of autonomous action in an environment to meet its design objectives (Wooldridge & Jennings, 1995) |
| **Autonomy** | The agent operates without continuous human direction, making decisions from its own internal state |
| **Reactivity** | The agent perceives its environment and responds to changes in a timely fashion — it is not executing a fixed script |
| **Pro-activeness** | The agent exhibits goal-directed behavior, taking initiative rather than merely reacting to stimuli |
| **Social ability** | The agent can interact with other agents and humans using defined communication protocols |
| **Agent loop** | The four-stage cycle: Perceive → Plan → Act → Observe, which underlies every automated agent system |
| **ReAct pattern** | Reasoning and Acting — a prompting pattern in which the agent alternates between Thought, Action, and Observation steps |
| **Tool** | An external capability (API, database query, file operation) that an agent can invoke during the Act stage |
| **Environment** | The external context an agent perceives and acts upon — includes files, databases, APIs, and other agents |
| **BDI model** | Beliefs–Desires–Intentions — a theoretical model for reasoning about agent internal states (Wooldridge & Jennings) |

### Guiding Questions

#### Section A — Wooldridge & Jennings (1995)

1. Wooldridge and Jennings distinguish between a "weak notion" and a "strong notion" of agency. What additional properties characterize the strong notion, and why does the course adopt the weak notion as its working definition?

2. The paper defines reactivity as responding to changes "in a timely fashion." Why is the phrase "in a timely fashion" analytically significant? What would distinguish a reactive agent from one that is simply reading from a static input?

3. Pro-activeness requires that the agent take initiative to meet its design objectives, not merely respond to stimuli. Identify one scenario in an organizational workflow where this distinction would matter practically.

4. Social ability is defined as the capacity to interact using "agent communication languages." Why does this property become especially important in multi-agent systems (a topic introduced in Module 4)?

5. The authors argue that the term "agent" is overloaded — applied to systems that do not meet all four weak-notion properties. Identify two examples of systems that are commonly called "agents" in commercial contexts but would fail Wooldridge and Jennings' weak-notion criteria.

#### Section B — LangChain Conceptual Guide: What are Agents?

6. The LangChain guide describes the agent loop as: Perceive → Plan → Act → Observe. Map each stage onto one of Wooldridge and Jennings' four agent properties. Where does the mapping break down or require nuance?

7. In the LangChain framework, what distinguishes a "tool call" from an ordinary function call in a conventional program? What property of the agent determines when and whether a tool is invoked?

8. The Conceptual Guide describes the LLM as the "reasoning engine" of the agent. What specific capability of the LLM enables the Plan stage of the loop? What does this imply about the role of prompt design in agent behavior?

9. The ReAct pattern structures agent reasoning as alternating Thought → Action → Observation cycles. What would happen if the Observation stage were omitted — that is, if the agent acted but received no feedback on the result?

#### Section C — IBM Technology Video: "What are Agents?"

10. After watching the video, identify one concept from Wooldridge & Jennings that the video explains accurately and one concept it simplifies in a way that could mislead a practitioner. Justify your assessment by citing the original paper.

11. The video distinguishes agents from chatbots and from APIs. Summarize the video's explanation of each distinction in one sentence each. Then evaluate: are these distinctions sufficient for a professional making architectural decisions, or do they omit critical nuance?

### Critical Thinking Prompts

- The agent loop (perceive → plan → act → observe) is structurally similar to the Plan-Do-Check-Act (PDCA) cycle used in organizational quality management. What does this structural parallel suggest about the generalizability of agent-based thinking beyond AI systems?

- A large language model without tool access cannot take actions in the world — it can only produce text. What does this imply about the relationship between LLMs and agents? Is a standalone LLM an agent by Wooldridge and Jennings' definition?

## Check your understanding { #check-your-understanding }

Before the questions, write brief answers to these prompts in your notes or on paper.

**Agent or chatbot.** In your own words, what is the difference between a chatbot and an AI agent? Write one precise sentence that would allow a colleague who has not taken this course to correctly classify a new system as one or the other.

**The agent loop, from memory.** Close your notes. Sketch the agent loop from memory - label each stage and write one sentence describing what happens at that stage. If you cannot reproduce the loop without looking, read the section [The four-stage agent loop](#the-four-stage-agent-loop) again, and the LangChain page under [Read and watch](#read-and-watch), before you go on.

Five practice questions on this lesson's readings: Wooldridge & Jennings (1995), LangChain Conceptual Guide, IBM Technology Video. For each one, commit to an answer, then open *Show answer and feedback*. Feedback is given for every option, so you can see why a wrong answer is wrong.

### Question 1

Wooldridge and Jennings (1995) define four properties that constitute a "weakly" intelligent agent. A traditional rule-based automation script runs at 6 a.m. every day and executes the same fixed sequence of steps whatever it finds — an empty inbox, a changed file format, a folder that no longer exists. Which property does this behavior most directly violate, and why?

A. Social ability — the script cannot interact with other agents using communication protocols.

B. Reactivity — the script does not respond to changes in its environment; it executes the same fixed sequence regardless of environmental state.

C. Pro-activeness — the script runs on a schedule, and pro-activeness is the property of acting on external triggers such as a clock.

D. Autonomy — the script requires continuous human scheduling to operate and cannot act independently.

??? success "Show answer and feedback"

    **Correct Answer: B**

    ✅ **B is correct.** A rule-based script follows a predetermined sequence and does not sense or respond to changes in environmental conditions — it executes the same steps whether or not the environment has changed relevantly. Wooldridge and Jennings define reactivity as the capacity to perceive the environment and respond to changes "in a timely fashion." A script that ignores environmental state violates this property, regardless of how sophisticated its fixed logic is.

    ❌ **A is incorrect.** Social ability concerns the capacity to communicate with other agents using agent communication languages — a property relevant to multi-agent systems. A script's failure to exhibit social ability is a genuine limitation, but it is not the property most directly violated by the description "fixed sequence of steps." Many legitimate agents also lack social ability in the technical sense.

    ❌ **C is incorrect.** It misdefines pro-activeness. Pro-activeness is initiative that no trigger prompts — in the lesson's words, a pro-active agent "does not merely react to stimuli" — so acting when a clock fires is not what the property means. Firing on a timer does not make the script reactive either: reactivity is perceiving changes in the environment and responding to them, and the description shows the script ignoring every change it meets. That evidence is why the answer is reactivity, not the property this option misdefines.

    ❌ **D is incorrect as the best answer.** Autonomy refers to operating without continuous human direction during execution — not merely without a human scheduling trigger. Many scripts run without human intervention once initiated. The scheduling mechanism does not itself violate autonomy; the fixed, environment-ignoring execution sequence is the more salient failure point.

### Question 2

In the LangChain Conceptual Guide's four-stage agent loop, what is the primary function of the **Observe** stage?

A. To make the stop-or-continue decision — that is its only job; the tool result itself is carried into the next step by the Plan stage.

B. To update the agent's context window with the result of the previous action, enabling the agent to plan the next step with current information.

C. To log the agent's actions to an external audit trail for compliance and monitoring purposes.

D. To retrieve relevant background information from the agent's memory store before the next Plan stage.

??? success "Show answer and feedback"

    **Correct Answer: B**

    ✅ **B is correct.** The Observe stage feeds the result of the completed tool call or action back into the agent's context window. This updated context is what the LLM uses as input to the next Plan stage. Without Observation, the agent would plan each successive step using only its original context — it would be blind to what its prior actions actually produced, making multi-step task completion unreliable. The loop's effectiveness depends entirely on this feedback mechanism.

    ❌ **A is incorrect.** Observe does include the stop-or-continue decision — the lesson's table says it "decides whether to loop again or conclude" — but that is not its only job, and the Plan stage does not carry the result forward. Observe reads the tool output and updates the agent's state, and the decision to loop or conclude is made from that updated state. Without the update in B there would be nothing to decide from, which is why B, not A, is the Observe stage's primary function.

    ❌ **C is incorrect.** Audit logging is an infrastructure concern in production deployment, not a function of the Observe stage in the conceptual agent loop. The LangChain guide does not define Observe as a logging step. Logging may be implemented alongside Observation but is architecturally distinct.

    ❌ **D is incorrect.** Memory retrieval is architecturally associated with the Perceive stage (gathering initial context) or may occur during the Plan stage when the agent queries its memory store. The Observe stage specifically handles the return value of the action just executed — it is forward-feeding into the next cycle, not backward-looking into long-term memory.

### Question 3

A product team describes their new software as an "AI agent" because it uses a large language model to answer customer service questions in a chat window. Applying Wooldridge and Jennings' framework, which statement best characterizes this system?

A. It qualifies as a full agent because it uses an LLM, which satisfies the autonomy and reactivity properties by design.

B. It likely fails the pro-activeness property: without a mechanism to initiate actions toward goals, it functions as a reactive chatbot that responds to prompts rather than pursuing objectives.

C. It qualifies as an agent if and only if it can escalate a case to a human supervisor, because that demonstrates social ability.

D. The question cannot be answered without knowing whether the LLM was fine-tuned on domain-specific data.

??? success "Show answer and feedback"

    **Correct Answer: B**

    ✅ **B is correct.** A chat interface that generates responses to user prompts satisfies reactivity (it responds to input) but does not exhibit pro-activeness — it takes no goal-directed initiative without a user prompt. It also likely lacks meaningful autonomy if it cannot take actions in the world beyond generating text. This system is accurately described as a chatbot, not an agent in the Wooldridge and Jennings sense. The commercial use of "AI agent" in product marketing is precisely the terminological overloading the authors warn against.

    ❌ **A is incorrect.** Using an LLM does not automatically satisfy any of the four agent properties. The LLM is a component; whether the system built around it satisfies autonomy, reactivity, pro-activeness, and social ability depends on the system's architecture, not the model it incorporates. Many LLM-based chatbots are not agents.

    ❌ **C is incorrect.** Social ability in the Wooldridge and Jennings framework refers to communication using defined agent communication languages in multi-agent contexts — not to the common-language notion of "social" behavior. The ability to escalate to a human might satisfy a practical requirement, but it does not constitute social ability in the technical sense, and social ability alone would not make the system a full agent.

    ❌ **D is incorrect.** Fine-tuning concerns the quality of the LLM's outputs, not the architectural properties that determine agent status. Whether the model is fine-tuned has no bearing on whether the surrounding system exhibits autonomy, reactivity, pro-activeness, or social ability.

### Question 4

The ReAct (Reasoning and Acting) pattern structures agent reasoning as alternating Thought → Action → Observation cycles. What cognitive function does the **Thought** step perform that is not performed by a conventional function call in a deterministic program?

A. It converts natural language input into structured API parameters.

B. It selects which tool to invoke and generates the rationale for that selection based on the current context, enabling flexible, context-sensitive control flow.

C. It verifies that the previous action completed without error before proceeding to the next step.

D. It retrieves relevant examples from the agent's few-shot example library to improve output quality.

??? success "Show answer and feedback"

    **Correct Answer: B**

    ✅ **B is correct.** In a deterministic program, the control flow (which function to call next) is specified statically by the programmer. In ReAct, the Thought step uses the LLM to reason about the current situation — including the goal, prior observations, and available tools — and dynamically select the most appropriate next action. This is qualitatively different from a function call: the control flow is generated at runtime by the model's reasoning, not pre-specified by code. This is what enables agents to handle novel situations that the programmer did not anticipate.

    ❌ **A is incorrect.** Converting natural language to structured parameters is part of how the agent invokes a tool (a parsing or templating function), not what the Thought step does. Parameter extraction may occur as part of the Action step, but the Thought step's function is reasoning about what action to take, not formatting that action's inputs.

    ❌ **C is incorrect.** Error verification is a function of the Observation step — the agent reads the result of the action (including error signals) and incorporates that into its context. The Thought step precedes the action and cannot verify an action that has not yet occurred.

    ❌ **D is incorrect.** Few-shot example retrieval is an optional technique for improving LLM performance but is not what defines or characterizes the Thought step in the ReAct pattern. The Thought step can operate with or without retrieved examples; its defining feature is dynamic reasoning about the current context to select the next action.

### Question 5

A colleague argues: "We should use an AI agent for this workflow because agents are always more powerful than scripts." Which response best applies Wooldridge and Jennings' framework to evaluate this claim?

A. The colleague is correct: agents are definitionally more capable than scripts because they can use tools, while scripts cannot.

B. The claim is false: scripts are always preferable because they are deterministic and auditable, whereas agents introduce unpredictable behavior.

C. The claim is imprecise: "more powerful" depends on the workflow's environmental properties. For deterministic, fully rule-specifiable workflows, a script may be preferable; for dynamic, partially observable environments, an agent architecture is more appropriate.

D. The claim is correct only if the agent uses a large language model with at least 70 billion parameters, which is the threshold at which reasoning capability surpasses scripted logic.

??? success "Show answer and feedback"

    **Correct Answer: C**

    ✅ **C is correct.** Wooldridge and Jennings' framework implies that agent properties — especially reactivity and pro-activeness — are most valuable in environments that are dynamic, partially observable, and non-deterministic. For workflows that are fully deterministic and can be completely specified in advance, a script is often more appropriate: it is predictable, auditable, and carries no additional overhead. This maps directly onto the Module 1 Workflow Decomposition Framework's distinction between rule-based and non-rule-based workflows. The choice between agent and script is a professional judgment, not a categorical hierarchy.

    ❌ **A is incorrect.** The ability to call tools is an architectural feature, not a guarantee of superiority. Scripts can also call APIs and external services. The relevant distinction is whether the system responds to environmental changes and takes goal-directed initiative — not merely whether it can invoke external functions.

    ❌ **B is incorrect.** This is an overcorrection. Agents are the appropriate architecture for a wide class of professionally important workflows — particularly those involving unstructured input, dynamic conditions, or multi-step reasoning that cannot be fully pre-specified. Dismissing agents in favor of scripts in all cases ignores the substantial class of problems for which scripted automation is inadequate.

    ❌ **D is incorrect.** Parameter count is a proxy for model capability, not a meaningful threshold for determining when an agent architecture supersedes scripted logic. The choice of agent vs. script is determined by workflow properties (observability, determinism, goal complexity), not by the size of the underlying model. This option conflates model capability with architectural design choice.

## Next

- [Lesson 2: The automation ecosystem](the-automation-ecosystem.md)
- [The Module 1 pathway](../overview.md), for what comes when

<p class="course-provenance" markdown>Arranged on 2026-12-23 from the Chapter 1 lesson, its reading guide and its quiz in the course wiki ([Module-1:-Foundational-Concepts](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Foundational-Concepts){target=_blank} and [Module-1.2-Addendum](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1.2-Addendum){target=_blank}). Spotted a problem? [Edit this page](https://github.com/unm-cs/aiaa-s27/edit/main/docs/modules/module-1/lessons/what-ai-agents-are.md){target=_blank}.</p>
