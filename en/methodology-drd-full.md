---
version: "2.0"
---

# Development · Research · Deployment (D-R-D)

## A Methodological Tool for an Integrated Research and Application Cycle

## 1. Status and Purpose of the Framework

D-R-D is a standalone methodological tool. It provides a framework connecting development, research, verification, deployment, and revision of a solution in one cycle.

D-R-D came out of work on a lean, pragmatic approach to implementing the HNF strategy. In HNF, it was used in product and environment design and in research on cognitive experience. Working on a useful solution made it possible to test design hypotheses under conditions of actual use. The approach applies to other areas of research, development, and deployment as well.

The framework is intended for situations in which a sufficiently supported base already makes a useful outcome possible, and some new hypotheses can be tested appropriately in a real cycle of use. D-R-D connects practical work and knowledge production while preserving their distinct evidential statuses.

D-R-D sets out how to move from supported knowledge to a bounded test of a new solution. Controlled deployment can begin when the test results provide sufficient grounds for it.

## 2. Definition

**D-R-D is a methodological tool structured as a framework. Build a useful implementation on a supported base, test new hypotheses in a bounded cycle in the intended context of use, and deploy or scale only after a separate decision proportionate to the evidence and risk.**

In brief:

> **Build on what is supported. Test new ideas in a bounded real setting. Deploy only after a separate decision. Update the knowledge base after every cycle.**

The formula imposes four requirements:

1. The practical outcome can be achieved without depending entirely on an unconfirmed hypothesis.
2. The research layer and stable working layer are kept separate.
3. A successful pilot still requires a distinct decision about deployment or scaling.
4. A completed cycle leaves a recoverable trace of what was tested, what was observed, what changed in the supported base, and what limitations remain.

## 3. What D-R-D Addresses

D-R-D addresses the fragmentation of research and application into disconnected processes:

- development creates a solution without recording testable hypotheses
- research generates knowledge outside the actual conditions of use
- deployment starts before evidence status and risk boundaries are established
- pilot findings remain local experience without becoming a reproducible basis
- handoffs between teams cause rework and loss of context
- a positive short-term effect takes the place of assessing durability and side effects

D-R-D keeps these processes in one cycle while giving them explicit boundaries.

<!-- visual-id: VIS-GLOBAL-B39980E37F -->
```mermaid
flowchart LR
    B["Supported base"] --> D["Useful development"]
    D --> E["Bounded hypothesis test"]
    E --> C["Decision based on evidence and risk"]
    C -->|supported in the stated context| P["Controlled deployment"]
    C -->|insufficient data| R["Refinement and a new cycle"]
    C -->|unsupported or risk unacceptable| X["Reject or stop"]
    P --> K["Update the supported base"]
    R --> B
    K --> B
```

## 4. Components and States of the Cycle

D-R-D distinguishes four related components. They describe different objects and can coexist. The working base records the supported grounds, a hypothesis is a testable claim, an experimental layer is a bounded part of the implementation, and a candidate for deployment is the status of a change after verification.

Validated knowledge, hypotheses, and useful implementation come together within one cycle. The working base delivers an outcome under known conditions. The hypothesis specifies what change may improve it and under which conditions. Useful implementation provides a setting for a bounded test while the validated part continues to perform its function.

### 4.1. Supported Working Base

The knowledge, methods, components, and constraints sufficient to produce a useful outcome at an acceptable risk in the stated context.

The level of evidence in a supported base is sufficient for a specific decision, scale, and class of consequences. It may change with the context.

### 4.2. Testable Hypothesis

An explicit assumption about a mechanism, effect, condition of applicability, or means of improvement. Separate the hypothesis from the already supported part of the solution and specify in advance what would support, limit, or refute it.

### 4.3. Bounded Experimental Layer

This is the part of the implementation in which the team tests its hypothesis within specified limits. The team specifies:

- the participants and processes in scope
- duration
- stopping conditions
- observable indicators
- side effects
- a route back to stable operation
- rules for handling data and consent

### 4.4. Candidate for Deployment

A change that has passed the specified check and still requires a separate deployment decision. Positive results from a local test provide grounds for that setting. Transfer to a different scale, context, or period requires further evidence.

The components are connected through a consistent set of change states:

