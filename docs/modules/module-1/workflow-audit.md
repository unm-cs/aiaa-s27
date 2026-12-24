---
title: "The Workflow Audit"
description: "The main homework of Module 1: identify three repetitive workflows from your own work or studies, map each with the Workflow Mapping Template, score them for rule-based specification and consequence severity, and choose an automation paradigm for the top one; with the rubric and discussion post."
type: Activity
tags: [module-1, student-facing, activities, workflow-audit, automation-paradigms, automation-assessment]
module: 1
status: stable
generated:
  by: "claude/fable-5-2"
  at: "2026-12-23T00:00:00Z"
sources:
  - id: wiki-v2-activities
    resource: "https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Activities"
    title: "AI Automation and Agents v2 wiki: Module-1:-Activities (the Workflow Audit project and the peer discussion)"
    author: "Michele Cosi; Michelle Yung; Carlos Lizárraga-Celaya"
    last_modified: "2026-07-22T16:42:32-07:00"
---

# The Workflow Audit

**You will:** have three workflows from your own practice, each mapped,
scored and ranked, and a justified choice of automation paradigm for the one
that ranks highest. This covers Module 1 objectives 5 and 6.

**You need:** [Lesson 2](lessons/the-automation-ecosystem.md), for the three
paradigms, and [Lesson 4](lessons/workflow-thinking.md), for the workflow
decomposition framework and the two assessment dimensions.
[Lesson 5](lessons/responsible-ai.md) explains why the consequence-severity
score matters.

!!! info "In CS 491 and CS 591"

    The Workflow Audit is homework, and it is the main homework of Module 1.
    Commit it to your course GitHub repository and turn it in through its
    Canvas assignment. The Canvas copy is the graded one. For every
    assignment and its due date, including the discussion post and peer
    reply, see Canvas.

The three workflows you document here become the anchor for every subsequent module — you will return to them when building automations in Modules 2–5. The specificity of what you produce here directly determines how useful those later projects will be.

The audit runs as a pipeline: each mapped workflow is scored on two dimensions, and its automation potential is the rule-based score divided by (consequence severity + 1).

```mermaid
flowchart LR
    W["Candidate workflows"] --> M["Workflow map"]
    M --> R["Rule-based score"]
    M --> C["Consequence severity"]
    R --> P["Automation potential"]
    C --> P
    P -- highest score --> T["Top-ranked workflow"]
    T --> D["Paradigm choice"]
    T --> N["Module 2 build"]
```

## Step 1: Identify three workflows

Identify three repetitive, multi-step processes from your own professional or academic practice. Explain each workflow in one or two sentences.

Guidance on choosing workflows:

- Choose workflows you currently do at least once per week - the higher the frequency, the higher the automation ROI potential, and the more data you will have for the time estimate.
- Choose workflows that cross at least two tools or systems - a process that stays entirely within one application is unlikely to benefit from agent automation.
- Choose at least one workflow from each of two different domains: one professional workflow (work or research) and one administrative or coordination workflow.

!!! example "Example"

    "I review incoming vendor invoices received by email, extracts key fields (vendor name, invoice amount, due date), cross-references a shared spreadsheet to check for duplicate payments, and forwards approved invoices to the accounting team with a summary note."

**The Workflow Mapping Template: required fields for each workflow**

| Field | Specification Requirement |
| --- | --- |
| **Trigger** | What event initiates the workflow? Must be specific and external: an email arriving with a particular subject line or sender, a calendar event at a specific recurrence, a file appearing in a designated folder, or a recurring time. 'Someone sends me a request' is not a trigger. |
| **Sequential Steps** | Minimum four steps. Each step must specify: (a) the specific tool or system touched (email client, CRM, spreadsheet software, file system — not 'the computer'); (b) the input format and output format at that step; and (c) whether any judgment is exercised at that step or whether it is fully mechanical. |
| **Conditional Branches** | At least one 'if X, then Y; else Z' decision point in at least two of your three workflows. The condition must be statable as a rule: 'if the invoice amount exceeds $5,000, route to VP approval; else forward to accounts payable directly.' |
| **Output** | The final deliverable or state change that signals the workflow is complete. Must be specific: 'a PDF report emailed to three recipients' not 'a report.' |
| **Time Estimate** | How many minutes or hours this workflow currently takes per week, and how you derived that estimate (measurement, best estimate, or calculation). This becomes the ROI baseline for the automation assessment. |

