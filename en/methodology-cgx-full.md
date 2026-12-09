---
version: "2.0"
---

# Cognitive Experience (CgX)


## Overview

**Cognitive Experience (CgX)** is a cross-domain discipline with a framework for assessing and designing how products, services, learning environments, and workplaces affect understanding, cognitive cost, and human agency throughout a task.

CgX addresses situations in which visible success and cognitive outcomes can diverge. A fast, convenient system can leave the person with a weak working model. Automation can improve immediate performance while making subsequent verification more costly. AI can supply a good answer while gradually displacing the ability to formulate a decision criterion independently. CgX therefore assesses the first interaction and the resulting action within **the full cognitive episode and the trajectory of capability over time**.

Three questions guide the analysis.

1. **What did the person understand, and what working model can they use and revise?**
2. **What cognitive cost did the full cycle require?**
3. **Were decision ownership, verifiability, and human agency preserved?**

These questions determine what to study, which distinctions to preserve, what signals to observe, when longitudinal testing is needed, and where to intervene. Their answers remain separate in the analysis.

---

# 1. Why CgX is needed

## 1.1. Cognitive methods already exist across fields

User experience (UX), human–computer interaction (HCI), learning sciences, human factors, cognitive ergonomics, service design, and human–AI interaction research already address attention, memory, workload, mental models, trust, errors, and knowledge transfer.

Their cognitive criteria are distributed across professions and linked to different units of analysis. They rarely come together in a single design question spanning the whole cycle.

A product can be easy to use, a course engaging, a process quick, and an AI system accurate. Assessing cognitive experience also requires asking:

- What working model did the person construct?
- Do they understand the grounds for the result?
- Can they check and challenge a recommendation?
- What does it cost to recover context after an interruption?
- Can the working model survive a handoff?
- Does the person retain ownership of the decision criterion?
- Does external support improve current performance alone, or does it also develop future capability?

CgX provides a common cognitive layer that follows these questions **together and over time**.

## 1.2. Why the first contact is insufficient

In many contemporary systems, cognitive cost **moves to another part of the process**.

```text
fast entry
→ easy initial result
→ hidden grounds
→ costly verification
→ costly reentry
→ dependence on external support
```

The first step can appear successful while later steps reveal delayed costs. A person must reconstruct context, verify a plausible answer, recover a decision criterion, or depend entirely on a tool that once accelerated the work.

CgX therefore starts from this principle:

> **Ease of first contact and the cognitive traversability of the full cycle are separate qualities.**

## 1.3. The role of external supports in cognitive experience

Documents, models, interfaces, automation, AI and information-intellectual systems (IIS) can reduce the cost of searching and carrying out operations. People can direct the attention they free up toward understanding the conditions, choosing a solution and checking it.

Four questions help assess how work is distributed between a person and an external support.

> **Which action became easier? What working model did the support help the person build? What can the person now check independently? How does that capability change with repeated use?**

For example, receiving a ready-made answer cuts search time. Whether users can explain the grounds for the answer and notice when conditions change requires a separate check.

---

# 2. Subject and scope of the discipline

## 2.1. The subject of CgX

**CgX studies cognitive quality over time in the relation among human cognitive agent, task, environment, and external support.**

The definition identifies four necessary elements:

- **Human cognitive agent.** A person or group who understands, chooses, and bears responsibility.
- **Task.** What requires a working model and an action.
- **Environment.** Representations, interfaces, processes, rules, constraints, and context in which work takes place.
- **External support.** Documents, tools, other people, automation, AI, IIS, and other means of distributing cognitive work.

The time dimension matters. The same tool can improve immediate performance while making it harder to return to a task or to work independently later. CgX therefore examines both the interaction itself and **how capability changes**.

## 2.2. CgX as a cross-domain discipline

CgX usually adds a layer of competence to an existing role.

| Setting | Roles | CgX contribution |
|---|---|---|
| Digital product | UX designer, researcher, product manager | Analysis of the working model, reentry, verifiability, and decision ownership |
| Education | Curriculum specialist, instructional designer | Distinguishing completion, understanding, transfer, and dependence on support |
| Service and organizational settings | Service designer, human-factors specialist, process architect | Analysis of context handoff, coordination tax, and decision recoverability |
| AI- and IIS-mediated work | Product designer, HCI researcher, workflow architect | Analysis of how functions are distributed between people and external intelligent systems |

