---
title: 'Lesson 5: Responsible AI'
description: 'Module 1 lesson on responsible AI: the four functions of the NIST AI Risk Management Framework, the five AI4People ethical principles, and the principle that a person or an organization is accountable for what an agent does; with a reading guide and five practice questions.'
type: Lesson
tags:
- module-1
- student-facing
- lesson
- responsible-ai
- nist-ai-rmf
- ai-ethics
module: 1
status: stable
generated:
  by: claude/fable-5-2
  at: '2026-12-23T00:00:00Z'
sources:
- id: wiki-v2-lesson
  resource: https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Foundational-Concepts
  title: 'AI Automation and Agents v2 wiki: Module-1:-Foundational-Concepts (the Chapter 5 lesson)'
  author: Michelle Yung; Carlos Lizárraga-Celaya
  last_modified: '2026-07-23T08:01:20-07:00'
- id: wiki-v2-addendum
  resource: https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1.2-Addendum
  title: 'AI Automation and Agents v2 wiki: Module-1.2-Addendum (Reading Guide 5 and the Chapter 5 quiz)'
  author: Carlos Lizárraga-Celaya
  last_modified: '2026-08-05T17:04:48-07:00'
---

# Lesson 5: Responsible AI

**You will:** be able to name the four functions of the NIST AI Risk Management Framework and the five AI4People principles, and say who is accountable for what an agent does.

**You need:** [Lesson 4](workflow-thinking.md).

!!! info "In CS 491 and CS 591"

    This lesson is reading. The questions under *Check your understanding* are ungraded practice for
    self-study. The graded Module 1 quiz is in Canvas: see Canvas for the assignment and its due date.

## The idea in one sentence

When an agent acts, a person or an organization is accountable for the action. So risk and oversight are design decisions, and you start making them with the first workflow you map.

## The lesson

Module 1 introduces responsible deployment not as a separate ethics unit, but as an integral part of the automation assessment framework. The high-stakes dimension of the two-dimensional assessment is itself a risk management instrument. The NIST AI Risk Management Framework (2023) and the AI4People ethical principles (Floridi et al., 2018) provide the formal governance vocabulary the course will use throughout.

### The NIST AI Risk Management Framework (2023)

The NIST AI RMF 1.0 identifies four core functions — Govern, Map, Measure, Manage — that organizations should enact across the AI system lifecycle. Module 1 introduces the Map function: identifying the context in which an AI system will operate, the risks it poses, and the stakeholders it affects. The Workflow Audit Project you complete in Module 1 is a foundational Map exercise: you identify three workflows, characterize their risk profiles, and document the consequences of automation errors.

!!! note "Foundational principle"

    'The AI did it' is never a complete ethical or legal answer. When an AI agent takes an action
    — sends an email, modifies a file, charges a payment, contacts a person — a human being
    or organization is accountable for that action. The agent is a tool; the designer, deployer, and
    operator of that tool bear the accountability. This principle will be reinforced in every module
    and constitutes the foundational ethical commitment of the course.

### The AI4People principles (Floridi et al., 2018)

Floridi et al.'s (2018) AI4People framework articulates five ethical principles for AI systems that
professional practitioners should be able to identify and apply: 