## Step 2: Map each workflow

Fill out the Workflow Mapping Template for each of the three workflows you identified in Step 1. Apply all five required fields to each workflow.

The minimum level of specificity is: another person who has never done your job could follow your
workflow map as a procedure and produce the same output without asking you a single clarifying
question. If a step says 'check the spreadsheet,' it is underspecified. 'Open the shared Google Sheet
at [URL], filter column C for entries where Status = Pending, and copy the matching rows to a new tab
labeled [current date]' is correctly specified.

!!! warning "Common mistake — read before submitting"

    The most common failure in this step is confusing a category of activity with a workflow. 'I respond to customer emails' is a category. 'Every morning at 9 AM, I open the shared support inbox, read each unread message, classify it as billing, technical, or general, and forward it to the appropriate team alias - a process taking approximately 20 minutes with no ambiguous cases more than once per week' is a workflow. If your workflow map would require fewer than four steps to complete, you have described a task, not a workflow. Choose a larger process.

## Step 3: Score each workflow on two dimensions

For each of your three mapped workflows, complete the two-dimensional automation potential
assessment using the scoring framework below. This framework operationalizes the 'blast radius'
analysis introduced in the Automation Landscape Overview reading.

| Dimension | Score 5 (High) | Score 1 (Low) |
| --- | --- | --- |
| **Rule-Based Specification Score (1–5)** | Every step can be specified in advance as a complete rule — no human judgment is required at any decision point. The conditional branches are fully enumerable. | At least one step requires genuine human expertise, ethical judgment, or contextual knowledge that cannot be pre-specified as a rule. |
| **Consequence Severity Score (1–5)** | An automation error would have irreversible, significant financial, legal, or reputational consequences. Error blast radius is wide and recovery is costly. | An automation error is easily detected, immediately reversible, and has no external impact. Error blast radius is narrow and recovery is trivial. |
| **Automation Potential Score** | Calculated: Rule-Based Score ÷ (Consequence Severity + 1). This formula penalizes high-consequence workflows even when they are technically rule-based. | Lower scores indicate poorer automation candidates, either because the workflow requires judgment or because errors are high-stakes. |

For each workflow, write a minimum 100-word justification explaining your rule-based and
consequence severity scores. The justification must use at minimum four of the following course-
specific terms: rule-based, high-stakes, reversibility, trigger, blast radius, automation potential,
conditional branch, orchestration. Vague justifications - 'This workflow has medium automation
potential because some steps require judgment' - do not meet the standard. Specific justifications -
'Step 3 (cross-referencing the duplicate payment spreadsheet) is fully rule-based because the duplicate
detection criterion is binary: invoice number appears more than once in column A, yes or no. The
consequence severity is 4 because an undetected duplicate payment is a financial error with external
vendor impact that requires manual reversal and notification - reversibility exists but is costly.' - meet the standard.

After completing scores for all three workflows: Identify the lowest-scoring workflow and write one sentence explaining why it is a poor automation candidate - what specific property of the workflow produces the low score?

## Step 4: Choose a paradigm for your top-ranked workflow

Write a 200-word reflection on your top-ranked workflow from Step 3 - the workflow with the highest
automation potential score. Address the following question:

