---
version: "2.0"
---

# Cognitive Ergonomics Framework (CEF)

## An open engineering specification for the cognitive ergonomics of systems

---

## Engineering task

The Cognitive Ergonomics Framework (CEF) helps identify and reduce the cognitive costs that the organization of work, interfaces, or external support add to a task. The full work cycle is examined to see where people must reconstruct context, what effort is required to verify a decision, and what the next participant needs to continue. A design change is assessed by how it affects these costs and the quality of the result, including after handoff or a change in conditions.

In human-centered design, this examination covers interfaces, system architecture, work procedures, and operating conditions. CEF provides design principles, a cost map, pilot measurements, maturity levels, and analysis templates for that work.

---

## Scope of the specification

The open specification includes definitions, principles, basic metrics, a pilot protocol, and conformance criteria.

Extensions may include benchmarking, scoring, audit mechanics, sector profiles, and implementation pathways tailored to particular settings.

## A definition

**CEF** is an open engineering specification that brings knowledge from cognitive ergonomics into the design and evaluation of systems. It makes **cognitive cost** a parameter that can be managed in development, alongside interface usability and automation speed. In engineering practice, CEF examines the **architecture of action** as a whole, including the costs of task entry, reentry, context handoff, routing, and verification.

---

## 1. Scope and limits

### 1.1. Where CEF applies

CEF applies to systems where the quality of thinking and decisions affects outcomes.

- Enterprise digital systems for task management, communication, BI and analytics, CRM, and ERP.
- AI-intensive systems, including AI-supported scenarios, agent-based workflows, and generative tools.
- Learning and knowledge platforms.
- Tools for knowledge work in research, design, engineering, and management.
- Critical systems in finance, healthcare, security, and infrastructure.

### 1.2. What CEF can establish

The specification evaluates productivity together with decision quality and cognitive cost. Intrinsic domain complexity remains a condition of the work. UX patterns are chosen for the domain. It provides a common procedure for measuring costs and testing design choices. Improvements are considered reproducible when they recur across teams or scenarios. Domain complexity and the choice of UX patterns remain specific to the work.

### 1.3. Levels of analysis

```mermaid
flowchart TD
    MICRO["Micro level
person, task, interface"] --> MESO["Meso level
process, team, product"] --> MACRO["Macro level
organization, workflow, system"]
    MICRO -.-> COST["Cognitive cost"]
    MESO -.-> COST
    MACRO -.-> COST
```

Figure 1. CEF architecture. The diagram shows the micro, meso, and macro levels at which CEF identifies and reduces cognitive cost.

CEF operates at three levels.

1. **Micro level.** Interaction episodes, including decision-making, context switching, search and checks of understanding.
2. **Meso level.** Work cycles within a process, role or product use case, and coordination within a team.
3. **Macro level.** System architecture and the organizational environment, including incentives, KPIs, availability rules and expectations of being constantly reachable.

---

## 2. Key definitions

### 2.1. Cognitive cost

**Cognitive cost** comprises the attention, working memory, effort, and time required for a cognitively demanding action or sequence of actions at a specified level of quality and responsibility.

It includes demands on attention from focus and switching, demands on working memory from maintaining context, effort and control in deliberate processing, the cost of entering a task, the time needed to recover context, coordination, action routing, and errors and their correction through rework.

### 2.2. Added cognitive cost of adaptation

The **added cognitive cost of adaptation** is the portion of cognitive cost that arises from aligning human mental models with the formats, rules, and architecture of a technical system. Its source is the adaptation to the system. The complexity inherent in the task is accounted for separately.

Common manifestations include manually piecing together context from scattered sources, repeatedly translating meaning into formal structures, and the effort of starting a task or returning to it after an interruption. Other signs include navigating unnecessary variation in interfaces or processes, poor context handovers, hidden routing of the work, and time spent monitoring automation or AI at the expense of the substantive task.

### 2.3. Density of cognitive work