If the cost of cognitive error, system scale, or risk of dependence is high, CgX can become a specialization, an audit function, or the responsibility of a designated lead. The need follows from the maturity and criticality of the setting.

## 2.3. Three levels of formalization

CgX can be applied at three levels:

1. **CgX framework.** The general disciplinary model, including the subject, unit of analysis, critical distinctions, families of diagnostic signals, and rules of interpretation.
2. **CgX layer.** Adaptation of that model within an existing professional practice.
3. **CgX specialist role.** A distinct role where cognitive risk calls for dedicated responsibility and longitudinal observation.

The discipline provides a common language for investigating and assessing the experience a system creates, its causes, and the properties that should change. Detailed design methods and general theories of thinking have their own scope.

---

# 3. What CgX enables

The discipline needs enough specificity to support decisions about a defined set of problems.

CgX enables a practitioner to:

1. Determine whether an observed problem concerns cognitive experience.
2. Set the boundary of a full cognitive episode.
3. Identify where quality is impaired: the working model, total cognitive cost, decision ownership, or agency.
4. Identify which critical distinction must be preserved for the case.
5. Choose sufficient families of observational signals for a pilot test.
6. Decide whether immediate performance is enough to measure or whether to include reentry and long-term transfer.
7. Determine whether external support improves current performance, future capability, or both.
8. Set the depth of a CgX audit in proportion to risk.
9. Identify the field of the next intervention: environment and process design, cognitive ergonomics and measurement, domain modeling, information architecture, or formal representation modeling.
10. Test after the change whether cognitive quality improved.

**The discipline frames the research or audit, interprets its findings, and identifies the appropriate area for intervention.** Each area supplies its own methods for correcting the finding.

---

# 4. Unit of analysis: the full cognitive episode

## 4.1. Definition

A **full cognitive episode** is the route through which a person or distributed cognitive system enters a task, reconstructs context, builds a working model, makes or maintains a decision, acts, verifies the outcome, leaves a usable trace, and preserves the possibility of later recovery or handoff.

```mermaid
flowchart LR
    A["Entry / signal"] --> B["Context reconstruction"]
    B --> C["Working model"]
    C --> D["Choice / decision"]
    D --> E["Action"]
    E --> F["Verification"]
    F --> G["Preserved trace / handoff"]
    G --> H["Reentry / transfer"]
```

Stages can repeat, branch, and nest within one another. The diagram identifies the elements that must remain in the analysis when the object is cognitive experience across a task.

## 4.2. Four scales of analysis

CgX distinguishes four scales:

1. **Local operation.** A particular step or interaction.
2. **Cognitive episode.** The full cycle around a consequential task.
3. **Chain of episodes.** Repetition, continuation, handoff, or return to work.
4. **Capability trajectory.** Change in future cost, ownership, and independently reproducible capability.

The distinction lets analysts establish whether a good local result extends to the cognitive quality of the system as a whole.

## 4.3. Distributed cognitive arrangements

Cognitive work can be distributed across:

- The person.
- Other participants.
- Documents and models.
- Interfaces and storage systems.
- Procedures and operating rules.
- Automation.
- AI.
- IIS.

CgX examines **how functions are distributed**. It asks where the grounds are kept, who can recover the model, who sets the decision criterion, where control resides, and what happens when part of the external arrangement becomes unavailable.

A technical component can perform substantial intellectual work while human agency remains a separate property of participation and control. Overall productivity measures one aspect of distributed system quality.

---

# 5. A minimal domain model for CgX

A minimal model is enough to recover an episode and diagnose it. The model specifies the elements that are needed for an introductory application of the discipline.

## 5.1. Main entities

- **Agent or participant.** The bearer of understanding, choice, and responsibility.
- **Task.** The object of cognitive work.
- **Information representations.** Texts, screens, data, visualizations, messages, and other ways to access the task state.
- **Working model.** A coherent representation sufficient for understanding causes and constraints and making a choice.
- **External support.** A means of storing, transforming, or providing part of the cognitive structure needed for work.
- **Decision.** A choice grounded in criteria and a model.
- **Action and result.** A change in the state of the task or environment.
- **Verification.** A procedure for assessing the suitability of the result and its grounds.
- **Preserved trace.** An artifact through which the process and state of work can be recovered.
- **Cognitive episode.** The full task cycle.
- **Chain of episodes.** Repetition and handoff.
- **Capability trajectory.** Change in future capability and dependence.