| Change state | Entry condition | Permissible next outcome |
|---|---|---|
| Working base recorded | Stable outcome, constraints, and unacceptable risk identified | Hypothesis specified, or the cycle does not start |
| Hypothesis specified | Mechanism, observable effect, alternatives, and refutation criteria stated | Experiment admitted, returned for revision, or rejected |
| Experiment admitted | Scope, participants, data, responsibility, stopping, and rollback bounded | Local signal obtained or test stopped |
| Local signal assessed | Practical outcome, research inference, and uncertainty distinguished | Candidate for deployment, further testing, revision, or rejection |
| Deployment candidate reviewed | Evidence proportionate to risk, scale, and reversibility | Working practice, limited deployment, or rejection |
| Cycle closed | Knowledge base, constraints, risks, and decision trace updated | A new cycle if another question arises |

One project can contain multiple hypotheses and experimental layers. Record the state of each change separately.

## 5. Cycle Architecture

A full D-R-D cycle includes eight required operations in a managed sequence that allows returns. If the data are insufficient, risk changes, or a hypothesis is revised, go back to the relevant prior operation. Data collection, implementation changes, and checking constraints can run partly in parallel as long as roles and evidence status remain clear.

### 5.1. Defining a Useful Outcome

First identify a working outcome that must be attainable regardless of the research hypothesis. If a project only delivers a useful outcome once the hypothesis is confirmed, it may qualify as research or high-risk development. A full D-R-D cycle requires a useful outcome on a supported basis.

### 5.2. Recording the Supported Base

The team records:

- the knowledge and decisions underlying the stable part
- known constraints
- the boundary between supported grounds and assumptions
- elements that must be protected from experimental risk

### 5.3. Formalizing the Hypothesis

The hypothesis includes:

- expected mechanism
- observable effect
- conditions of applicability
- alternative explanations
- indicators of a negative or ambiguous result
- data requirements

### 5.4. Designing a Bounded Test

Embed a test in actual work only where methodologically justified and safe. A real context gives practical relevance. Research quality still depends on choosing the comparison and baseline in advance, naming factors that could distort interpretation, and setting limits on permissible inference.

### 5.5. Building and Running a Useful Implementation

The stable part delivers a working outcome. The experimental layer collects data with its status disclosed and keeps unverified changes inside the agreed scope.

### 5.6. Assessing Outcomes Separately

Assess separately:

- quality of the useful outcome
- support for or refutation of the hypothesis
- cycle cost
- side effects
- transferability
- reversibility
- quality of the knowledge accumulated

High product quality and support for the hypothesis require separate evidence. The working outcome must meet its own criteria even when the research signal is favorable.

For a solution intended for repeated use, assess initial achievement, maintenance, and recovery after a material change in conditions separately. Set sufficiency criteria and permissible costs before the test. Treat changes to the task and changes in the available assistance as distinct interventions.

### 5.7. Deciding the Status of the Change

Four outcomes are permissible:

1. **Confirm within the stated scope.**
2. **Continue testing.**
3. **Revise the hypothesis or solution.**
4. **Stop without deploying.**

### 5.8. Updating Knowledge and Starting Another Cycle

After the decision, update the supported base, constraints, risk map, documentation, and conditions for reuse. This turns local experience into an improved shared ability to act.

Return the grounds for unchosen approaches and conditions for reconsidering them to the knowledge base. An option that was refuted, one that was tested insufficiently, and one that was too costly under current conditions retain distinct assessments. For a practically significant alternative, specify how to recover its grounds, what resources a test would require, and what change in conditions would justify returning to it.

In the next cycle, a confirmed result becomes part of the working base within the limits of the test. If the next site differs in its equipment, personnel, or cost of error, transfer becomes a separate hypothesis. Each cycle advances useful deployment while clarifying which knowledge can support the next decision.

## 6. Transition Checkpoints

At each D-R-D checkpoint, participants use the test results from that stage to make a separate decision about whether to proceed.

| Checkpoint | Decision owner | Required artifact | Minimum condition for transition | Authority to stop |
|---|---|---|---|---|
| Start the cycle | Owner of the useful outcome | Description of the outcome and bounds of the working base | The stable part can deliver independently of confirmation of the hypothesis | Outcome owner and role responsible for risk |
| Admit the test | Research owner with the process owner | Bounded test plan and risk map | Test scope, data, responsibility, and rollback conditions are bounded | Process owner and role responsible for safety or ethics |
| Complete the test | Owner of the research inference | Log of observations, deviations, and limitations | Effect, context, uncertainty, and alternative explanations are distinguished | Independent reviewer where risk is material |
| Authorize deployment | Owner of the working standard or product | Deployment decision with grounds and dissent | Evidence matches the cost of error, scale, and reversibility | Risk owner and authorized body in regulated areas |
| Authorize scaling | Owner of operational scale | Transferability and operational capacity report | Other loads, system boundaries, and side effects have been tested | Operations owner and role responsible for safety |
| Close the cycle | Knowledge or documentation owner | Updated knowledge base, constraints, and decision trace | Decisions, data, and verification procedures can be recovered | Any required role when the necessary trace is missing |