The number of decisions, interpretations, coordination steps, and checks per unit of time in a specified work scenario. Comparisons use a predefined unit of episode counting and observation boundaries.

### 2.4. Context turbulence

The frequency and magnitude of forced context switches that require reorientation and reconstruction of meaning.

### 2.5. Decision quality

The fit of a decision to the domain's objectives, constraints, and risks under specified conditions of uncertainty. CEF treats quality as robustness that can be managed by reducing errors of meaning, costly revisions, and near misses.

---

## 3. The cognitive cost model

### 3.1. Three sources of cognitive cost

1. **Intrinsic cost.** Arises from the complexity of the task or domain.
2. **Representation and interaction cost.** Arises from presentation formats, interfaces, information architecture, and the boundaries between process steps.
3. **Systemic environmental cost.** Arises from organizational and technical arrangements such as incentives, communication, metrics, availability, notification rules, and the frequency of change.

The added cognitive cost of adaptation arises chiefly from representation and interaction and from systemic environmental costs. Designers must specifically target these added costs for reduction.

### 3.2. Common drivers of added cognitive cost

- **Context reconstruction.** Searching, integrating, comparing, and clarifying the conditions of a task.
- **Entry and reentry cost.** The cost of initial understanding, onboarding, and returning after a break.
- **Format conversion.** Translating meaning into fields, statuses, tickets, reports, and procedures.
- **Noise and minor stimuli.** Notifications, parallel channels, and background demands.
- **Routing overload and context handoff.** Hidden approval loops, clarification requests, and loss of continuity between roles and stages.
- **Environmental instability.** Frequent changes in tools and rules.
- **Implicit responsibility and verification burden.** Unclear decision criteria, limits of authority, points of oversight, and costs of late verification.

### 3.3. Engineering objective

The goal is to reduce cognitive cost while preserving decision quality. This involves reducing added cognitive cost, stabilizing contexts, supporting the development of automatic skills where safe, and designing ways to assemble meaning and check understanding.

**Example. Resuming work on a claim after an interruption.** A specialist checks whether a warranty applies to a particular batch. Identifying the batch and checking the warranty restriction are necessary with any interface. If the date of sale, batch number, and findings of a previous check have to be gathered again from three views, that part of the cost comes from the way the work is organized. If the specialist is regularly called to another channel, the operating conditions increase the cost of resuming the task.

---

## 4. Principles of human-compatible design

CEF has eight core principles. Each identifies an objective, a mechanism, observable signals, and a required check.

### P1. Minimize added cognitive cost as a distinct class of cost

**Objective.** Reduce the burden of translating between formats and reconstructing context.  
**Mechanism.** Use a single source of truth, context packages, continuity markers, automatic summaries, removal of duplicates, and fewer format conversions.  
**Signs of a problem.** Longer times to resume a task, more rework, frequent errors of context or format, and repeated requests for clarification after a handover.
**Required check.** Compare initial orientation time, time to resume, the amount of rework and the numbers of format errors and clarification requests before and after the change.

### P2. Prevent smooth interaction from concealing cognitive cost

**Objective.** Prevent local convenience from increasing the cost of work across the system.  
**Mechanism.** Limit endless loops, make task boundaries explicit, signal the density of incoming stimuli, and set cognitive budgets for workflows.  
**Signs of a problem.** Small actions and context switches increase even as the interaction feels easier.
**Required check.** Measure decision density, switches per hour, and subjective workload.

### P3. Stabilize context and reduce context turbulence

**Objective.** Reduce switching and reorientation costs.  
**Mechanism.** Focus modes, task queues, batched communications, and prompts for resuming work that specify what is done, what comes next and how completion will be judged. An explicit handover package makes the next step visible.
**Signs of a problem.** Frequent interruptions, a long time to regain momentum, and loss of the action sequence when the step or role changes.
**Required check.** Measure time to resume, switching frequency, errors due to lost context, and the cost of continuing after handoff.