## 5.2. States relevant to diagnosis

CgX generally distinguishes a small set of states:

- The working model is sufficient, insufficient, or of unknown adequacy.
- Confidence is calibrated or misaligned with the actual model.
- The participant owns the decision or formally approved it without ownership.
- The support expands, compensates for, or erodes capability, or its direction remains unknown.
- The episode can be recovered or requires substantial reconstruction.
- Transfer has been demonstrated or remains unconfirmed.

## 5.3. Key events

Events that change the state of cognitive work are especially informative:

- Task entry.
- Interruption.
- Receipt of an external recommendation.
- Choice.
- Verification.
- Context handoff.
- Reentry.
- Withdrawal of part of the external support.
- Transfer of the model to a new case.

These entities, states, and events help identify **what changed in a cognitive episode and why it matters for the next decision**.

---

# 6. How cognitive quality arises: four mechanisms

People build a working model from available cues. Time and effort are distributed across the episode. External support changes which operations are performed and who owns the decision. Repeated episodes change the ability to handle a subsequent task. CgX uses these four mechanisms to examine understanding, total cognitive cost, and the preservation of agency (§7). The applied analysis draws on the mechanisms of thinking and adaptation described in THM and ATD.

## 6.1. Mechanism 1. Reconstructing a working model

```text
the person's prior model
+ external representations
+ available supports
→ reconstruction of context and distinctions
→ working model
→ decision
```

A person can see all the necessary data while lacking a model that explains what is happening, which constraints apply, and why one choice is preferable.

This can lead to:

- False clarity.
- Weak calibration of confidence.
- Inability to explain the grounds.
- Poor transfer.
- Costly reentry.
- Dependence on a ready-made answer in the absence of model ownership.

CgX assesses the **quality of the working model that the person can reconstruct**.

In studies of reading experience, recognizing a detail, explaining its role and using it when conditions change are assessed separately.

## 6.2. Mechanism 2. Distribution of cognitive cost across the cycle

Locally reduced friction can shift cognitive cost to a later part of the route.

For example:

```text
rapid access to an answer
→ hidden grounds
→ additional verification
→ difficult handoff
→ reconstruction a week later
```

CgX tracks cost across entry, maintenance of context, switching, translation between representations, coordination, verification, recovery, and reentry.

The central question is **where and when people bear the cost of cognitive work**.

## 6.3. Mechanism 3. External support, ownership, and control

Support can offload memory, supply a stable model, accelerate search, and increase verifiability while preserving human agency. The same support can obscure the grounds, blur the decision criterion, and reduce a person's action to formal approval.

Support quality depends on how functions are allocated. The practitioner checks:

- Whether the person can see the grounds.
- Whether they understand the result's limits.
- Whether they can challenge the recommendation.
- Whether they can change the criterion.
- Whether they can verify the result.
- Whether a safe operational fallback exists.

## 6.4. Mechanism 4. Repeated episodes and the trajectory of capability

Support affects the current episode and repeated ways of working. Repetition changes the way tasks are performed, future costs, and independently reproducible capability.

After a good immediate result, several trajectories remain possible. A system can:

- Reduce current cost while expanding future capability.
- Reduce current cost while leaving future capability unknown.
- Improve current performance while gradually narrowing the independently reproducible repertoire.
- Temporarily increase cost while building a more durable model and better capability later.

CgX assesses these trajectories separately.

---

# 7. The three central CgX questions

## 7.1. What did the person understand?

The working criterion for understanding is **ownership of the model**. Subjective clarity and repeating a ready-made explanation are different observations.

A person owns a working model to the extent relevant to the task if they can:

- Reconstruct key relationships and grounds.
- Distinguish a fact, an assumption, a recommendation, and an unknown.
- Explain why the decision follows from the model.
- Recognize limits of applicability.
- Verify a disputed element.
- Apply the model in a changed case.
- Recover the model after a pause without rebuilding it from the beginning.

These are distinct tests:

```text
“I understand”
≠ “I can reproduce the model”
≠ “I can verify it”
≠ “I can transfer it”
```

## 7.2. What cognitive cost did the complete cycle require?

CgX assesses cognitive cost across the entire episode. It includes all the work needed to complete the episode and keep it possible to continue from where it ended.