* beneficence (AI should benefit people), 
* non-maleficence (AI should not harm people), 
* autonomy (AI should preserve human agency), 
* justice (AI's benefits and risks should be equitably distributed), and 
* explicability (AI decisions should be intelligible to affected parties). 

These principles are not abstract values —
they translate directly into design decisions about oversight mechanisms, error handling,
permission scoping, and audit logging for production AI systems.

## Read and watch { #read-and-watch }

* National Institute of Standards and Technology. (2023). [Artificial Intelligence Risk Management Framework (AI RMF 1.0)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf){target=_blank}. NIST AI 100-1.
* Floridi, L., Cowls, J., Beltrametti, M., Chatila, R., Chazerand, P., Dignum, V., ... & Vayena, E. (2018). [AI4People—An ethical framework for a good AI society: Opportunities, risks, principles, and recommendations](https://link.springer.com/content/pdf/10.1007/s11023-018-9482-5.pdf){target=_blank}. Minds and machines, 28(4), 689-707.

## Reading guide { #reading-guide }

Work through the guiding questions as you read. They point at the ideas that the practice questions below, and the module quiz, ask about.

**Sources covered:**

- National Institute of Standards and Technology. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. NIST AI 100-1.
- Floridi, L., Cowls, J., Beltrametti, M., Chatila, R., et al. (2018). AI4People — An ethical framework for a good AI society: Opportunities, risks, principles, and recommendations. *Minds and Machines, 28*(4), 689–707.

**Chapter connection:** These two sources provide the formal governance vocabulary and ethical principles that frame every subsequent design decision in the course. The NIST AI RMF is a practice-oriented risk management tool; Floridi et al. is the philosophical foundation from which those practices derive. Read the NIST document by focusing on the four core functions (Govern, Map, Measure, Manage) and the Map function in detail; read Floridi et al. in full.

### Overview

The NIST AI Risk Management Framework (AI RMF 1.0) is the current U.S. federal standard for trustworthy AI system development and deployment. It defines four core organizational functions — Govern, Map, Measure, Manage — and seven trustworthy AI characteristics. The Map function, which this module's Workflow Audit Project directly enacts, involves identifying the context, risks, and affected stakeholders of an AI system before deployment.

Floridi et al.'s AI4People framework synthesizes ethical AI principles from major international policy documents into five actionable principles: beneficence, non-maleficence, autonomy, justice, and explicability. These are not aspirational values but design constraints that translate into specific architectural and governance decisions.

### Key Terms and Concepts

| Term | Working Definition |
|---|---|
| **AI RMF** | NIST Artificial Intelligence Risk Management Framework — a voluntary framework for managing AI-related risks across the system lifecycle |
| **Govern** | The NIST AI RMF function that establishes organizational policies, accountability structures, and culture for AI risk management |
| **Map** | The NIST AI RMF function that identifies the AI system's context, risks, stakeholders, and potential impacts before deployment |
| **Measure** | The NIST AI RMF function that analyzes and assesses identified risks using quantitative and qualitative methods |
| **Manage** | The NIST AI RMF function that implements risk treatment plans, monitors outcomes, and responds to emerging risks |
| **Trustworthy AI** | NIST's seven characteristics: accountable, explainable, interpretable, privacy-enhanced, reliable, safe, and fair |
| **Beneficence** | AI should benefit people and society (Floridi et al.) |
| **Non-maleficence** | AI should not harm people — "do not harm" as a design constraint (Floridi et al.) |
| **Autonomy** | AI should preserve and enhance human agency, not diminish it (Floridi et al.) |
| **Justice** | AI's benefits and risks should be equitably distributed across populations (Floridi et al.) |
| **Explicability** | AI decisions should be intelligible to affected parties — encompasses both interpretability and accountability (Floridi et al.) |
| **Human-in-the-loop** | A design pattern in which a human reviews or approves an agent's proposed action before it is executed |
| **Accountability** | The organizational and legal responsibility for an AI system's actions and outcomes |

### Guiding Questions

#### Section A — NIST AI RMF 1.0 (2023)

1. The NIST AI RMF distinguishes between four core functions: Govern, Map, Measure, Manage. These are presented as complementary and iterative, not sequential stages. What does this non-sequential structure imply about how organizations should integrate AI risk management into existing workflows?

2. The Map function requires practitioners to identify "the context in which an AI system will operate, the risks it poses, and the stakeholders it affects." How does the Module 1 Workflow Audit Project enact the Map function? Be specific about which workflow audit fields correspond to Map activities.

3. The NIST AI RMF lists seven characteristics of trustworthy AI. Select three of these characteristics and explain how each translates into a specific design decision for an automated workflow (e.g., what would "reliable" require of a workflow that sends invoices to vendors?).

4. The framework is described as voluntary for most organizations. What are the practical incentives for organizations to adopt a voluntary standard, and what are the risks of non-adoption specifically in the context of deploying AI agents in business processes?

5. The NIST AI RMF was released in January 2023. Given the pace of AI development, what specific aspects of the framework do you anticipate will require the most significant revision in the next five years?

#### Section B — Floridi et al. (2018): AI4People

6. Floridi et al. synthesize five ethical principles for AI. Identify the specific policy documents and ethical traditions they draw on for each principle. Why is grounding the principles in existing ethical frameworks — rather than treating AI ethics as entirely novel — methodologically significant?

7. The principle of non-maleficence ("do not harm") is relatively straightforward in human ethics but is complicated in AI systems by the problem of distributed causality. Explain this complication: if an AI agent makes an error that harms a user, what is the distribution of moral responsibility among the developer, the deploying organization, and the AI system itself?

8. The principle of autonomy in AI4People refers to preserving human autonomy — not the autonomy of the AI system. How does this distinguish AI4People's use of "autonomy" from Wooldridge and Jennings' use of the same term? Why might this terminological overlap cause confusion in professional practice?

9. Floridi et al. argue that explicability — the capacity for AI decisions to be explained to affected parties — is a "meta-principle" that enables the other four principles. Why? What specifically becomes impossible if an AI system's decisions cannot be explained?

10. The paper was published in 2018. The AI4People project involved consultation across civil society, industry, and government. Evaluate the principle of justice as defined by Floridi et al. in light of AI developments since 2018 (e.g., large language models, automated hiring tools, predictive policing). Has the principle proven durable? What would need to be added?

### Critical Thinking Prompts

- The course's foundational ethical principle is: "The AI did it is never a complete ethical or legal answer." Map this principle onto Floridi et al.'s five principles. Which principle most directly grounds this claim? Which of the NIST AI RMF's four functions most directly implements it?

- In the two-dimensional automation assessment introduced in [Lesson 4](workflow-thinking.md), Dimension 2 (consequence severity) functions as a risk management instrument. How does this dimension operationalize the principle of non-maleficence? Is it sufficient as an ethical instrument, or does it require supplementation by the other four AI4People principles?

## Check your understanding { #check-your-understanding }

Five practice questions on this lesson's readings: NIST AI RMF 1.0 (2023) and Floridi et al. (2018). For each one, commit to an answer, then open *Show answer and feedback*. Feedback is given for every option, so you can see why a wrong answer is wrong.

### Question 1

The NIST AI Risk Management Framework defines four core functions: Govern, Map, Measure, Manage. Which function does the Module 1 Workflow Audit Project most directly enact, and why?

A. Govern — because producing the Workflow Audit requires students to establish their personal accountability framework for AI use.

B. Measure — because the Workflow Audit's scores measure how the automated workflows perform once they are running.

C. Map — because the Workflow Audit identifies the context, risk profiles, and stakeholder impacts of specific AI-candidate workflows before any deployment decision is made.

D. Manage — because completing the Workflow Audit is itself a management action that controls which workflows are considered for automation.

??? success "Show answer and feedback"

    **Correct Answer: C**

    ✅ **C is correct.** The NIST AI RMF defines the Map function as identifying the context in which an AI system will operate, the risks it poses, and the stakeholders it affects — prior to deployment. The Workflow Audit Project does precisely this: students identify three real workflows, characterize their properties (rule-based specification, consequence severity, affected parties), and document the potential consequences of automation errors. This is a foundational Map exercise: establishing situational awareness about the risk landscape before any tool is selected or automation is built. The Measure and Manage functions follow from Map, but they presuppose it.

    ❌ **A is incorrect.** The Govern function in the NIST AI RMF refers to organizational-level policies, accountability structures, and culture-setting activities — it is an enterprise governance function, not an individual student activity. While personal accountability is a course value, the Workflow Audit does not constitute governance in the NIST sense.

    ❌ **B is incorrect.** Its premise is wrong: the Audit scores candidate workflows before anything is automated, so there is no running system whose performance could be measured. Its two scores record properties of each workflow — how rule-based it is and how severe its errors would be — and that is identifying context and risk, which is Map. In the AI RMF, Measure "uses knowledge relevant to AI risks identified in the MAP function" to analyze, assess, benchmark and monitor those risks, including by testing AI systems before deployment and regularly while in operation.

    ❌ **D is incorrect.** The Manage function involves implementing risk treatment plans and monitoring outcomes for deployed AI systems. The Workflow Audit occurs at the pre-deployment stage — no AI system has been deployed yet at this point. Managing implies an ongoing operational relationship with a deployed system, which is not what the Workflow Audit represents.

### Question 2

Floridi et al.'s (2018) AI4People framework presents explicability as a "meta-principle" that enables the other four ethical principles. Which of the following best explains this claim?

A. Explicability is more important than the other four principles and should be prioritized when they conflict.

B. Without the ability to understand why an AI system produced a given output, it is impossible to assess whether the system is beneficial, non-harmful, autonomy-preserving, or just — making explicability a prerequisite for evaluating all other principles.

C. Explicability is a legal requirement in most jurisdictions that governs AI deployment, making it the foundational compliance concern from which other requirements follow.

D. Explicability is the principle most requested by end users of AI systems, so satisfying it first increases user acceptance of AI and thereby enables the other principles to be implemented.

??? success "Show answer and feedback"

    **Correct Answer: B**

    ✅ **B is correct.** Floridi et al. argue that explicability functions as a meta-principle because it is an enabling condition for evaluating all other principles. If you cannot understand why an AI system made a decision, you cannot determine whether that decision was beneficial (beneficence), whether it caused harm (non-maleficence), whether it preserved human choice (autonomy), or whether its effects were equitably distributed (justice). Explicability is not more ethically important than the others — it is epistemically prior: you must be able to understand a system's behavior before you can evaluate it against any ethical criterion.

    ❌ **A is incorrect.** Floridi et al. do not establish a priority ranking among the five principles in general. Describing explicability as a "meta-principle" does not mean it overrides others in cases of conflict — it means it enables evaluation of the others. The paper treats the five principles as complementary, not hierarchical.

    ❌ **C is incorrect.** Floridi et al.'s argument for explicability as a meta-principle is philosophical and ethical, not legal. While the EU AI Act and GDPR include explainability requirements, the AI4People paper's argument does not rest on regulatory precedent — it rests on the epistemic claim that evaluation requires understanding.

    ❌ **D is incorrect.** User acceptance and demand are empirical facts about stakeholder preferences, not the basis for Floridi et al.'s philosophical claim. The meta-principle argument is epistemological — about what is necessary to know whether a system is ethical — not sociological — about what users want.

### Question 3

An AI agent is deployed to process loan applications and automatically rejects applications from applicants whose addresses fall in specific postal codes. The system was not deliberately designed to discriminate by geography, but the historical training data reflects discriminatory lending patterns. Which Floridi et al. principle is most directly violated, and what is the most appropriate design response?

A. Non-maleficence is violated. The appropriate response is to shut down the system immediately until the training data is replaced.

B. Justice is violated, because the benefits (access to credit) and risks (rejection) are being distributed in a way that reflects and reinforces historical inequity. The appropriate design response includes auditing training data for discriminatory patterns, implementing post-hoc fairness metrics, and establishing human review for boundary cases.

C. Autonomy is violated, because applicants cannot appeal the automated decision or choose a human reviewer.

D. Beneficence is violated, because the system is not producing net benefit to society. The appropriate response is to add a human loan officer to review all decisions.

??? success "Show answer and feedback"

    **Correct Answer: B**

    ✅ **B is correct.** The scenario describes a classic algorithmic fairness violation — historically biased training data producing disparate impact by geography (which often correlates with race or ethnicity). This most directly implicates the justice principle: the system distributes a significant benefit (credit access) and risk (rejection) in a pattern that reflects historical inequity rather than creditworthiness. The appropriate response is multi-layered: retrospective data audit, fairness metrics applied at evaluation time (e.g., disparate impact testing), explainability tools to surface which features drive rejections, and human-in-the-loop review for cases near the decision boundary. This response also engages non-maleficence (reducing harm) and explicability (understanding what drives decisions), illustrating the principles' interconnection.

    ❌ **A is incorrect** as the best answer, though non-maleficence is also implicated. Non-maleficence — AI should not harm people — is violated when discriminatory rejections harm applicants. However, immediate shutdown is not the only available response, and the scenario most precisely fits the justice principle because the harm is distributional: it systematically disadvantages specific populations, not just individual applicants. The justice principle is the more precisely targeted diagnosis.

    ❌ **C is incorrect** as the primary violation, though autonomy may also be implicated. Autonomy is most relevant when AI systems constrain human choice or agency. The absence of an appeals process is an autonomy concern, but the primary harm in the scenario is distributional — systematic group-level disadvantage — which is the domain of justice.

    ❌ **D is incorrect** as the primary violation, though beneficence is relevant. Adding a human reviewer is a plausible partial mitigation, but it does not address the systemic data problem, and it may simply move the discriminatory pattern to human decision-making rather than eliminating it. The diagnosis of "beneficence violation" and the remedy of "add a human" are both underpowered for the distributional injustice the scenario describes.

### Question 4

The course establishes the following foundational principle: "The AI did it is never a complete ethical or legal answer." Which of the following scenarios most precisely illustrates the professional accountability implication of this principle?

A. An AI agent autonomously sends a legally binding contract amendment to a client without human review. When the amendment contains an error that causes financial loss, the deploying organization bears accountability for the agent's action.

B. An AI model produces an incorrect medical diagnosis that a physician relies on without verification. The AI developer is solely responsible for the medical error.

C. An AI writing tool generates a plagiarized passage that a student submits as their own work. The AI provider is responsible for the academic integrity violation.

D. An AI agent recommends a suboptimal investment strategy. Because the recommendation was clearly labeled as AI-generated, the organization bears no liability.

??? success "Show answer and feedback"

    **Correct Answer: A**

    ✅ **A is correct.** This scenario precisely illustrates the accountability principle: an agent took an autonomous action with real-world legal and financial consequences, and the deploying organization — which chose to deploy an agent with permission to send binding documents without human review — bears accountability for the result. The agent is a tool; the design decision to give it that permission scope, without a human approval gate, is a decision made by humans who are accountable for its consequences. This directly instantiates the principle: "The agent is a tool; the designer, deployer, and operator bear the accountability."

    ❌ **B is incorrect** as the best illustration. Physician reliance on an AI diagnostic tool is a shared accountability situation: the AI developer bears responsibility for the accuracy and disclosed limitations of the tool; the physician bears professional responsibility for the clinical decision, which includes verifying AI recommendations. Describing the AI developer as "solely responsible" misrepresents the distributed accountability structure the course principle addresses.

    ❌ **C is incorrect.** The student who submits plagiarized work bears primary accountability for the academic integrity violation, regardless of how the text was generated. The AI provider may bear some responsibility for generating the content without appropriate safeguards, but the course principle most precisely applies to organizations deploying agents with action authority — not to AI tool providers whose tools are misused by users.

    ❌ **D is incorrect.** Labeling a recommendation as "AI-generated" reduces — but does not eliminate — organizational liability. Disclosure is a necessary component of explainability (Floridi et al.) and transparency, but it does not transfer full responsibility to the user. Organizations that deploy AI recommendation systems in financial contexts remain subject to fiduciary and regulatory obligations regardless of disclosure labels.

### Question 5

The NIST AI RMF identifies seven characteristics of trustworthy AI. A team is deploying an automated workflow that generates and sends personalized outreach emails to prospective clients. Which combination of trustworthy AI characteristics is most critical to address in this deployment, and why?

A. Reliable and Explainable — because the emails must be sent consistently without downtime and the system must be able to explain why each email was generated.

B. Accountable, Privacy-Enhanced, and Fair — because the system makes autonomous decisions about which individuals to contact (raising fairness concerns), handles personal contact data (raising privacy concerns), and takes real-world actions on behalf of the organization (requiring clear accountability for those communications).

C. Safe and Interpretable — because automated email sending could cause system crashes and the email content must be readable by recipients.

D. Secure and Reliable — because the email delivery infrastructure must be protected from unauthorized access and must operate without failure.

??? success "Show answer and feedback"

    **Correct Answer: B**

    ✅ **B is correct.** An automated outreach system raises a specific and interrelated set of trustworthy AI concerns. Fairness: if the system selects which individuals to contact based on ML-driven scoring, the selection algorithm may reflect demographic biases that systematically exclude or over-target specific populations. Privacy: the system processes personal contact information — in many jurisdictions this triggers GDPR, CCPA, or similar data protection obligations. Accountability: every email sent by the agent is an organizational communication — if the content is misleading, incorrect, or inappropriate, the organization is accountable for it, not the AI. These three characteristics are most directly implicated by this specific deployment profile.

    ❌ **A is incorrect** as the best answer. Reliability (uptime) and explainability are both relevant in any AI deployment, but they are not the most precisely critical characteristics for this scenario. Explainability in the NIST sense goes beyond being able to generate email content — it includes accounting for why specific recipients were selected and why specific messages were composed, which connects to the fairness and accountability concerns in option B.

    ❌ **C is incorrect.** "Safe" in the NIST AI RMF refers to preventing unintended harm to people, not to system crashes — though reliability concerns overlap. "Interpretable" in NIST refers to the ability to understand how a model arrived at its outputs, not simply to whether the email text is readable. More importantly, this pair does not address the most salient concerns raised by autonomous outreach: privacy and fairness.

    ❌ **D is incorrect** as the best answer. Security (protecting the system from unauthorized access) and reliability (consistent operation) are baseline infrastructure concerns for all deployed systems, not characteristics that are specifically elevated by the autonomous outreach use case. The characteristics that are specifically heightened by this application — personal data handling, autonomous contact decisions, organizational accountability for communications — are privacy, fairness, and accountability.

## Next

- [The Workflow Audit](../workflow-audit.md), where the consequence-severity score is this lesson put to work
- [The Module 1 pathway](../overview.md), for what comes when

<p class="course-provenance" markdown>Arranged on 2026-12-23 from the Chapter 5 lesson, its reading guide and its quiz in the course wiki ([Module-1:-Foundational-Concepts](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Foundational-Concepts){target=_blank} and [Module-1.2-Addendum](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1.2-Addendum){target=_blank}). Spotted a problem? [Edit this page](https://github.com/unm-cs/aiaa-s27/edit/main/docs/modules/module-1/lessons/responsible-ai.md){target=_blank}.</p>