### P4. Separate task complexity from interface and format complexity

**Objective.** Reduce representation and interaction costs while preserving the substance of the domain.  
**Mechanism.** Information architecture, progressive disclosure of complexity, less need to divide attention among scattered sources, and consistent terminology and formats.
**Signs of a problem.** Errors can be traced to unclear or scattered information or to differing formats, even when the underlying task is straightforward.
**Required check.** Measure format errors, steps per substantive operation, and subjective workload.

### P5. Support the development of automatic routines where safe

**Objective.** Move repeated workflows from controlled processing toward more automatic operation.  
**Mechanism.** Make interactions predictable, unify patterns, provide practice, and maintain consistent motor routines.  
**Signs of a problem.** Heavy workload in routine operations and unnecessary variation in results.
**Required check.** Measure time, errors on routine tasks, and subjective workload.

### P6. Build sensemaking into the work before key decisions

**Objective.** Improve decision quality and reduce errors of meaning.  
**Mechanism.** Check understanding, state assumptions and decision criteria, summarize context, and provide opportunities to review alternatives and make sense of the information.  
**Signs of a problem.** Frequent revisions, work on the wrong problem and costly attempts to reach agreement after the fact.
**Required check.** Measure decision quality, the proportions of revisions and returned tasks, and expert assessments.

After a decision, check whether the participant can identify the condition that determined the choice and explain what change would justify reconsidering an alternative. For a consequential decision, record the information and authority the participant can use to make that revision.

For consequential decisions, identify who proposed each initial option and the assumptions behind it. When conditions change, ask the participant to revisit an approach with different grounds and assess whether it now fits.

If a support helps the participant reach a decision, change one material condition.

### P7. Design AI-supported workflows that calibrate trust, clarify responsibility, and preserve human agency

**Objective.** Reduce errors from overtrust or underuse, the verification burden, and monitoring costs.  
**Mechanism.** Make the limits of competence and the degree of uncertainty visible. Provide ways to monitor automation, identify stages at which people check a recommendation and decide, keep decision logs, and specify who is responsible at each check.
**Signs of a problem.** Plausible AI errors, blind trust, declining ability to understand the task, an unnoticed shift in agency, and increasing reliance on late verification.
**Required check.** Track errors of trust, missed monitoring, decision quality, the distinction between augmentation and AI cognitive substitution, and the cost of verifying the result.

When work uses AI, assess the quality of its answer and the participant's ability to use it after conditions change. Give the participant a way to check the answer against accessible grounds, accept it, change it, or reject it. Record what they found independently, what prompt they needed, and who performed the check.

An analysis of a decision involving AI distinguishes between three cases. The participant proposed and compared options themselves, used AI to develop their own option, or received a ready-made solution with an explanation. When initial answers are of equal quality, a subsequent test shows which constraints the participant can detect and check in each case.

### P8. Build resource recovery into system design

**Objective.** Improve the robustness of work under dense demand.  
**Mechanism.** Design notification systems, communication norms, quiet hours, brief recovery breaks, and controls on always-on work.  
**Signs of a problem.** Increasing frustration or fatigue, and declining quality over time.
**Required check.** Assess proxies for fatigue and frustration, changes in workload, and stability of quality.

---

## 5. Metrics and measurement

CEF specifies a minimum set of measurements sufficient to check the outcome and compare conditions before and after a change.

### 5.1. Measurement principle: infer workload from the work context

```mermaid
flowchart LR
    CTX["Work context
interface, process, scenario"] --> PROXY["Behavioral and contextual proxies"]
    NASA["NASA-TLX decomposition
as an analytical framework"] --> PROXY
    PROXY --> READ["Assessment of cognitive workload"]
    READ --> ACT["Corrective action
in the environment and process"]
```

Figure 2. CEF measurement uses work context and behavioral proxies for ongoing assessment and uses subjective reports for calibration.