It can include:

- Entry.
- Maintaining context.
- Switching.
- Translation between formats and representational languages.
- Construction of a causal account from scattered sources.
- Coordination across roles.
- Verification.
- Recovery after an interruption.
- Reentry.
- Handoff of the current state to another participant.
- Rework after loss of grounds.

CgX pays particular attention when local optimization shifts cost along the route.

For a change of decision, account for the work of detecting changed conditions, recovering grounds, comparing alternatives, verifying a new approach, and adopting it. Keeping alternatives available also takes resources. Compare these costs with the losses from continuing the former practice and possible reductions in the cost of later decisions. Cognitive cost is considered together with the organizational and material conditions of the transition.

## 7.3. Were human agency and ownership preserved?

In CgX, human agency is observed through a person's ability to participate in problem formulation, develop and verify the grounds for a choice, initiate revision, and influence the course of action. When work is distributed among people and external supports, analysis checks whether these capabilities are available in practice.

Agency has a functional role in bringing local observations, personal judgments, and alternative approaches into collective work. Different experiences and criteria help reveal conditions that the shared model has yet to represent. Personal judgments contribute to assessing and comparing explanations. Some approaches remain useful as a reserve of alternatives for conditions under which a previous choice is no longer adequate.

Revision requires access to material conditions and grounds, a way to make a discrepancy visible, authority to initiate change, and resources for testing and transition. These functions can be distributed among participants. To evaluate someone's agency, identify which functions they can exercise and which are supplied by other nodes of the system of cognition.

### Epistemic ownership

A person can reconstruct the grounds, see the model's limits, distinguish facts from assumptions, and understand which parts of the work are delegated to external support.

### Decision ownership

A person understands or sets the criterion, compares options, can challenge a recommendation, can revise the decision on their own grounds, and bears responsibility for the outcome.

### Contestability and verification

A recommendation must remain open to scrutiny and criticism. The system must give people a practical means of verifying plausible answers.

### Operational fallback

If external support fails or disappears, a person or team must be able to recover a sufficient part of the process or shift to a safe mode with reduced functionality.

### Dependence trajectory

External tool use is ordinary. The relevant question is whether dependence grows faster than the capacity to understand, verify, and control the tool.

---

# 8. Critical CgX distinctions

Professional competence shows in the ability to distinguish cases with similar appearances. The following distinctions separate forms of local success from different outcomes across the cognitive cycle.

## 8.1. False clarity

**False clarity** occurs when a subjective sense of understanding exceeds the adequacy of the working model that the person has actually constructed.

A typical pattern is:

```text
the surface looks simple
→ confidence rises
→ the grounds remain hidden
→ verification does not begin
→ the error is detected later
```

Examples include an AI summary with no visible provenance, an analytical note without a causal model, a course with high completion and weak transfer, or a dashboard that displays data without a model of the decision.

## 8.2. False horizon

A **false horizon** is a deeper case. The person can reason coherently and produce a convincing result. Essential relationships in the domain remain supplied by external fragments that have not been incorporated into the person's working model.

In brief:

```text
false clarity
= “I feel that I have understood”

false horizon
= “I can act as if I own a deep model,
   but I cannot explain its grounds and limits”
```

## 8.3. False adaptation

**False adaptation** is an unwarranted inference from improvement in current performance to a lasting change in capability, transfer, future cost, or independence. When developmental effects remain unconfirmed, assess the contribution of useful compensation separately.

Someone may complete a task faster with an external assistant. This useful performance result leaves open whether understanding has increased or a new competence has formed.

## 8.4. Erosive adaptation

Erosive adaptation occurs when a system stabilizes or improves current performance while narrowing the repertoire that a person or team can reproduce independently and increasing dependence on external substitution.

The functional consequences depend on whether the work retains the ability to observe conditions, verify grounds, access alternatives, and revise decisions. If these functions are lost and other participants do not compensate, the system can continue to work under familiar conditions. It may detect loss of applicability later and bear higher costs in changing course. This can occur even while external support functions normally.

Changes in human agency and changes in system capabilities are assessed separately, including how each affects the other.

## 8.5. Expanding adaptation

In **expanding adaptation**, external support increases future capability, as tested across comparable tasks. The immediate cost of a learning episode can fall or rise. Development is visible when support accelerates construction of the working model, improves verification, transfer, and reentry, and expands the range of tasks the person can solve with understanding.

