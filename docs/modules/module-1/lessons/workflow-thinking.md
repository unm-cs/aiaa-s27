---
title: 'Lesson 4: Workflow thinking'
description: 'Module 1 lesson on workflow thinking: the six-component workflow decomposition framework (trigger, steps, tools, branches, error handling, output) and the two-dimensional assessment of rule-based specification and consequence severity; with a reading guide and five practice questions.'
type: Lesson
tags:
- module-1
- student-facing
- lesson
- workflow-audit
- computational-thinking
- automation-assessment
module: 1
status: stable
generated:
  by: claude/fable-5-2
  at: '2026-12-23T00:00:00Z'
sources:
- id: wiki-v2-lesson
  resource: https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Foundational-Concepts
  title: 'AI Automation and Agents v2 wiki: Module-1:-Foundational-Concepts (the Chapter 4 lesson)'
  author: Michelle Yung; Carlos Lizárraga-Celaya
  last_modified: '2026-07-23T08:01:20-07:00'
- id: wiki-v2-addendum
  resource: https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1.2-Addendum
  title: 'AI Automation and Agents v2 wiki: Module-1.2-Addendum (Reading Guide 2 and the Chapter 4 quiz)'
  author: Carlos Lizárraga-Celaya
  last_modified: '2026-08-05T17:04:48-07:00'
---

# Lesson 4: Workflow thinking

**You will:** be able to specify a workflow by its six components and assess it on two dimensions: how rule-based it is, and how severe an error would be. You use both in the Workflow Audit (Module 1 objectives 5 and 6).

**You need:** [Lesson 3](ai-literacy.md).

!!! info "In CS 491 and CS 591"

    This lesson is reading. The questions under *Check your understanding* are ungraded practice for
    self-study. The graded Module 1 quiz is in Canvas: see Canvas for the assignment and its due date.

## The idea in one sentence

A workflow can be automated only when it is specified precisely: its trigger, steps, tools, branches, error handling and output. Whether it should be automated is a separate question with two parts: how rule-based it is, and how much an error would cost.

## The lesson

Jeannette Wing's (2006) foundational essay on computational thinking argues that the ability to decompose problems, recognize patterns, and abstract processes into clear specifications is a fundamental intellectual skill, analogous to reading and arithmetic, rather than one specific to computer scientists. The following **Workflow Decomposition Framework** and **Two-Dimensional Automation Assessment** explains how one can systematically break down any multi-step professional process into its atomic components and assess it's potential for automation.

### The workflow decomposition framework

Every workflow capable of automation can be completely specified by six components: Trigger, Sequential Steps, Tools and Resources, Conditional Branches, Error Handling, and Output.

| Component | Definition | Why It Matters for Automation |
| --- | --- | --- |
| **TRIGGER** | The specific event that initiates the workflow — a received email, a scheduled time, a form submission, a file upload | Agents must know exactly what starts them. Vague triggers produce agents that activate at the wrong time or not at all. |
| **SEQUENTIAL STEPS** | The ordered set of actions the workflow executes — minimum four steps; each step must be atomic and non-ambiguous | Agents cannot execute ambiguous instructions. Each step must be specifiable precisely enough to be delegated. |
| **TOOLS AND RESOURCES** | The systems, files, APIs, and data sources touched at each step — named specifically (e.g., 'Google Sheets API', not 'spreadsheet') | Tool identification directly maps to agent tool provisioning. Vague resource naming is a design error. |
| **CONDITIONAL BRANCHES** | Decision points where the workflow splits based on evaluated conditions — the if/then logic that real processes always contain | Agents implement conditionals via routing logic. Undocumented branches produce agents that fail silently on edge cases. |
| **ERROR HANDLING** | What happens when a step fails, returns unexpected output, or times out — the fallback logic | Production agents must handle failures gracefully. Workflows without error handling are prototype-grade, not production-grade. |
| **OUTPUT** | The final deliverable of the workflow — specified precisely (file format, destination, recipient, content type) | Agents need a concrete termination condition. Undefined outputs produce agents that run indefinitely or terminate prematurely. |

### The two-dimensional automation assessment framework

The following automation assessment framework evaluates any workflow across two independent dimensions to produce a justified automation-potential score.

#### Dimension 1: rule-based specification (1–5 scale)

How fully can this workflow be specified as a set of rules that apply consistently, without human judgment, across all expected inputs?