CEF uses the **NASA-TLX model** of workload components, including mental demand, time pressure, effort, and frustration. The framework informs the analysis. Data are collected through a different procedure from the standard questionnaire.

Workload is assessed using available traces of work such as switching, time to resume, rework, decision density, and work rhythm. Frequent questionnaires would interrupt the work. Calibration therefore uses separate measurement occasions.

During a **pilot**, subjective assessments such as NASA-TLX serve as **verification measures**. They check whether behavioral proxies correlate with perceived workload. After calibration the behavioral measures remain in routine use, and the questionnaire is discontinued.

CEF distinguishes **rapid proxy signals** from **slower outcomes**. The first group includes time to resume, switching frequency, clarification loops after handoff, and verification burden. The second covers changes in decision quality, near misses, accumulating rework, and declining robustness of the scenario. An engineering assessment looks for agreement across proxies and checks whether the cost has moved downstream.

In the warranty example, observation starts when staff return after an interruption. Record separately the time to reconstruct the context, repeated requests for information, and errors in the warranty decision. Compare cases of similar difficulty and completeness of initial information. A reduction in time at the same quality indicates what work a change in representation may have removed.

### 5.2. Basic metrics

**Behavioral measures for routine work, derived from the work context**

1. **Time to initial orientation / time to resume.** The time needed to enter a context or recover it after a switch.
2. **Context switches.** Switching frequency, including switches driven by communication.
3. **Rework.** The proportion of work that has to be repeated or corrected.
4. **Errors and near misses.** Incidents classified according to the domain.
5. **Decision density.** The number of consequential decisions and microdecisions per unit of time.
6. **Indirect measure of quality.** An agreed domain-specific measure of outcome quality.
7. **Repeated clarification after handover.** The number of clarification requests needed to resume the work correctly after a handover.
8. **Quality of the continuity package.** The cost of moving between steps, roles, channels, and process states.
9. **Verification burden.** Time and effort needed to check a convenient answer, summary, or recommendation before acting.

**Verification measures used to calibrate proxies during pilots**

10. **NASA-TLX or equivalent.** A subjective measure of workload, administered 2–3 times during the pilot for baseline and follow-up measurements.

CEF recommends interpreting these measures through **agreement across several proxies**. A quick improvement in one process measure can coexist with added costs downstream. Measurement accounts for delays and compensatory effects.

### 5.3. Choosing metrics for the domain

Project management may track returned tasks, late delivery caused by revisions, approval work, the quality of task definitions, and clarification after handoff. AI-supported workflows can track trust errors, the proportion of plausible errors, verification time, and signs of AI cognitive substitution. In learning, useful measures include retention, time to independent performance, transfer errors, and the cost of reentering the domain framework.

### 5.4. The minimum cost map

For each scenario, record which episodes add cognitive cost, where entry and reentry are costly, where context is turbulent, where errors of meaning arise, where continuity breaks, which workflows require resource recovery, and where verification may accumulate later in the process.

A minimum cost map distinguishes **rapid proxy signals** from **delayed outcomes**. This makes it possible to recognize local acceleration accompanied by downstream rework, late verification, a poor context handoff, or errors at the next stage.

When conditions change, record time to detect the change, time to recover the required quality, and the costs of checking and coordination for participants. Identify the grounds and alternatives that were available when the decision was made.

Identify the source of initial options, the differences in their grounds, and when external assistance entered. When a general rule changes, record the costs of a local correction and of changing the rule separately. Include the time required to restore quality and the losses during that period. For every affected role, distinguish estimated costs from measured costs.

---

## 6. Pilot protocol

### 6.1. Pilot objective

A CEF pilot tests whether a design reduces added cognitive cost, total cognitive cost, or both while preserving decision quality. It also tests whether the result can be reproduced in actual work.

### 6.2. Pilot steps

**Step 1. Define the scenario and its boundaries.** Identify the role or team, the work to be done, the pilot period, usually 2–6 weeks, and the risks and constraints.