## 8.6. Matrix of support trajectories

| Current performance | Future independently reproducible capability | CgX interpretation |
|---|---|---|
| Improves | Improves | Expanding support or expanding adaptation |
| Improves | Unknown | Useful support with an unconfirmed trajectory |
| Improves | Declines | Risk of erosive adaptation |
| Declines temporarily | Improves later | Possible investment or learning phase that requires verification |

The matrix keeps immediate productivity and future capability on separate axes. It gives a diagnostic interpretation.

---

# 9. Observing cognitive quality

Understanding, decision ownership, cognitive cost, and dependence vary with the context. CgX keeps these dimensions separate in measurement.

The sequence is:

```text
construct
→ family of proxy measures
→ pilot measure in a specific domain
→ validity status
```

Each measure is assessed as evidence about the underlying construct. A convenient proxy does not in itself establish direct measurement.

## 9.1. Family A — working model and calibration

**Question.** What can the participant recover, explain, verify, and transfer?

Possible indicators:

- Mismatch between confidence and actual performance.
- Quality of the explanation of grounds.
- Ability to distinguish facts, assumptions, and recommendations.
- Transfer of the model to a changed case.
- Repeated reliance on ready-made answers for basic reconstruction.

## 9.2. Family B — reentry and recovery

**Question.** What does it cost to reach a working state and return to it after an interruption?

Possible indicators:

- Time to recover context.
- Number of sources and clarification requests.
- Availability of a stable state from which to continue.
- Share of work repeated after an interruption.

## 9.3. Family C — interpretation and translation costs

**Question.** How many transformations must the person make between data, representations, meaning, and decision?

Possible indicators:

- Manual translation between formats.
- Need to assemble a causal account from scattered representations.
- Number of irrelevant representations per meaningful result.
- Repetition of interpretive work already performed.

## 9.4. Family D — handoff and coordination

**Question.** Can the working model survive a change of role, time, channel, or participant?

Possible indicators:

- Share of handoffs after which context must be reconstructed almost from the beginning.
- Loss of causes and constraints.
- Number of clarification exchanges.
- Share of work spent on coordinating work.
- Hidden points of routing and coordination.

## 9.5. Family E — verifiability and verification burden

**Question.** How costly is it to show that a plausible result is fit for a decision?

Possible indicators:

- Time until verification.
- Number of steps and sources.
- Visibility of the origin and grounds of the result, including its provenance.
- Visibility of confidence limits.
- Share of recommendations that require repeating the work in full to verify them.

## 9.6. Family F — decision ownership and contestability

**Question.** Does the person remain an active bearer of the decision criterion and choice?

Possible indicators:

- Ability to formulate a decision criterion.
- Justified override of an automated recommendation.
- Ability to explain agreement or disagreement.
- Practical ability to stop or change an automatic action.
- A visible distinction between recommendation and decision.

## 9.7. Family G — operational fallback, transfer, and dependence

Testing covers performance with restricted external support and revision under changed task conditions with support still available.

Observe:

- Preservation of critical functions and recovery after partial loss of support.
- Detection of changed conditions and reconsideration of where the former solution applies.
- Availability of alternatives whose grounds can be reconstructed.
- Ability to initiate, verify, and carry out a transition.
- Time and full cost of restoring an adequate result.
- Transfer of the acquired approach and change in the cost of subsequent tasks.

Record first attainment of adequacy, continued adequacy, and recovery after conditions change as separate outcomes. For each case, specify the criterion of adequacy, test conditions, and observation period.

Compare the trajectory of dependence on external support with change in the independently reproducible repertoire.

## 9.8. Mapping to CDI

CgX relates local types of pressure to the Cognitive Density Index (CDI) construct in ATD. The labels `CDI_context`, `CDI_switch`, `CDI_translate`, `CDI_complex`, `CDI_coord`, `CDI_miscalibration` and `CDI_pause` below are working categories in this CgX map. They help identify local measures for a particular work scenario. The full CDI is calculated using the index formula in ATD.