Roles depend on the domain. Before each checkpoint, identify the decision owner, required participants, grounds for transition, veto authority, and recorded disagreements. Acceptance at a checkpoint requires access to the grounds and real authority to stop.

Participants who observe conditions of use must have an available way to report a discrepancy and obtain substantive review. At the checkpoint, determine whether it affects execution, the design of the solution, or the task definition. For an approved revision, identify the owner, required authority, and available resources.

## 7. Evidence States

Set the required level of evidence for the decision and its context. Explicitly distinguish the following statuses.

| Status | Permissible claim | Unsupported extension |
|---|---|---|
| Supported base | Sufficient for the current implementation | Universally true across contexts |
| Hypothesis | A testable assumption exists | The effect has been established |
| Local signal | An effect was observed in a bounded cycle | The effect is causal and transferable |
| Confirmation within the context | The conclusion is supported for stated conditions | Authorized at any scale |
| Deployment candidate | A separate deployment can be considered | Automatically incorporated into the working standard |
| Working practice | The solution is durable in stated operation | There are no delayed effects or dependencies |

As potential harm, irreversibility, and scale increase, require stronger evidence, independent verification, and monitoring of consequences.

## 8. Minimum Cycle Package

Each D-R-D cycle must leave at least nine artifacts:

1. Description of the useful outcome.
2. Bounds of the supported base.
3. Hypothesis record.
4. Bounded test plan.
5. Map of risks, data, and responsibilities.
6. Baseline and outcome indicators.
7. Log of observations and deviations.
8. Decision about deployment, continued checking, or stopping.
9. Update to the supported base and constraints.

Sensitive domains also require a rollback plan, independent review, ethics approval, and long-term observation.

## 9. Full Cost of the Cycle

Combining research and development can reduce delays and duplication. It also adds costs for observation, instrumentation, verification, coordination, and rollback. Assess leanness across the full cycle.

Account for the full cost of:

- developing the stable component
- running the experimental layer
- collecting and cleaning data
- verification and interpretation
- coordination among participants
- transferring context
- correcting errors
- returning to stable operation
- maintaining the new solution
- systematizing the acquired knowledge

D-R-D is justified when the combined benefit of an integrated cycle exceeds its full incremental cost and is achieved without unseen shifts of risk to users, employees, the customer, or the system’s future.

The cost of revision includes finding and testing alternatives, switching to the selected approach, learning, temporary losses in performance, and recovering stable operation. Compare a local correction with revision of higher-level premises. If available local improvements cease to meet requirements, reassess the grounds for a more costly transition. D-R-D stages organize the test. The level of revision specifies which part of the solution changes.

## 10. THM and ATD Profile for Systems That Depend on People

The general definition of D-R-D stands on its own. In Human-Native Corpus, THM and ATD supply an additional profile for projects where outcomes depend materially on human thinking, joint work, digital systems, and adaptation over time.

### 10.1. Full Cycle of Cognitive Work

A local speed gain alone is insufficient to establish success if any of the following increases:

- the cost of recovering context
- verification costs
- switching
- rework
- handoff losses
- dependence on an external system
- difficulty continuing independently

### 10.2. Decision Trace and Systematization Debt

The cycle must update the product and its decision trace: grounds, dependencies, constraints, versions, and means of verification. Otherwise each new cycle starts by reconstructing them and adds systematization debt.

### 10.3. Ownership and Recoverability

Formal participation and ownership of the decision are distinct. For critical changes, check who can:

- reconstruct the task definition
- explain the causal model
- verify the outcome
- propose an alternative
- change direction
- stop deployment
- continue if an external support fails

In distributed work, the profile traces who detects a material local condition, how it enters the shared model, and who can initiate revision. Evaluate preservation of these functions against participants’ known competence, time, access, and authority.

### 10.4. Adaptation Trajectory

Short-term compensation for load can sustain output and reduce knowledge transfer, independence, or the system’s ability to recover. D-R-D therefore distinguishes a local effect from the direction of adaptation over time.