**Step 2. Establish a baseline.** Gather several behavioral metrics. Examples include time to resume, rework, errors or near misses, outcome quality, clarification after handoff, continuity package quality, and verification cost. Use TLX for verification and calibration.

**Step 3. Implement the change.** Describe the CEF principles applied (P1–P8), what changes in the system or process, and the expected effect.

**Step 4. Conduct follow-up measurement.** Repeat the baseline measures and collect qualitative feedback.

Where initial quality is comparable, conduct two separate tests.

1. **Change in conditions with support available.** Change one material condition that makes the prior solution inapplicable. Record who detects the change and when, whether the participant can check the grounds, select a suitable alternative, and restore the required quality. If the revision exceeds the participant's authority, include the cost of handing over the decision.
2. **Loss of customary support with conditions unchanged.** Test whether the participant can reconstruct the grounds, draw on available support, and continue. Record recovery time, errors, help from other roles, and the amount of subsequent verification.

The first test also uses a comparable case in which the changed feature remains within the prior conditions of applicability. The participant decides whether to retain or revise the approach and explains the choice. The two cases distinguish a missed change in conditions from unnecessary revision.

If the pilot also tests acquisition, conduct a separate individual trial after a pause. Make the initial answer, diagram, and dialogue history temporarily unavailable. In the changed task, the participant reconstructs the grounds for the choice, the constraints, and the reasons for rejecting other options. Record what the participant did before the first cue, what help they needed, and which decision they could justify.

**Step 5. Draw a conclusion.** State the effect on each measure, the agreement between rapid proxies and slower outcomes, trade-offs, delays, and compensating transfers of cost. Recommend scaling or reversal as appropriate.

For a pilot on warranty claims, compare the old and new forms under the same decision rule. In the new form, retain the grounds for the latest check beside the batch number. In one test, change the rule for the batch while the form remains available. In the other, remove access to the usual form while keeping the rule unchanged. The first test shows whether staff noticed the change and could revise the decision. The second shows what materials and time they needed to reconstruct the grounds and continue.

### 6.3. Acceptance criteria

Set thresholds before the pilot. Examples include time to resume ↓ by Y%, rework ↓ by Z%, class A errors ↓ by N%, and verification TLX ↓ by X% at stable or improved decision quality.

CEF requires gains in time or effort together with maintained or improved decision quality. Reject the pilot's success claim if early process gains shift costs to late verification or rework, degrade the continuity package, or increase errors at the next stage.

Before the pilot, define allowable costs and the observation period for the scenario. Report the initial gain, quality after conditions change, and costs at the next stage separately. Schedule follow-up observation for consequential effects that emerge with a delay.

A conclusion about recovery requires the attained quality, the time required, and the full cost to the team. A conclusion about independent ownership uses the individual trial. A decision to change a rule compares the consequences of retaining it, making a local correction, and adopting a new rule.

Record whether the participant noticed the change, revised their action and what they needed in order to check it.

---

## 7. CEF conformance maturity levels

The maturity levels define observable stages of putting CEF into practice.

**Level 0 — No application.** The organization has no CEF vocabulary, metrics, or review process.

**Level 1 — Declared principles.** The principles are stated. Measurement and supporting evidence are still absent.

**Level 2 — Measured pilot.** At least one pilot has a baseline and a follow-up measurement. The CEF principles (P1–P8) and the metrics used are documented.

**Level 3 — Reproducible improvement.** The improvements recur across teams or scenarios. A library of patterns and acceptance criteria is available.

**Level 4 — Institutionalization.** Teams incorporate CEF into development and architecture reviews, measure outcomes regularly, train participants, and verify acquisition of changed practice.

**Level 5 — Ecosystem participation (optional).** The organization shares improvements and patterns externally, maintains compatibility, and contributes to the joint development of CEF.

---

## 8. Integrating CEF into the development life cycle

### 8.1. Where CEF fits into development