| CgX area | Local CgX label or related model layer | Use |
|---|---|---|
| Reentry and recovery | `CDI_context` | Local diagnostic relationship |
| Switching | `CDI_switch` | Local diagnostic relationship |
| Interpretation and translation | `CDI_translate`, `CDI_complex` | Requires domain-specific operationalization |
| Coordination and handoff | `CDI_coord` | Local diagnostic relationship |
| False clarity and calibration | `CDI_miscalibration` | Family of proxy measures |
| Pauses and attention residue | `CDI_pause` | Applicability depends on the scenario |
| Operational fallback and dependence | THM and ATD trajectory analysis | Requires longitudinal observation |

---

# 10. Time as a separate dimension: T0, T1, and T2

CgX uses three observation windows to assess whether a good first result extends along the trajectory.

## T0 — immediate performance

Observe in the current episode:

- Speed.
- Success.
- Number of errors.
- Local workload.
- Subjective clarity.

T0 measures the immediate outcome. Further observations establish continuation and transfer.

## T1 — return, repetition, and handoff

Observe after a pause, repeated use, or a change of participant:

- Cost of recovering context.
- Preservation of the working model.
- Amount of rework.
- Quality of handoff.
- Cost of verifying earlier decisions.

## T2 — transfer, independence, and dependence

Observe change in future capability:

- Transfer of the model to a new case.
- Performance with reduced support.
- Change in future cost.
- Change in dependence on the tool.
- Expansion or contraction of the independently reproducible repertoire.

The scope of an audit depends on risk. Effects on learning, consequential decisions, or lasting reliance on automation require T1 and T2 evidence in addition to T0.

The answers indicate which model the participant used in this case and which relationships required external support.

---

# 11. Anti-patterns: cognitive harm concealed by local assistance

A CgX anti-pattern is a recurring configuration that improves apparent ease or local performance while introducing hidden cost, false clarity, lost ownership, or an unfavorable capability trajectory.

| Anti-pattern | Apparent help | Hidden risk | What to test |
|---|---|---|---|
| AI summary without visible grounds | Low-cost entry | False clarity and costly late verification | Calibration, provenance, T1 |
| Easy entry and costly reentry | Fast start | Work state is lost | Recovery and continuity |
| Autopilot without a visible criterion | Decision speed | Loss of decision ownership | Criterion, contestability, and ability to cancel |
| Overloaded dashboard | Sense of control | Interpretation burden | Number of transformations from data to decision |
| Search without a domain model | Fast answer | False horizon | Access to grounds and constraints |
| Data export as handoff | All information appears to have been transferred | The recipient has to rebuild the model | Continuity, clarifications, recovery |
| Completion used as evidence of transfer | High completion | Capability fails to consolidate | T2, transfer |
| Automation without a fallback mode | High immediate productivity | Erosive dependence | Independence and recoverability |
| Notifications by default | Continuous awareness | Switching and attention residue | Interruption frequency and recovery time |
| Endless feed | Uninterrupted consumption | Loss of natural pauses | Session boundaries and attention recovery |

## Example: AI-assisted analysis with good T0 and poor T2

This hypothetical example uses an illustrative gain and a one-month interval to distinguish T0 from T2. Neither value is an empirical result.

The system automatically assembles a report and recommends a decision.

**Immediate outcome.** Preparation time falls to one fifth, users are satisfied, and the decision comes sooner.

Judged at this point, the system appears unambiguously successful.

**After one month.** Participants are less able to reconstruct the grounds for prior decisions. They need to return to the system to verify them. Handoff to a new employee is difficult without generating the report again.

**Over a longer period.** The team becomes less able to formulate criteria without the tool and to detect a misframed task. The tool remains useful, while dependence grows faster than the team's ability to direct its use.

CgX calls for preserving the immediate gain while making the grounds visible, improving verification, preserving the working model, and providing a safe fallback.

---

# 12. Domain adaptations

The core of CgX applies across domains. Specific measures and intervention points depend on the domain.

## 12.1. Digital products

Key questions:

- Does the user understand the state of the system?
- Can they explain consequential decisions?
- What does it cost to return after an interruption?
- Where does convenience produce false clarity?
- Do costs move into later verification?

A minimum pilot can include the cost of reentry, calibration of confidence, the number of interpretive steps before a decision, and one measure of continuity over long routes.

## 12.2. Education

Key questions:

- Can the learner distinguish recognition from ownership of a model?
- Can they explain the grounds?
- Can they transfer the model to a new context?
- What happens when supporting structures are withdrawn?
- Does external help develop capability or improve only the current result?

A minimum pilot can include calibration of confidence against performance, a transfer task, delayed reproduction, and performance with reduced support.