- A score of 5 means every step has a deterministic rule.
- A score of 1 means every step requires human judgment that cannot be codified.
- Higher scores indicate higher automation potential.

#### Dimension 2: consequence severity of errors (1–5 scale, inverse)

If an automated step produces an incorrect output, how severe are the consequences?

- A score of 1 means errors are immediately visible, easily corrected, and costless (low severity = high automation potential).
- A score of 5 means errors are irreversible, legally significant, or harmful to people (high severity = lower automation potential regardless of rule-based specification).

### Interpreting the output

The framework produces a two-dimensional profile, not a single score. A workflow can be highly rule-based and highly high-stakes. This combination does not rule out automation, but it mandates human-oversight checkpoints, extensive testing, and explicit approval gates before the agent takes any irreversible action.

### Shared vocabulary

The vocabulary of this assessment — rule-based, high-stakes, reversibility, blast radius — will be used throughout the course.

## Read and watch { #read-and-watch }

* Wing, J. M. (2006). [Computational thinking](https://dl.acm.org/doi/pdf/10.1145/1118178.1118215){target=_blank}. Communications of the ACM, 49(3), 33-35

**If you have more time**, on this site:

* [Intelligent Agents: Theory and Practice (Reading Summary)](../readings/intelligent-agents-wooldridge-jennings.md): a summary of the paper that this lesson's reading guide returns to.

## Reading guide { #reading-guide }

Work through the guiding questions as you read. They point at the ideas that the practice questions below, and the module quiz, ask about.

!!! note "A second reading of the same paper"

    This guide returns to Wooldridge & Jennings (1995), which you first read for [Lesson 1](what-ai-agents-are.md). Here the focus is how that foundational theory connects to workflow decomposition and computational thinking, which are the analytical tools you will apply in the Workflow Audit.

**Sources covered:**

- Wing, J. M. (2006). Computational thinking. *Communications of the ACM, 49*(3), 33–35.
- Wooldridge, M., & Jennings, N. R. (1995). *(Re-read: Sections on agent environment and agent architecture)*

**Chapter connection:** Wing's essay provides the intellectual foundation for why systematic workflow decomposition is a generalizable cognitive skill, not merely a software engineering technique. The targeted Wooldridge & Jennings re-read anchors the theoretical notion of agent environment to the practical concept of workflow trigger and output.

### Overview

Jeannette Wing's 2006 essay is one of the most cited papers in computing education, arguing that computational thinking — decomposing problems, recognizing patterns, and abstracting processes into clear specifications — is a fundamental intellectual skill applicable well beyond programming. The essay's central claim directly motivates the Workflow Decomposition Framework used in Module 1: if you can specify a workflow with sufficient precision that another agent (human or AI) could execute it without ambiguity, you have demonstrated computational thinking. The Wooldridge & Jennings re-read focuses on agent environment structure, which maps directly onto the "trigger" and "output" fields of the Workflow Mapping Template.

### Key Terms and Concepts

| Term | Working Definition |
|---|---|
| **Computational thinking** | The thought processes involved in formulating problems and their solutions so that the solutions are representable in a form that can be effectively carried out by an information-processing agent (Wing, 2006) |
| **Decomposition** | Breaking a complex process into smaller, independently specifiable steps |
| **Abstraction** | Suppressing irrelevant detail to expose the essential structure of a problem |
| **Pattern recognition** | Identifying recurring structures across problem instances that can be generalized into reusable rules |
| **Trigger** | The event or condition that initiates a workflow — maps to the agent's initial Perceive stage |
| **Conditional branch** | A workflow step where the next action depends on the evaluation of a condition — maps to the Plan stage |
| **Blast radius** | The scope of downstream consequences if an automated step produces an incorrect output |
| **Rule-based specification** | A workflow step that can be executed by applying a deterministic rule consistently across all inputs |
| **Reversibility** | The degree to which the output of a workflow step can be undone or corrected after execution |
| **Automation potential** | A two-dimensional assessment of how fully a workflow can be automated given its rule-based specification score and consequence severity score |

### Guiding Questions

#### Section A — Wing (2006): Computational Thinking

1. Wing defines computational thinking as "the thought processes involved in formulating problems and their solutions so that the solutions are representable in a form that can be effectively carried out by an information-processing agent." Why is the phrase "information-processing agent" significant for this course? What does it imply about the relationship between workflow documentation and agent design?

2. Wing argues that computational thinking is "a fundamental skill for everyone, not just computer scientists." What specific habits of mind does she claim constitute computational thinking? Identify three of them and explain how each applies to the task of documenting a professional workflow.

3. Wing distinguishes abstraction — "the one skill that makes computer scientists tick" — from simplification. What is the difference? Give one example of inappropriate simplification in a workflow specification and one example of appropriate abstraction.

4. The essay was written in 2006, before modern LLMs. Which of Wing's claims about computational thinking appear most durable in an era where LLMs can generate code and automate reasoning tasks? Which claims require revision in light of current AI capabilities?

5. Wing states that computational thinking involves "thinking recursively." What would a recursive workflow structure look like, and what challenges would it pose for the Workflow Decomposition Framework used in Module 1?

#### Section B — Wooldridge & Jennings (1995): Agent Environment (re-read)

6. Wooldridge and Jennings classify agent environments along four dimensions: accessible vs. inaccessible, deterministic vs. non-deterministic, episodic vs. non-episodic, and static vs. dynamic. Map each dimension onto a property of a professional workflow. Which dimension most directly determines whether a workflow is rule-based in the Module 1 two-dimensional assessment?

7. The paper argues that the hardest environments for agents are those that are inaccessible, non-deterministic, non-episodic, and dynamic simultaneously. Identify one professional workflow that exhibits all four properties and explain why it would score low on the rule-based dimension of the two-dimensional assessment.

8. The "trigger" field of the Workflow Mapping Template corresponds to what Wooldridge and Jennings call the agent's initial perception of its environment. Why is it important to specify the trigger precisely rather than loosely? What happens to automation reliability if the trigger condition is ambiguous?

### Critical Thinking Prompts

- The Workflow Decomposition Framework requires that a workflow be specified so completely that "another person who has never done your job could follow your workflow map as a procedure and produce the same output without asking a single clarifying question." How does this requirement relate to Wing's concept of abstraction? What level of abstraction is too high, and what level is too low?

- Wing argues that computational thinking precedes and enables automation. If this is true, what does it imply about the order in which a professional should approach a new automation project? What should come before the first tool is touched?

## Check your understanding { #check-your-understanding }

Five practice questions on this lesson's readings: Wing (2006) and Wooldridge & Jennings (1995). For each one, commit to an answer, then open *Show answer and feedback*. Feedback is given for every option, so you can see why a wrong answer is wrong.

### Question 1

Jeannette Wing (2006) argues that abstraction is the most important cognitive skill in computational thinking. In the context of the Module 1 Workflow Decomposition Framework, which activity best demonstrates abstraction as Wing defines it?

A. Listing every click and keyboard shortcut required to complete a workflow step, so that the specification is unambiguous.

B. Identifying the logical input, transformation, and output of each workflow step while omitting implementation-specific details that would change if the tool were replaced.

C. Drawing a visual flowchart of all decision points in the workflow using standardized BPMN notation.

D. Timing each step of the workflow to establish a quantitative baseline for measuring automation ROI.

??? success "Show answer and feedback"

    **Correct Answer: B**

    ✅ **B is correct.** Wing defines abstraction as "suppressing irrelevant detail to expose the essential structure of a problem." In workflow decomposition, this means specifying what a step does (its logical function: what goes in, what happens, what comes out) independently of how it is currently implemented (which application, which button, which keyboard shortcut). A specification that abstracts appropriately remains valid even if the underlying tool changes, and it communicates the step's function clearly to a system — human or AI — that might implement it differently. This is what makes a workflow specification generalizable.

    ❌ **A is incorrect.** Listing every click and keyboard shortcut is the opposite of abstraction — it is maximal concreteness at the implementation level. While such specificity might be appropriate for a narrow training document, it produces a workflow specification that is brittle (any interface change breaks it) and non-transferable (it cannot guide an agent using a different tool to accomplish the same step).

    ❌ **C is incorrect.** BPMN flowcharting is a useful visualization and formalization tool, but drawing a flowchart is not itself abstraction in Wing's sense. The quality of the abstraction depends on what level of detail is included in the flowchart, not on the notation used.

    ❌ **D is incorrect.** Timing steps is a measurement activity that produces quantitative data for ROI analysis — it is relevant to the automation assessment but is not an instance of abstraction. Abstraction is a cognitive process of structural reasoning, not measurement.

### Question 2

In the Module 1 Two-Dimensional Automation Assessment Framework, a workflow step is scored **5 on Dimension 1 (Rule-Based Specification)**. What does this score mean, and what does it imply for that step's contribution to the overall automation potential?

A. The step is fully deterministic: every valid input maps to a single correct output by a rule that applies consistently without human judgment. This maximizes the step's contribution to automation potential.

B. The step is highly complex and requires five distinct sub-steps, each of which must be handled separately by the automation framework.

C. The step has been implemented successfully in five previous automation projects and is therefore low-risk to automate.

D. The step affects five or more downstream steps, making it a high-leverage point in the workflow architecture.

??? success "Show answer and feedback"

    **Correct Answer: A**

    ✅ **A is correct.** Dimension 1 scores measure how fully a step can be specified as a deterministic rule applicable consistently across all inputs. A score of 5 means the step requires zero human judgment — every valid input maps to a single, unambiguous correct output through a rule the agent can execute reliably. This is the highest possible contribution to automation potential on Dimension 1. For example, "check whether invoice number appears more than once in column A" is fully rule-based: the answer is binary (yes/no) and applies the same logic regardless of the invoice's content.

    ❌ **B is incorrect.** The Dimension 1 scale measures judgment-vs.-rule specification, not step complexity or sub-step count. A step with five sub-steps could score anywhere on the 1–5 scale, depending on how rule-specifiable those sub-steps are.

    ❌ **C is incorrect.** Dimension 1 is a structural assessment of the step's specification properties, not a historical record of past automation attempts. Prior successful implementations are useful empirical evidence but do not define the scale.

    ❌ **D is incorrect.** The number of downstream steps affected by a given step describes its blast radius — a concept related to Dimension 2 (Consequence Severity), not Dimension 1. The dimensions measure independent properties and should not be conflated.

### Question 3

A workflow has the following profile: Dimension 1 (Rule-Based) = 5, Dimension 2 (Consequence Severity) = 5. What does the Two-Dimensional Assessment Framework prescribe for this workflow?

A. Full automation is contraindicated: high consequence severity always rules out automation regardless of how rule-based the workflow is.

B. The workflow can be automated immediately because the high rule-based score eliminates the risk implied by the high consequence severity.

C. Automation is feasible but requires human-oversight checkpoints, extensive testing, and explicit approval gates before any irreversible action is taken.

D. The workflow should be redesigned to reduce consequence severity before any automation decision is made.

??? success "Show answer and feedback"

    **Correct Answer: C**

    ✅ **C is correct.** The framework produces a two-dimensional profile, not a single go/no-go score. A workflow that is fully rule-based (5) and high-stakes (5) is technically automatable — the steps can be specified precisely — but the severity of errors mandates human oversight. This combination calls for approval gates before irreversible actions, extensive adversarial testing, and monitoring infrastructure. The framework does not categorically prohibit automation in high-stakes domains; it mandates that the risk profile be addressed architecturally through oversight mechanisms.

    ❌ **A is incorrect.** The framework does not contain a categorical "always" prohibition on automating high-consequence workflows. Many high-stakes workflows — medical record routing, financial transaction processing, legal document filing — are automated in practice, precisely because they are also highly rule-based. The key is appropriate risk controls.

    ❌ **B is incorrect.** A high rule-based score does not eliminate consequence severity risk. Automated systems can fail in ways that a rule-based specification does not anticipate (data corruption, edge cases, infrastructure failure). High rule-based specification reduces the probability of certain failure modes; high consequence severity means that when failures do occur, their impact is severe. Both dimensions matter independently.

    ❌ **D is incorrect.** Recommending workflow redesign to reduce consequence severity may be appropriate in some contexts, but the framework does not prescribe redesign as the default response to a high-severity score. Many workflows cannot have their consequence severity reduced — sending an email to a client is inherently a non-trivial action. The framework's response to this combination is human oversight, not redesign.

### Question 4

Wing (2006) states that computational thinking involves "thinking recursively." In the context of the Workflow Decomposition Framework, which scenario best illustrates recursive workflow structure?

A. A workflow that loops through all items in a list and applies the same processing steps to each item, where each item's output feeds back as a potential trigger for the same loop.

B. A workflow with more than five sequential steps, where later steps depend on the outputs of earlier steps.

C. A workflow that must be re-run manually if it produces an error, because automation failure returns control to the human operator.

D. A workflow in which the same tool (e.g., an LLM) is used at multiple steps for different purposes.

??? success "Show answer and feedback"

    **Correct Answer: A**

    ✅ **A is correct.** Recursive workflow structure means a workflow (or a component of it) calls itself — or an instance of the same process is applied to its own output. The scenario described — a loop that processes each item in a list, where processed outputs may feed back as inputs to the same loop — is a canonical recursive pattern. This structure poses specific challenges for the Workflow Decomposition Framework because the number of loop iterations may be indeterminate at design time, and the workflow specification must account for both the base case (list exhausted, no error) and the recursive case (item processed, next item triggered).

    ❌ **B is incorrect.** Sequential dependencies (later steps depending on earlier outputs) describe a directed acyclic workflow, not a recursive one. Sequencing is a universal property of multi-step workflows; recursion specifically involves a structure calling back to itself or applying the same process to its own output.

    ❌ **C is incorrect.** Manual re-run after failure describes a human-in-the-loop error recovery pattern, not recursion. The workflow does not call itself; a human initiates a new execution. Recursion requires the structure to self-reference within the same execution context.

    ❌ **D is incorrect.** Using the same tool at multiple steps is tool reuse, not recursive structure. The workflow steps remain sequential; there is no self-referential call pattern.

### Question 5

According to Wing (2006), computational thinking is "a fundamental skill for everyone, not just computer scientists." What is the most direct implication of this claim for a professional who does not intend to write code but will be a primary user and commissioner of automated workflows?

A. Non-technical professionals do not need computational thinking skills because they can rely on AI engineers to translate their requirements into technical specifications.

B. Non-technical professionals must learn to program in at least one language to participate meaningfully in automation design.

C. Non-technical professionals who can decompose their own workflows into precise, unambiguous specifications will produce dramatically better automation outcomes than those who delegate specification entirely to technical implementers.

D. Non-technical professionals should focus exclusively on the business outcome layer (what the workflow should achieve) and avoid engaging with the technical implementation layer.

??? success "Show answer and feedback"

    **Correct Answer: C**

    ✅ **C is correct.** Wing's claim implies that the cognitive skills underlying automation — decomposition, abstraction, pattern recognition — are valuable to anyone who interacts with computational systems, including those who commission rather than build them. In practice, the quality of an automated workflow is heavily determined by the quality of the specification provided to the implementer (human or AI). A professional who can decompose their own workflows precisely produces specifications that result in automations that actually match the intended process; one who cannot produces vague requirements that lead to mismatches, rework, and trust failures. The Workflow Audit Project in Module 1 is explicitly designed to develop this capability.

    ❌ **A is incorrect.** Delegating specification entirely to technical implementers systematically produces automations that do not match real workflows, because the practitioner possesses domain knowledge that the engineer lacks and cannot reliably infer. Wing's claim directly challenges the premise that non-technical users can simply "tell the engineer what they want" without engaging in the decomposition process themselves.

    ❌ **B is incorrect.** Wing explicitly argues that computational thinking is not equivalent to computer programming. The skills she identifies — decomposition, abstraction, pattern recognition, algorithmic thinking — can be exercised and applied without writing code. Requiring programming proficiency would contradict the paper's core argument.

    ❌ **D is incorrect.** Focusing exclusively on business outcomes while ignoring implementation logic produces specifications with insufficient precision. An outcome-only specification ("automate my invoice review process") leaves critical questions unanswered: what constitutes a valid invoice, what happens when a field is missing, what counts as a duplicate. Wing's framework implies that the professional should engage with the logical structure of the process — not its implementation code, but its decomposed specification.

## Next

- [The Workflow Audit](../workflow-audit.md), the main homework of Module 1, which applies this lesson to three workflows of your own
- [Lesson 5: Responsible AI](responsible-ai.md)
- [The Module 1 pathway](../overview.md), for what comes when

<p class="course-provenance" markdown>Arranged on 2026-12-23 from the Chapter 4 lesson, its reading guide and its quiz in the course wiki ([Module-1:-Foundational-Concepts](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Foundational-Concepts){target=_blank} and [Module-1.2-Addendum](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1.2-Addendum){target=_blank}). Spotted a problem? [Edit this page](https://github.com/unm-cs/aiaa-s27/edit/main/docs/modules/module-1/lessons/workflow-thinking.md){target=_blank}.</p>