- **Discovery.** Define the scenarios and prepare a cognitive cost map.
- **Design.** Apply principles P1–P8 and design opportunities for sensemaking.
- **Architecture.** Record cognitive cost as an architectural concern and choose suitable patterns.
- **Build.** Implement context stabilizers and provide for measurement.
- **Pilot and release.** Compare baseline and follow-up measurements against acceptance criteria.
- **Operation.** Monitor degradation, update the system, and train users.

### 8.2. CEF design review: minimum standard

At every substantive release, the team answers the following questions.

1. Where does added cognitive cost arise in the scenario, and what did the team do to reduce it?
2. How does the design support entry, reentry after an interruption, and recovery of context?
3. Where are the main points of context handoff, what goes into the continuity package, and how many clarification loops follow the handoff?
4. Where does hidden routing burden arise, and how can it be detected?
5. Which decisions require sensemaking during the work, and which need separate verification later?
6. Which rapid proxy signals and slower outcomes are measured, and what thresholds govern acceptance?
7. How does AI affect trust, responsibility, skill in understanding, and human agency?
8. What mechanisms for resource recovery are built into the system?
9. Who will first notice when a condition changes? What information, alternatives, and authority does that person have? How will the team establish that work has recovered, and what did recovery cost each role?

---

## 9. Core and extensions

### 9.1. The CEF core

Definitions and ontology, principles P1–P8, the basic measurement set, the assessment protocol, conformance levels, report templates, and the design review checklist.

### 9.2. Potential extensions

**Open extensions.** Sector profiles, additional metrics and tools, and extended pattern libraries.

**Enterprise extensions.** Internal standards and links to KPIs, arrangements for sector-specific compliance, proprietary benchmarking models, and specialized assessment and audit methods.

### 9.3. Compatibility principle

Extensions must remain compatible with the CEF core. They must preserve its definitions and measurability, use or extend its maturity levels, and document consequential trade-offs.

---

## 10. Principles for developing CEF

### 10.1. What can change

CEF develops through clearer definitions, a broader measurement set, additional pilot cases, and carefully introduced sector profiles. The specification retains its underlying logic. Cognitive cost can be measured, design decisions can be tested, and smooth interactions or automation should preserve human agency.

### 10.2. Assessing changes

Assess every proposed change against three required questions.

1. Does it clarify a definition or principle?
2. Does it improve reproducibility of measurement?
3. Does it improve practical applicability while preserving the core?

A change strengthens the specification if it improves at least one of these three aspects.

### 10.3. Who contributes

- Editors and curators of the specification core.
- Practitioners who contribute cases and pilot results.
- Experts who check the coherence of the engineering and cognitive grounds.

This procedure supports the use of CEF across domains and allows results to be compared under common rules.

---

## 11. Templates

### 11.1. CEF pilot report: short template

- **Scenario**
- **Team or role**
- **CEF principles (P1–P8)**
- **Baseline.** Time to resume, rework, errors, and quality proxies, with TLX for verification.
- **Change.** What changed.
- **Follow-up.** Behavioral measures and TLX for calibration.
- **Conclusion.** Effects, trade-offs, and recommendations.
- **Changed conditions and loss of support.** Result of each test, and recovery time and cost for participants.
- **Follow-up observation.** Timing, required quality, late errors, and workload for the next stage.
- **Origin of the options.** Who proposed them, how did their grounds differ, and when did AI enter the work?
- **Justification of revision.** Under what change was the approach retained, under what change was it revised, and with what result?
- **Cost of changing a rule.** Expected and actual costs by role, time to restore quality, and losses during recovery.
- **Independent ownership, if tested.** Time since the initial task, constraints reconstructed before a cue, assistance received, and transfer outcome.

### 11.2. CEF design review checklist: short template