## 12.3. Service and organizational settings

Key questions:

- Where does context get lost between roles?
- How much work is needed to coordinate the work itself?
- Which decisions cannot be reconstructed from the available trace?
- What is the cost of context handoff?
- Where does local efficiency create a system-wide burden?

A minimum pilot can include clarification counts after a handoff, context recovery costs, the share of coordination work, and late rework arising from lost grounds.

## 12.4. AI- and IIS-mediated work

Distinguish three levels:

1. **AI.** A technical component that performs generation, classification, search, prediction, or another operation.
2. **Information-intellectual system (IIS).** An external arrangement that can combine models, documents, memory, routing, tools, and agent functions.
3. **Distributed cognitive system.** Interacting people, external means, roles, and practices that support cognitive work. An episode is studied through the actual working configuration. The system's durable carrier can persist across episodes.

CgX examines how the external arrangement changes human ownership of the model and decision. Human agency remains a property of the people involved.

Key questions:

- Does the person understand what the system did?
- Do they see the result's limits?
- Can they check the provenance and grounds?
- Can they change the criterion and challenge the recommendation?
- Is operational fallback preserved?
- How does dependence change at T1 and T2?

---

# 13. Selecting the next field of work after research or audit

CgX identifies the cognitive problem and **which field should handle the next step**. Its output is a research or audit report describing the observed state, its likely mechanism, limits of interpretation, and the basis for further work.

```mermaid
flowchart TD
    C["CgX research or audit findings"] --> Q{"What is the main source of the problem?"}
    Q -->|"environment or process architecture"| H["Environment and interaction design"]
    Q -->|"measurement or engineering verification"| E["Cognitive ergonomics and measurement"]
    Q -->|"domain model or knowledge reconstruction"| D["Domain modeling"]
    Q -->|"information structure and routing"| IA["Information architecture"]
    Q -->|"functions of representation elements"| S["Formal representation modeling"]
```

## 13.1. Environment and interaction design

When the source is a product, service, workflow, or action sequence, the work moves to environment and interaction design. CgX records the cognitive constraint and its mechanism. Design practice specifies how to change the system.

## 13.2. Cognitive ergonomics and measurement

Operationalizing an effect, choosing indicators, developing a measurement design, or testing the robustness of a finding calls for cognitive ergonomics, human factors, experimental design, and validation.

## 13.3. Domain modeling and knowledge reconstruction

When the problem involves an unstable domain model, costly context reconstruction, weak transmission of meaning, or accumulated systematization debt, the next step lies in domain modeling and knowledge architecture.

## 13.4. Information architecture

Problems arising from the structure, placement, hierarchy, or routing of information belong to information architecture. CgX specifies the cognitive requirements for the outcome. Information architecture supplies the methods for designing the structure.

## 13.5. Formal representation modeling

If the next step is to describe the functions of representation elements, their roles, their relationships, and their contribution to a cognitive route, the work moves to formal modeling of the interface or information representation.

## 13.6. A finding can require several fields of intervention

Costly reentry can require:

- Redesign of the route and work environment.
- Measurement of recovery and verification of the effect.
- Strengthening the domain model.
- Changing the information structure.

CgX connects these areas through a common cognitive question and a shared object of study. Each field supplies its own intervention methods.

---

# 14. Research traditions and author-developed foundations

CgX draws on existing areas of research and practice. Its disciplinary synthesis uses the research traditions and author-developed working models listed below.

## 14.1. Research traditions

The subject of CgX intersects with:

- Cognitive science.
- Cognitive psychology.
- Cognitive ergonomics.
- Human–computer interaction (HCI).
- Learning sciences.
- Distributed cognition.
- Human factors.
- Human–AI interaction.

These fields contribute concepts of working models, limits of attention and memory, external cognitive mediation, cognitive load, transfer, verifiability, distributed cognition, and interaction with intelligent systems.

## 14.2. Author-developed foundations of CgX

The CgX model grew out of interdisciplinary synthesis and applied work on the design of cognitively demanding systems. That work brought together distinctions commonly studied separately, including ownership of a working model, the cost of a full cognitive episode, external support, human agency, reentry, and a person's capability trajectory.

These contributions provide **working grounds for reconstructing the discipline**. As CgX develops, relevant research and empirical evidence inform how individual propositions are clarified, tested, and, where necessary, revised.