Check the reserve of alternatives by assessing whether an approach is available before conditions change and whether it can be applied afterward. The protocol distinguishes maintaining a result under the previous conditions from recovering it through revision. Compare the costs of maintaining the reserve and transitioning to another approach with quality, recovery time, and subsequent operational capability.

### 10.5. Effects That Persist after Rollback

Reversing a change can leave consequences that prevent automatic return to the original state. The persistence of consequences after a change is sometimes called hysteresis. New dependencies, norms, losses of skill, or organizational workarounds can persist. For consequential interventions, verify technical rollback and assess the cost of functional recovery.

### 10.6. Groups and Roles Facing the Greatest Load

A positive average can conceal groups, roles, or process areas where load and risk increased. Analyze the highest-load groups and roles separately.

These checks extend D-R-D for a class of tasks. Since the framework applies across domains, other applications can use an appropriate profile.

## 11. Information-Intellectual Systems

Artificial intelligence (AI) is a technological component. An information-intellectual system (IIS) includes AI, data, memory, an interface, instructions, tools, rules, and an organizational process for use.

When using an IIS in D-R-D, record separately:

- source of the goal and criteria
- provenance of the data and outcomes
- human verification
- limits of autonomous action
- authority to redirect and stop
- handling of errors and escalation
- ability to reconstruct critical grounds
- fallback when the system is unavailable

Preservation of ownership, transfer of knowledge, and durability of the entire cycle require evidence beyond successful automation of the current operation.

Include a test in which the IIS operates normally and an essential task condition changes. Observe whether people detect the discrepancy, can revise the grounds for the decision, and can verify the result. A separate test with reduced assistance measures dependence on the support.

## 12. Real Context and Research Quality

Testing in a real context can improve practical relevance and reveal effects missed in a laboratory or isolated setting. It also introduces variability, factors that can distort interpretation, and limitations on causal inference.

D-R-D therefore holds two questions together:

1. **Does the solution work under the intended conditions of use?**
2. **What inference do the data allow?**

Some tasks call for a pragmatic test in the working environment. Others call for preliminary isolated research, laboratory validation, or a separate safety assessment. A preliminary isolated test can precede D-R-D and is required where testing in the intended context is not yet permissible. D-R-D itself begins with a useful stable layer and the ability to test a hypothesis safely in a bounded part of the intended setting. If such testing is fundamentally unavailable, the work remains preliminary research or separate validation.

## 13. Relationship to Other Human-Native Corpus Documents

D-R-D is methodologically independent. Its relationships to other documents depend on the function it serves.

| Document | Relationship to D-R-D |
|---|---|
| PLH | Can support early comparison and prioritization of initiatives before starting a D-R-D cycle. Teams can use it where it serves that purpose. |
| HNF | Sets human-compatible strategic requirements for outcomes and consequences. D-R-D organizes a verifiable path toward implementation. |
| HNA | Can use D-R-D to adjust and deploy a bounded change in an existing environment. |
| HND | Can use D-R-D to test design hypotheses while building or redesigning a solution. |
| HNF Program | Coordinates multiple D-R-D cycles when changes are at program scale. |
| THM and ATD | Supply an additional profile for evaluating cognitive cost, adaptation, ownership, and recoverability in relevant projects. |

Each document retains its own function, and D-R-D can be used where the relevant work calls for it.

## 14. Areas of Strong Applicability

D-R-D is especially suitable when:

- a useful outcome is already possible on a supported base
- the hypothesis depends on how the system behaves in practice
- the experimental layer can be bounded and observed
- stopping and rollback are possible
- deployment can proceed in stages
- knowledge from one cycle can improve later cycles
- separating research and practice is costly

Typical areas include:

- digital products and services
- production processes
- organizational change
- education
- engineering design, development, and materials testing
- service models
- government and social pilots
- applied research under observable conditions of use, including studies involving users
- IIS deployment

## 15. Areas of Limited Applicability

A different approach is preferable when:

- the useful outcome depends entirely on an unconfirmed hypothesis
- potential harm is high enough to rule out experimentation in the real environment
- verification requires strict isolation
- informed consent or data protection cannot be secured
- the outcome is irreversible
- exposure cannot be bounded
- the project has no research uncertainty and calls for ordinary implementation
- the research layer serves only to obtain formal status

## 16. Common Application Errors

### 16.1. Pilot as Concealed Deployment

An experiment reaches actual participants without a defined boundary, stopping conditions, or a separate deployment decision.