- Where does added cognitive cost occur? How has it been reduced?
- How has context turbulence been stabilized?
- Where does the design support sensemaking?
- How does AI affect trust, responsibility, and human agency?
- What provisions support recovery?
- Which metrics and thresholds apply?
- Who noticed a change in conditions, and who could revise the decision? What did it take to restore work?
- Did the team distinguish a justified change of rule from a correction within the rule? What did each route cost?
- Which grounds did the participant reconstruct independently, and what assistance allowed the team to continue?

- Can the participant identify the condition that distinguishes the alternatives before making the decision?

---

## 12. Extended checklist

**A. Added cognitive cost.** Does anyone have to translate meaning into a format manually? Is context duplicated? Can a participant assemble the information needed for a decision without visiting 5 or more sources?

**B. Context.** Which interruptions are mandatory? Is there a resume token? Is a focus mode available?

**C. Decisions.** Where is the decision point? What counts as completion? Are assumptions explicit?

Which conditions can the participant check independently? Who receives an observation that raises a decision outside the participant's authority? What alternative is available, and what does it cost to check?

**D. AI.** Are the capability boundaries visible? How can outputs be checked and verified? What safeguards address plausible errors and drift toward AI cognitive substitution?

Who formulated the initial options? When did the participant receive AI assistance? Which grounds could they check independently after a pause?

**E. Recovery.** Can notifications be managed? Are communication norms in place? Are there protections against always-on availability?

---

---

## 13. Applicability and limits

### 13.1. Current uses of CEF

CEF has four practical functions:

- Provide an engineering framework for translating principles of human-compatible design into testable requirements for a specific domain.
- Group measures by purpose.
- Compare solutions in terms of participants’ costs and the quality of the work, including task handover.
- Define the procedure for evaluating a solution in a pilot.

### 13.2. What requires separate validation

The scope of CEF is the design and evaluation described in this specification. Its scope excludes the following claims and deliverables.

- A ready-to-use KPI library.
- A closed benchmarking system.
- A fully validated measurement architecture.
- Direct measurement of human agency, robustness, or threshold regimes.
- Reading cognitive cost from a single aggregate.

Expert judgment and interpretation remain essential to applying CEF.

### 13.3. Practical use

Designing measurements, reviewing decisions, and conducting pilots all call for several aligned indicators. Follow them from entry and reentry through handoff and routing to decision verification. A claim about an applicability threshold requires a separate check using data from the relevant scenario.

---

## Acknowledgments

The author thanks Andrey A. Shirokov, an analyst at YuLab, for helping verify the bibliography, and Nikolai A. Lukyanov, academic coordinator at YuLab, for assistance with final proofreading, academic presentation, and editing. The author also thanks Polina S. Yudina, general director of CoLaba42 LLC, and Oleg A. Kovalenko, director of the autonomous nonprofit Digital Region. Lipetsk, for providing infrastructure support during the work.

Advisory, editorial, and infrastructure support are acknowledged here. The individuals named hold no coauthorship role, and their contributions imply no endorsement of every claim.

---

## Sources

- ISO 9241-210 — Human-centred design for interactive systems
- ISO 6385 — Ergonomic principles in the design of work systems
- ISO 10075 — Ergonomic principles related to mental workload
- Hart, S. G. — NASA Task Load Index (NASA-TLX)
- Sweller, J. (1988). Cognitive Load During Problem Solving. Cognitive Science.
- Wickens, C. D. (2008). Multiple Resources and Mental Workload. Human Factors.
- Parasuraman, R. & Manzey, D. (2010). Complacency and Bias in Human Use of Automation. Human Factors.
- Risko, E. F. & Gilbert, S. J. (2016). Cognitive Offloading. Trends in Cognitive Sciences.
- Mark, G., Gudith, D., & Klocke, U. (2008). The Cost of Interrupted Work: More Speed and Stress. Proceedings of CHI 2008, 107–110. https://doi.org/10.1145/1357054.1357072
- Leroy, S. (2009). Why is it so hard to do my work? Organizational Behavior and Human Decision Processes.

---

---