CgX's distinct contribution is bringing the **subject, unit of analysis, critical distinctions, and classes of decisions** together across domains.

---

# 15. Applicability and limitations

## 15.1. Where CgX is especially useful

CgX is especially relevant where any of the following applies:

- The cognitive route extends beyond a single action.
- Misunderstanding is costly.
- Work is mediated by AI or IIS.
- A decision will require later recovery or verification.
- Work moves between roles.
- Learning and transfer matter beyond formal completion.
- Automation can change future independence.
- Standard metrics can indicate success while cognitive harm remains hidden.

## 15.2. Where a full audit may be disproportionate

A full CgX audit can be economically unjustified for one-time, low-risk, purely recreational, or almost fully automated scenarios.

The depth of assessment depends on:

- Criticality of errors.
- Length of the cognitive route.
- Frequency with which the scenario recurs.
- Cost of dependence.
- Need for handoff and later verification.
- Scale of the consequences of a poor decision.

The **depth of assessment is proportionate to risk**.

## 15.3. Limits of measurement

- Human agency requires measures fitted to the case.
- Proxy measures require interpretation in context.
- More time spent checking can be appropriate and necessary in high-risk work.
- Rapid T0 signals are generally easier to observe than long-term capability trajectories.
- Claims about erosive adaptation require longitudinal evidence.
- Using a measure as a general benchmark requires evidence across cases.
- Professional domain expertise remains necessary.

---

# 16. Conducting a CgX audit

A full audit method should be specified in a separate applied protocol. The discipline defines the minimum sequence.

```mermaid
flowchart LR
    S["Define the subject and risk"] --> E["Bound the full episode"]
    E --> Q["Apply the 3 questions"]
    Q --> X["Choose critical distinctions"]
    X --> P["Choose 2–4 indicator families"]
    P --> T["Set T0 / T1 / T2"]
    T --> D["Draw research or audit conclusions"]
    D --> R["Route the intervention"]
    R --> V["Retest the change"]
```

A minimum audit includes:

1. A boundary for the cognitive episode.
2. A map of participants and external supports.
3. The three central questions.
4. One or more critical distinctions.
5. Two to four relevant families of proxy measures.
6. The time window for assessment.
7. Alternative explanations of the observed effect.
8. An owner for the next intervention.
9. A format for follow-up verification.

An audit selects the **smallest sufficient combination** of indicators to distinguish competing explanations and inform the decision.

---

# 17. Validation and development of CgX

CgX develops as its proposed distinctions are tested against real cases. These tests show which distinctions help explain observed behavior and which need revision.

The minimum program of further validation includes:

- Pilots in several domains.
- Explicit documentation of alternative explanations.
- Tests of which proxies distinguish the states of interest.
- At least one longitudinal case with observations at T0, T1, and T2.
- Comparison of audit or research conclusions with the outcomes of a subsequent intervention.
- Assessment of audit reproducibility across specialists.

The **CgX Camp** educational program can develop as a separate practical application of the discipline. It teaches practitioners how to apply CgX while allowing the methodological core to remain focused.

---

# 18. Summary

CgX provides an introductory working model of a discipline that studies cognitive quality across the full course of an agent's work with a task, environment, and external supports. The framework identifies **the subject of CgX, the mechanisms connecting understanding, cognitive cost, and agency, the critical distinctions for analysis, and the steps by which research or audit findings inform design or further inquiry**.

A reader should be able to reconstruct and apply the model to a new case, distinguish an observed outcome from its explanation, identify interpretive limits, and determine which method or field is needed next.

In brief:

> **CgX is a cross-domain disciplinary framework that studies cognitive quality throughout the task cycle and helps improve it through design. Its focus is the working model, full cognitive cost, decision ownership, and the trajectory of capability over time.**

Three questions guide practice:

> **What did the person actually understand? What cognitive cost did the work require? Were agency and decision ownership preserved?**

More precisely:

```text
understanding
→ working model, calibration, verifiability, transfer, and recoverability

cognitive cost
→ cost across the full episode, including later work beyond the first interaction

human agency
→ epistemic ownership, decision ownership, contestability,
   operational fallback, and dependence trajectory
```

CgX helps **design the allocation of cognitive work so that local efficiency remains compatible with understanding, ownership, and future capability**. Delegation has a place in that allocation when these conditions are met.

---