### 16.2. Substituting Metrics for a Hypothesis

The team collects metrics without stating a mechanism, alternative explanations, or the inference the data can support.

### 16.3. Substituting Feedback for Research

User feedback is useful. Establishing an effect or a causal relationship may require different evidence.

### 16.4. Treating the Practical Outcome as a Formality

A project is called applied even though its working outcome depends entirely on the research result.

### 16.5. Automatic Scaling

Local success is extended to a different context, load, or group without another check.

### 16.6. Losing Negative Results

Failed hypotheses go unrecorded, so other teams repeat the same cycles.

### 16.7. False Leanness

Running development and research concurrently is counted as a saving without accounting for data, verification, coordination, rollback, and maintenance costs.

## 17. Cycle Assessment

D-R-D assesses the cycle on several independent dimensions.

| Dimension | Primary measure |
|---|---|
| Practical outcome | Quality, usefulness, safety, and fulfillment of commitments |
| Research outcome | Degree of support for the hypothesis and limits of permissible inference |
| Cost | Full cycle cost, including observation, verification, handoffs, and rollback |
| Transferability | Durability of the outcome under changes in context, load, and participants |
| Side effects | Unintended effects and distribution of benefits and costs |
| Reversibility | Possibility and cost of returning to a stable state |
| Ownership | Ability of accountable participants to understand, verify, and redirect the decision |
| Knowledge gained | Quality of the update to the supported base and reproducibility of the next cycle |

Report these dimensions separately. A single aggregate can conceal a critical failure of safety, reversibility, or evidence.

In a longitudinal check, supplement the initial outcome with its duration and the time and full cost of recovery after a change of conditions. For a revised solution, record the level changed, the alternative used, and whether it was available before the transition.

## 18. Comparison with Related Traditions

D-R-D brings together elements of several established research and application traditions.

| Tradition | Reference | Shared element | Specific requirement of D-R-D |
|---|---|---|---|
| Use-inspired research | Stokes, 1997 | Knowledge and use both matter | A working base, bounded testing, and separate deployment authorization |
| Design Science Research | Hevner et al., 2004 | Producing knowledge by creating and evaluating an artifact | A distinction between stable and experimental layers |
| Action Research | Lewin, 1946 | Knowledge is formed while changing practice | A useful outcome is required and each transition has an evidence status |
| Action Design Research | Sein et al., 2011 | Joint development of an artifact and research knowledge | A separate checkpoint for deployment and scaling |
| Design-Based Research | Design-Based Research Collective, 2003 | Theory is refined through design in a real setting | The proposal applies across domains, including education |
| Effectiveness-Implementation Hybrid Designs | Curran et al., 2012 | Testing effects and implementation at the same time | Application beyond clinical research and a required stable layer |
| Pragmatic Trials | Loudon et al., 2015 | Testing under the intended conditions of use | D-R-D permits several study designs, including trials |
| Learning Health Systems | Institute of Medicine, 2013 | Practice systematically produces data for improvement | D-R-D can be applied to a single cycle with the infrastructure that cycle requires |
| Lean Startup | Ries, 2011 | Iteration through building, measuring, and learning | Stronger protection of baseline quality and separate authorization for deployment of a change that has sufficient grounds |
| Adaptive Management | Holling, 1978 | Management through successive actions and learning | Explicit distinction among the supported base, a hypothesis, and a deployment candidate |
| Concurrent Engineering | Winner et al., 1988 | Parallel design, testing, and production preparation | An epistemic structure and mandatory updates to knowledge |

## 19. Distinct Contribution

D-R-D draws on learning by doing, research in real-world settings, and iterative development.

The method brings together the following requirements for the team’s work.

- a useful outcome on a supported base
- explicit separation of the experimental layer
- testing new ideas within a bounded real cycle
- distinct deployment and scaling decisions
- evidence proportionate to risk
- mandatory reversibility where needed
- updates to the supported base after each cycle
- assessment of full cost and delayed consequences

This combination requires testing across domains. Cross-domain applicability is currently a methodological proposal requiring empirical evidence.

## 20. Brief Examples

### 20.1. Digital Product

A stable interface continues to perform its primary function. A new IIS feature is enabled for a limited group, with a provenance log for its outputs, manual verification, and the ability to disable it. Expansion requires a separate decision after assessing quality, errors, verification load, dependency, and users’ ability to continue without the feature.

### 20.2. Educational Program