!!! question "Question"

    For this workflow, which automation paradigm - no-code, low-code, or code-first - is most likely appropriate, and why? Reference at least two specific trade-off criteria from the comparison table in [Lesson 2](lessons/the-automation-ecosystem.md#three-automation-paradigms) and name one specific tool as your recommended implementation platform.

!!! tip "Hint"

    The most common error in this step is selecting a paradigm based on general preference rather than the specific properties of the workflow. 'I would choose no-code because it is easier' is not a justified paradigm selection. 'I would choose no-code (specifically n8n Community Edition) because: (1) the workflow requires no custom logic beyond conditional routing, which n8n's visual node editor handles without Python; and (2) the data involved is internal-only with no third-party API authentication requirements, so data governance risk is low - the primary data governance concern for no-code (routing data through vendor servers) does not apply to a self-hosted n8n deployment' is a justified selection.

## Check it is complete

Before you turn the audit in, check that it has all of these:

- three workflows, each explained in one or two sentences (Step 1);
- a map for each workflow with all five required fields, which is fifteen fields in all (Step 2);
- two scores and an automation potential score for each workflow, a justification of at least 100 words for each, and one sentence on the lowest-scoring workflow (Step 3);
- a 200-word reflection on the paradigm for your top-ranked workflow, naming one tool (Step 4).

## The rubric { #rubric }

The rubric describes what a strong Workflow Audit looks like. How the homework is graded in CS 491 and CS 591 is posted with its Canvas assignment.

| Criterion | 4 — Distinguished | 3 — Proficient | 2 — Developing |
| --- | --- | --- | --- |
| Completeness (all required fields present for all 3 workflows) | All 15 fields complete with required specificity; all conditional branches identified | All 15 fields present; 1–2 missing conditional branches or incomplete time estimates | 1–2 fields missing or unacceptably vague ('uses email') across all workflows |
| Accuracy and Specificity of Workflow Mapping | Each step specifies tool/system, input format, output format, and judgment indicator; workflows are from genuine practice and non-hypothetical | Steps specify tools but omit input/output format for 2–3 steps; one workflow may be partially generic | Steps name categories rather than specific tools; workflows appear hypothetical or generic |
| Assessment Matrix Reasoning (Step 3) | Scores justified with ≥100 words each using ≥4 course terms; scoring formula applied correctly; lowest-ranked candidate identification persuasive | Justifications present but ≤80 words or missing ≥2 course terms; formula correct | Justifications vague or circular; formula misapplied; no lowest-candidate identification |
| Paradigm Selection Reflection (Step 4) | 200-word reflection cites ≥2 diagram criteria by name; paradigm selection follows from workflow properties; one specific tool named with justification | Reflection present; ≥150 words; 1 criterion cited; tool named without justification | Reflection &lt;100 words; no diagram criteria cited; paradigm selection unsupported |

## Discussion post and peer reply { #discussion }

### The discussion post

Describe one workflow from your Workflow Audit that surprised you - either because it turned out to
be a better automation candidate than you expected, or a worse one. What specifically made the
difference? **Reference at least one course concept from Module 1** in your post (e.g., rule-based
specification, consequence severity, automation paradigm, agent loop, blast radius).

Reply to at least one classmate's post by asking a clarifying question or offering an alternative
assessment of their workflow's automation potential.

**Requirements.** Initial post: 100–150 words. Name the workflow. State whether it was a better or worse candidate than
expected. Identify the specific property (rule-based score, consequence severity, or a particular step's
judgment requirement) that drove the surprise.

### The peer reply

Peer reply: 50–80 words. Either ask one specific clarifying question about your classmate's
assessment ('You scored the consequence severity at 3 - what specific reversal mechanism did you
assume that brought the score down from 5?') or offer an alternative assessment citing the course
framework.

!!! note "What a substantive reply looks like"

    A substantive peer reply names your classmate's specific workflow and references their scores — not just general agreement.

## Turn it in

Commit the audit to your course GitHub repository, then turn it in through its
Canvas assignment, which says what form to turn it in and when. Include your
AI-use note.
[How this course works](../../start-here/how-this-course-works.md#homework)
explains the two steps and the note. See Canvas for the discussion post and
the peer reply.

## Next

- [Module 2](../module-2/overview.md) moves from mapping workflows to building agents: you build a tool-using agent in LangChain, and its main homework asks you to add a tool that could support a workflow from your own work. Your top-ranked workflow from this audit is the natural candidate, so finish the audit before you start.
- [The Module 1 pathway](overview.md), for what comes when

<p class="course-provenance" markdown>Arranged on 2026-12-23 from the Workflow Audit project and the peer discussion of the course wiki's [Module-1:-Activities](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Activities){target=_blank} page. Spotted a problem? [Edit this page](https://github.com/unm-cs/aiaa-s27/edit/main/docs/modules/module-1/workflow-audit.md){target=_blank}.</p>