The core program uses tested instructional elements. Several groups try a new feedback format, with separate assessments of outcomes, teachers’ workload, differences between participants, and how long the effect lasts. Participant satisfaction alone does not establish that participants have learned how to perform the task.

### 20.3. Production Process

The production line retains its supported operating procedure. A new sequence of operations is tested in a bounded part of the line, with criteria for quality, safety, time, rework, and recovery after failure. Scaling follows assessment of average gains and high-risk deviations.

Suppose a test confirms the benefit of a new sequence on one line and with one material. The team adds the sequence, quality criteria, and rollback procedure to the working base within the tested conditions. A different material calls for a separate hypothesis. Processing conditions change, so the possibility of transfer is tested in the next bounded cycle. The first result lets the team retain the improvement already obtained and plan the second test more precisely.

### 20.4. Organizational Change

A new decision process is tested in one area. Alongside speed, assess decision quality, returns to earlier steps, handoff losses, clarity of responsibility, and the team’s ability to reconstruct the grounds for a decision independently.

## 21. Public Formulation

> **D-R-D is a methodological tool structured as a framework for a connected cycle of developing a useful outcome, testing new hypotheses within a bounded setting, and deploying in a controlled way. Build the stable part on a supported base. Set explicit boundaries and stopping conditions for the experimental layer. Make a separate deployment decision after a positive pilot. Update knowledge and the conditions for the next decision after each cycle.**

## 22. Practical Formula

> **Require a working outcome. Mark the hypothesis. Bound the experiment. Decide deployment separately. Update knowledge.**

## 23. Evidence Status and Validation Program

D-R-D has strong conceptual precedents and draws on established research and application traditions. The integrated tool requires its own full empirical validation.

Testing D-R-D requires comparative pilots that assess:

- speed and cost of reaching a useful outcome
- quality of the research inference
- share of hypotheses that progressed to deployment in error
- time from signal to management decision
- frequency of returns and rework
- quality of transfer across teams and settings
- accumulation of reproducible knowledge
- side effects and delayed consequences

The framework is a **conceptually and methodologically grounded tool with an open program of operational and empirical validation.**

## 24. References

1. Stokes, D. E. (1997). *Pasteur’s Quadrant: Basic Science and Technological Innovation*. Brookings Institution Press.
2. Simon, H. A. (1996). *The Sciences of the Artificial* (3rd ed.). MIT Press.
3. Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design Science in Information Systems Research. *MIS Quarterly, 28*(1), 75–105.
4. Sein, M. K., Henfridsson, O., Purao, S., Rossi, M., & Lindgren, R. (2011). Action Design Research. *MIS Quarterly, 35*(1), 37–56. https://doi.org/10.2307/23043488
5. Lewin, K. (1946). Action Research and Minority Problems. *Journal of Social Issues, 2*(4), 34–46. https://doi.org/10.1111/j.1540-4560.1946.tb02295.x
6. Design-Based Research Collective. (2003). Design-Based Research: An Emerging Paradigm for Educational Inquiry. *Educational Researcher, 32*(1), 5–8. https://doi.org/10.3102/0013189X032001005
7. Curran, G. M., Bauer, M., Mittman, B., Pyne, J. M., & Stetler, C. (2012). Effectiveness-Implementation Hybrid Designs. *Medical Care, 50*(3), 217–226. https://doi.org/10.1097/MLR.0b013e3182408812
8. Loudon, K., Treweek, S., Sullivan, F., Donnan, P., Thorpe, K. E., & Zwarenstein, M. (2015). The PRECIS-2 tool: designing trials that are fit for purpose. *BMJ, 350*, h2147. https://doi.org/10.1136/bmj.h2147
9. Institute of Medicine. (2013). *Best Care at Lower Cost: The Path to Continuously Learning Health Care in America*. National Academies Press. https://doi.org/10.17226/13444
10. Holling, C. S. (Ed.). (1978). *Adaptive Environmental Assessment and Management*. Wiley. ISBN 9780471996321.
11. Ries, E. (2011). *The Lean Startup*. Crown Business.
12. Winner, R. I., Pennell, J. P., Bertrand, H. E., & Slusarczuk, M. M. G. (1988). *The Role of Concurrent Engineering in Weapons System Acquisition*. Institute for Defense Analyses, Report R-338.
13. THM — Think Horizons Model. Human-Native Corpus.
14. ATD — Adaptation Threshold Dynamics and Systemic Effects of Distributed Cognition. Human-Native Corpus.
