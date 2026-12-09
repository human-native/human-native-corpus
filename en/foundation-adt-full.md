---
version: "3.0"
---

# Adaptation Threshold Dynamics and Systemic Effects of Distributed Cognition

**Purpose.** Adaptation Threshold Dynamics (ATD) describes adaptation to complexity in terms of how a cognitive system and the system of cognition that supports it change in response to increases in complexity, speed, interconnectedness, uncertainty, and coordination costs.

**Subject of analysis.** ATD studies distributed cognition flow: individuals and groups solve problems with the support of institutions, digital environments, documents, procedures, interfaces, and information-intellectual systems (IIS). The primary unit of analysis is a node’s work episode within that flow (§1.1). What matters is the volume and sequence of coordinated operations, who owns the model of dependencies, and whether the decision can be reconstructed.

**Core distinction.** Closing the gap between pressure and capacity at a functional level is distinct from agency-preserving adaptation. A system can restore output and coordination through external ownership of orchestration even as people lose the ability to frame the problem, build a model, and redirect the decision.

**Theoretical basis.** The Think Horizons Model (THM) provides the underlying model of individual cognitive mechanics. ATD uses a narrow bridge between the individual and system levels, carrying over only part of THM's mechanics.

**Status of claims.** The document distinguishes observed data, analytical reconstructions, latent states, and synthetic scenarios. The formulas in Part I specify the structure of relationships in the model without treating them as universal statistical laws.


## Abstract

ATD treats large human systems as distributed systems of cognition in which substantive work, adaptation, coordination, context recovery, and debt servicing compete for shared cognitive capacity. Its basic resource architecture is defined in terms of **total cognitive demand** (`D_cog`) and the **resource capacity of the system of cognition** (`K_cog`).

ATD advances a testable hypothesis linking individual decision mechanisms to changes at the level of the system of cognition. Research on individual mechanisms supplies evidence for particular links. Testing the model as a whole requires assessing what their combination explains, including relationships across levels. Direct measures cover only a subset of the variables. Long-term trajectories depend on the scenario assumptions.

The effective dynamic layer distinguishes **baseline pressure in the working environment** (`CDI_base`) from **effective pressure** (`CDI_effective`) after accounting for systematization debt (`SysDebt`), the coordination tax, verification, dependency, and valid orchestration compression. **Effective available capacity** (`K_effective`) denotes the actually available portion of resource capacity, while the **functional gap** (`Gap_effective`) is the difference between pressure and available capacity on a common scenario scale.

**Orchestration order** (`N`) is defined as the order of coordination of a flow of interdependent decisions of the preceding order (`N−1`). An increase in the number of decisions at one order does not automatically create the next order of coordination. A valid transition `N → N+1` requires dependency coverage, coherence, predictable implementation, sound decomposition, reduced rework, and independent reconstruction.

The model distinguishes human ownership, shared ownership, and ownership by an external IIS. Expanding adaptation increases the ability to sustain a higher order. Eroding adaptation reduces practice, ownership, and recoverability, even when local output temporarily increases.


## Map of Evidentiary Status


Table 1. Evidentiary statuses across ATD.

| Status | Includes | Permissible claim | Impermissible interpretation |
|---|---|---|---|
| Formal architecture | ATD definitions, relations, and criteria | Model structure and measurement requirements | An empirically estimated law |
| Observed | Events, workloads, delays, rework, outcomes | A specific signal in a defined sample | Direct measurement of ATD as a whole |
| Analytically reconstructed | Composites for the Cognitive Density Index (CDI), the Cognitive Workforce Capacity Index (CWCI), and `SDI_obs`, together with retrospective reconstruction | A transparent diagnostic construction | A natural physical unit |
| Latent | `CDI_effective`, `K_effective`, ownership, human agency, valid transfer | A theoretical state approximated through criteria | A directly observable quantity |
| Synthetic | Future trajectories, `N+2/N+3`, the ensemble, and stress tests | A conditional output of a specified implementation | A calendar or probabilistic forecast |

No claim is made to direct measurement of order `N` or human agency, scenario probabilities, an exact date for `N+2/N+3`, universal `N+3 / N−2` boundaries, or the complete causal cascade.

Status applies not only to the variable name but also to its particular implementation and time interval. For example, historical `CDI_effective` may be analytically reconstructed, its internal effective state remains latent, and its future trajectory is synthetic.


**P11g8 measurement rule.** A latent construct receives empirical support through a predefined vector of observable criteria, rather than by relabeling a single proxy as a direct measurement. `N`, valid transfer, ownership, agency, and recoverability require independent criteria, temporal sequencing, and tests of reconstruction or performance without the original support. The complete protocols appear in measurement appendix P11g8.


## Keywords

distributed cognition; system of cognition; adaptation to complexity; expanding adaptation; eroding adaptation; agency-preserving adaptation; cognitive density; effective pressure; cognitive capacity of the system of cognition; effective available capacity; systematization debt; adaptation threshold; functional gap; orchestration order; valid order transfer; decision ownership; human agency; external dependency; independent reconstruction; hysteresis; heavily loaded node; context handoff; rework; IIS augmentation; IIS substitution.


## Abbreviations and Variables

```formula-note
D_cog = W_task + W_adapt + W_coord + W_recovery + W_debt

This formula is a heuristic architecture of total cognitive demand; it does not assert that the channels are directly measurable and additive.
```


Table 2. Registry of ATD's main variables.

| Family | Symbol | Meaning | Limitation |
|---|---|---|---|
| Resource | `D_cog` | Total cognitive demand | Heuristic architecture |
| Resource | `K_cog` | Resource capacity of the system of cognition | Not measured on a single scale |
| Resource | `W_task` | Substantive work | Component of `D_cog` |
| Resource | `W_adapt` | Adaptation work | Component of `D_cog`, not a separate stock |
| Resource | `W_coord` | Coordination and context handoff | Component of `D_cog` |
| Resource | `W_recovery` | Context recovery and correction | Component of `D_cog` |
| Resource | `W_debt` | Servicing `SysDebt` | Component of `D_cog` |
| Threshold | `E_CDI_norm` | Normalized proxy for effective pressure | A common analytical scale only |
| Threshold | `K_cog_norm` | Normalized proxy for `K_cog` | Not a direct measurement |
| Threshold | `rho_ATD` | Relative proximity to the threshold region | Only after normalization |
| Effective | `DigitalFlow` | Origins of the digital flow | A decomposition, not CDI |
| Effective | `CDI_base` | Baseline environmental pressure | An operationalization architecture |
| Effective | `CDI_effective` | Pressure actually operating | Latent analytical proxy for demand |
| Effective | `K_effective` | Actually available portion of `K_cog` | Not a second resource |
| Effective | `Gap_effective` | Difference between pressure and capacity | Scenario diagnostics on a common scale |
| Orchestration | `N` | Orchestration order of `N−1` decisions | A system-level construct |
| Orchestration | `ValidTransfer` | Valid transfer `N → N+1` | A criterion-based latent function |
| Agency | `ownership` | Actual ownership of the cycle | A functional construct, not a job title |
| Agency | `agency` | Source of choice and responsibility | Human agency, a latent construct |
| Agency | `external_dependency` | Intensity of unrecoverable dependency | A dimensionless index, not a share |
| Debt | `SysDebt` | Systematization debt | A dynamic mediator |
| Observed | `CWCI` | Proxy for human cognitive work capacity | Not a direct measurement of `K_cog` |
| Observed | `SDI_obs` | Observed shock density | A surface trace of fragility |

# Part I. ATD Mechanics


## 1. Unit of Analysis and the System of Cognition


### 1.1. Primary Unit of Analysis

The primary unit is a working episode of a specific cognitive node within a comparable window, linked to a task version, a position in the distributed flow, available supports, and the systemic consequences of the outcome.


Table 3. ATD's primary unit of analysis.

| Component | Meaning | Limitation |
|---|---|---|
| Cognitive node | An individual or group | Does not establish a permanent level of “strength” |
| Working window | Aggregation period | Windows of different lengths require comparability checks |
| Task version | Problem formulation, constraints, criteria | A change in the frame creates a new unit |
| Position in the flow | Dependencies and cost of error | A job title does not replace analysis |
| Decision trace | Model, rule, verification | A document does not guarantee a strong trace |
| Ownership architecture | Who frames, models, and redirects | Approval is not equivalent to ownership |

### 1.2. Cognitive System and System of Cognition

A **cognitive system** is the execution contour: a cognitive agent or a distributed cognitive system that performs intellectual work, retains a working model, verifies the result, and produces a trace. A **distributed cognitive system** denotes a stable carrier of joint cognitive work distributed among people, IIS-based supports, roles, and artifacts. A **system of cognition** enables that work through people, roles, procedures, interfaces, documents, environmental memory, verification protocols, and IIS-based supports.

The threshold is a property of the system of cognition. Including an external element in that system does not imply that humans retain decision ownership: the external contour may be a tool, a joint participant, or the actual functional owner of orchestration.

Bounded rationality and cognitive load theory explain why local resources for processing information and constructing schemas are finite. The theory of organizations as information-processing systems and research on organizational memory support extending this reasoning to a distributed system of cognition. Its effective capacity depends on individual capabilities, the structure of coordination, access to a shared trace, and the cost of recovering context.


### 1.3. Local Adaptation Vector and System-Level Resultant

Adaptation to complexity is a neutral general process. Each local episode may have:

- an expanding vector: the available range of modes, ability to sustain them, and recoverability increase;
- an eroding vector: practice, ownership, or the available range decreases;
- a mixed vector: local function improves while another property is lost;
- an indeterminate vector: the data are insufficient for classification.

The system-level resultant is not a simple average. It is determined by the distribution of local vectors, taking into account node criticality, systemic weight, dependencies, duration, reversibility, and the ability to propagate consequences. ATD's empirical curves observe environmental pressure and the aggregate trace of the response, rather than directly observing the direction of each local episode.


### 1.4. Variable Levels and Scales of Description

`D_cog / K_cog` belong to the resource architecture. CDI composites are proxies. `CDI_effective`, `K_effective`, ownership, human agency, and valid transfer are latent states. Future trajectories are synthetic outputs.

Coefficients do not transfer automatically between individuals, organizations, and macrosystems. Each scale requires a separate adapter specifying the decision unit, dependencies, owner, cost of error, form of the trace, and available observations.


## 2. Nested Cycles, External Support, and the Trace

**Artificial intelligence (AI)** denotes the technological basis in this model: models and methods for processing, analysis, and generation. An **IIS** is a working external contour combining AI, data, memory, interfaces, instructions, tools, access rights, and task-execution rules. An IIS is not treated as an independent human cognitive agent and does not have its own motivational contour in the human sense; goals and criteria come from people, developers, the organization, and the process. Extended cognition and cognitive offloading show that moving operations into an external contour is a normal mechanism of human cognition. Research on generative AI and OECD 2026 show that externally supported performance can improve without an equivalent increase in internal ability. ATD therefore assesses not IIS use itself but the preservation of goals, understanding, verification, independent reconstruction, redirection, and responsibility.


Figure 1. Nested thinking cycle, external support, and trace formation.

```mermaid
flowchart LR
    S["Signal"] --> T["Task version"]
    T --> C["Context"]
    C --> A["Action / child cycle"]
    A --> V["Verification"]
    V --> R["Result"]
    R --> TR["Trace"]
    TR --> NXT["Next cycle"]
    A --> EXT["External support"]
    EXT --> V
```

Nesting of operations is not equivalent to orchestration order. Many child cycles may run quickly while remaining uncoordinated.

External support becomes part of the parent cycle only after verification and integration. A strong trace makes it possible to reconstruct the goal, grounds, constraints, alternatives, verification, and conditions of applicability. Coherent text without such recoverability remains a weak trace.


## 3. Distributed Flow, Context Handoff, and Ownership

What is handed off in a distributed system is a model at a particular stage of assembly: its goal, dependencies, constraints, grounds for verification, risks, and potential for further modification.

Actual ownership is manifested in the ability to:

1. formulate the problem;
2. construct a working model;
3. develop alternatives;
4. choose a trajectory;
5. substantively reject or redirect a decision;
6. accept its consequences;
7. independently reconstruct its grounds.


Table 4. Criteria for actual decision ownership.

| Role | Function | Ownership |
|---|---|---|
| Execution | An operation within a given frame | No |
| Verification | Checking part of the result | Insufficient |
| Formal approval | Acceptance without reconstruction | No |
| Shared ownership | Participation in framing, modeling, and redirection | Shared |
| Full ownership | Retention of the full cycle and its consequences | Yes |


## 4. Domain Breadth, Depth, and Flattening

Domain breadth reflects the set of recognizable objects and operations. Domain depth is the ability to see connections, constraints, exceptions, and the consequences of change.

Increasing breadth without depth creates a false sense of accessibility. Flattening of the domain model increases the risk of transfer errors, weak traces, and rework.

```formula-note
DomainDepth ≠ OrchestrationOrder(N)
```

A reduction in domain depth decreases the likelihood of independently assembling and verifying a model of order `N`, but the order itself is determined by coordination of the flow of interdependent decisions.


## 5. Systematization Debt

`SysDebt` arises when changing reality and decisions are not converted promptly into stable, verifiable, transferable models. The system pays repeatedly through search, reconstruction, handoff loss, rework, and verification.

Research on organizational memory, documentation decay, and discrepancies between prescribed work and actual practice supports particular forms of repeated context reconstruction. `SysDebt` is broader than documentation debt: it encompasses the entire accumulated gap between changed working reality and stable models, traces, rules, and methods of handing off decisions.


Figure 2. How incomplete adaptation accumulates systematization debt and increases pressure.

```mermaid
flowchart TD
    A["Increasing complexity"] --> B["Substantive and adaptation cycles"]
    B --> C["Unfinished substantive work"]
    B --> D["Incomplete adaptation"]
    C --> E["Incomplete capture of results and rework"]
    D --> E
    D --> F["Workarounds and dependency"]
    E --> G["Accumulated systematization debt increases (SysDebt ↑)"]
    F --> G
    G --> H["Effective cognitive pressure increases (CDI_effective ↑)"]
    G --> I["Effective available capacity decreases (K_effective ↓)"]
```

```formula-note
ΔSysDebt(t) =
UnstructuredChange(t)
+ HandoffLoss(t)
+ ReconstructionCost(t)
+ Rework(t)
- EffectiveSystematization(t)
```

This is a map of flows, not a ready-made additive metric. Effective systematization should reduce the future cost of search, handoff, recovery, and revision.


## 6. Adaptation Threshold, Effective Dynamics, and Orchestration Order


### 6.1. Resource Architecture

`D_cog` specifies total demand, while `K_cog` specifies available capacity. Adaptation work consumes the same resource as substantive activity. The threshold takes the form of a gradient: as demand approaches capacity, the costs of errors, recovery, and coordination increase.


### 6.2. DigitalFlow and Baseline Pressure

Recent reviews describe information overload as a multilevel phenomenon: workload is shaped not only by the volume of messages reaching an individual but also by platform architecture, interruption frequency, delivery modes, and the organization of the digital environment. In ATD, this supports interpreting `DigitalFlow` as a producer of additional work across the full cycle, rather than a neutral information-delivery channel.

```formula-note
DigitalFlow(t) =
NativeCreation(t)
+ LegacyMigration(t)
+ Replication(t)
+ MachineGeneration(t)
```

```formula-note
CDI_base(t) =
w1·NativeCreation(t)
+ w2·LegacyMigration(t)
+ w3·ActiveConnectivity(t)
+ w4·UpdateVelocity(t)
+ w5·CoordinationDemand(t)

w2 < w1
```

Flow is not equivalent to pressure. Active connectivity, update velocity, and coordination demand matter more than passive storage. `Replication` and `MachineGeneration` need not enter `CDI_base` as separate linear terms: their effects may operate through active connectivity, update velocity, coordination demand, and verification cost. Machine generation creates not only output but also a workload of selection, correction, and integration. Exact weights and channels are calibrated by domain.


### 6.3. Average and High-Load Contours

```formula-note
CDI_mean(t)
CDI_high_load(t)
```

The high-load contour represents decision centers and nodes in the heavy tail. The tail multiplier is not a universal constant.


### 6.4. Effective Pressure

```formula-note
CDI_effective(t) =
F_CDI(
    CDI_base,
    SysDebt,
    CoordinationTax,
    VerificationCost,
    ExternalDependency,
    RegressionEffects,
    ValidOrchestrationCompression
)
```

Baseline pressure, debt, the coordination tax, verification, dependency, and the consequences of regression increase `CDI_effective`. Valid orchestration compression reduces the recurring cost of coordination.

Dependency, regression, and valid transfer may operate simultaneously through pressure and capacity. These are two distinct mechanical channels, not permission to count the same observed loss twice automatically. Every numerical implementation must include an explicit overlap map and controls against double counting.


### 6.5. Effective Available Capacity

Tainter's work and more recent dynamic models of social complexity show that maintaining growing complexity may require an increasing share of resources and yield diminishing marginal returns. ATD considers a possible mechanism for this decline. As the costs of coordination, verification, context recovery, and servicing systematization debt rise, they reduce the effective available capacity of the system of cognition (`K_effective`).

```formula-note
K_effective(t) =
F_K(
    K_cog,
    ValidTransfer,
    Ownership,
    Agency,
    SysDebt,
    ExternalDependency,
    Regression,
    VerificationCost
)
```

Effective available capacity (`K_effective`) characterizes the actually available portion of the resource capacity of the system of cognition (`K_cog`). Ownership and human agency affect this capacity through the functions of maintaining practice, detecting material conditions, carrying out independent reconstruction, checking applicability, and redirecting decisions. These functions may be distributed among participants and external supports.

Their importance becomes apparent both in continued work and when conditions change. A system can maintain output through external ownership while reducing access to independent verification and methods of revision. If lost functions are not compensated for, environmental change may reveal a limitation that was invisible in current results.

Assessment of effective available capacity applies to specified tasks, conditions, and time intervals. Opportunities for future restructuring are considered separately in terms of access to the relevant functions and ways of acting. Describing them does not create a second independent resource or imply that they can be added numerically to current capacity.

Assessing changes in available capacity requires identifying who or what carries that capacity. A distributed configuration may perform better even when individuals do not acquire the corresponding ability. Failure to acquire that ability does not establish a loss of previously mastered operations. Assessment of change distinguishes joint performance, individual learning, and preservation of baseline abilities. The same functional effect is not counted again as an independent change in capacity, ownership, and agency.


### 6.6. Two Forms of Threshold Diagnostics

Research on critical transitions supports nonlinearity and the possibility of a gradual loss of recoverability before a regime shift. This bridge does not automatically make ATD indicators universal early-warning signals; it supports a narrower proposition: the adaptation threshold should be modeled as a gradient region of changing stability rather than a single fixed boundary.

```formula-note
rho_ATD(t) = E_CDI_norm(t) / K_cog_norm(t)
```

```formula-note
Gap_effective(t) = CDI_effective(t) - K_effective(t)
```

- `Gap_effective > 0`: capacity is insufficient;
- `Gap_effective ≈ 0`: the gradient region;
- `Gap_effective ≤ 0`: the functional gap is closed.

`rho_ATD` provides relative diagnostics of the basic resource position; `Gap_effective` describes difference dynamics in the effective layer. There is no automatic algebraic conversion between them because the denominator of `rho_ATD` refers to normalized `K_cog`, whereas `Gap_effective` uses `K_effective`. Closing the gap does not imply preservation of human agency.


Figure 3. Comparing cognitive demand, available capacity, and the adaptation gap.

```mermaid
flowchart LR
    D["Total cognitive demand (D_cog)"] --> NORM["Conversion to a common scale (normalization)"]
    K["System cognitive capacity (K_cog)"] --> NORM
    NORM --> RHO["Proximity of demand to capacity (rho_ATD)"]
    BASE["Baseline environmental pressure (CDI_base)"] --> ECDI["Effective cognitive pressure (CDI_effective)"]
    K --> KE["Effective available capacity (K_effective)"]
    ECDI --> GAP["Effective functional gap (Gap_effective)"]
    KE --> GAP
```

### 6.7. A Narrow Bridge to THM

```formula-note
N_depth_actual ≠ OrchestrationOrder(N)
```

`N_depth_actual` describes the actual depth of a particular solution in THM. In ATD, `N` describes the system-level order of coordination of a flow of decisions.

The permissible bridge is:

```text
A sustained decline in N_depth_actual
→ reduces the likelihood of independently assembling,
verifying, and retaining orchestration of order N
```


### 6.8. Orchestration Order `N`

```formula-note
N is the order of coordinated orchestration
of a flow of interdependent N−1 decisions.
```

A model of order `N` must cover dependencies, maintain coherence, enable predictable implementation, reduce rework, and decompose the outcome back into a flow of `N−1` decisions.

```formula-note
Σ Decisions(N) ≠ Decision(N+1)
```


Figure 4. Orchestration order and decision decomposition.

```mermaid
flowchart LR
    A1["N−1 decision"] --> N["Model of order N"]
    A2["N−1 decision"] --> N
    A3["N−1 decision"] --> N
    N --> C["Dependency coordination"]
    C --> D["Decomposition"]
    D --> B["N−1 execution flow"]
```

### 6.9. Valid Order Transfer

```formula-note
ValidTransfer_N→N+1 =
F_T(
    DependencyCoverage,
    InternalCoherence,
    ImplementationPredictability,
    DecompositionQuality,
    ReworkReduction,
    IndependentReconstruction
)
```

Valid transfer differs from coherent text, a quick answer, imitation of an expert form, scaling up operations of the current order `N`, and approving a completed result without reconstruction.


### 6.10. Ownership and Human Agency

**Ownership of the decision process** (`ownership`) characterizes which participant or contour actually retains the dependency model, execution process, and verification of the outcome. **Human agency** (`agency`) describes the human capacity to be a source of intention, choice, redirection, and responsibility.

Functional external ownership may be implemented by an information-intellectual system. This description concerns the organization of execution and does not attribute human, moral, or legal agency to an IIS. Ownership and agency are analytically distinct; changes in them may be interrelated.

**Agency preservation** (`AgencyPreservation`) is considered through access to problem framing, alternative generation, redirection, independent reconstruction, and responsibility for consequences. The formal expression brings these functions together to describe the preservation of human participation in decisions.

```formula-note
AgencyPreservation(t) =
F_A(
    ProblemFraming,
    AlternativeGeneration,
    RedirectionCapacity,
    IndependentReconstruction,
    ConsequenceOwnership
)
```

The functional contribution of human agency depends on a participant's ability to recognize material conditions, develop and compare options, return constraints to the shared model, and initiate revision of a decision. The interaction structure may limit this contribution even when individual competence is preserved. Access to information, resources for participation, authority, and actual consideration of proposed changes all matter.

The quality of participation includes well-founded delegation. It appears in the ability to compare one's own and external capabilities with task requirements, check those assessments against results, and revise the allocation of operations. Formal authority to approve a decision or a participant's subjective confidence does not establish that these functions are preserved. Their performance is assessed within the participant's role and available resources.

Descriptions of delegation distinguish substantive operations from the functions of planning, monitoring, and evaluation. Different combinations of these functions may produce similar current output while preserving different opportunities for verification and subsequent restructuring. The mechanisms underlying this distinction are developed in THM §31.

One proposed channel of this influence is the preservation of a reserve of alternatives. In the bridge from THM, this term denotes available ways of solving a problem and grounds for constructing them that may become useful when conditions change. The reserve includes different approaches and partial models; their degree of verification and readiness for use are established separately.

Its systemic value depends on whether it expands the responses available to change and can be used at an acceptable transition cost. The number of options alone does not determine this value. Several solutions may depend on the same implicit assumption and lose applicability simultaneously. Human agency is considered one source of alternative generation and preservation; work organization and external supports may also support their production and verification.

Within the reserve, a distinction is made between the diversity of developed options, access to methods for reconstructing and verifying them, and their usefulness under changed conditions. Its adaptive value depends on differences in the grounds of the approaches, access to their carriers, and the feasibility of a transition accounting for the full cost of change. Agency contributes to forming the initial differences, substantively checking them, and bringing suitable alternatives into use.


Figure 5. Three ways of distributing ownership of the decision process.

```mermaid
flowchart TD
    TASK["Problem and decision flow"] --> H["A human independently retains and directs the decision (human ownership)"]
    TASK --> J["A human and an external intellectual contour jointly retain the decision (shared ownership; IIS)"]
    TASK --> AI["An external intellectual contour retains the decision architecture (external IIS ownership)"]
    H --> H1["The human constructs, verifies, and redirects the model"]
    J --> J1["The external contour supports the model, which the human can reconstruct"]
    AI --> A1["The external contour retains dependencies and the decision process; the human approves or executes"]
```

### 6.11. Expanding and Eroding Loops


Figure 6. The expanding loop: valid transfer increases available capacity.

```mermaid
flowchart LR
    A["Stable transfer of a solution to a higher order (ValidTransfer N→N+1)"] --> B["Rework and coordination losses decrease (rework ↓)"]
    B --> C["Free capacity increases"]
    C --> D["Practice at the higher order increases"]
    D --> E["Effective available capacity increases (K_effective ↑)"]
    E --> A
```


The eroding loop describes a proposed reduction in previously available functions. Testing it requires distinguishing failure to acquire a new skill, a short-term decline in independent performance, and a sustained loss of a previously mastered ability. The first case describes a limitation of learning; the second requires assessment of the duration and mechanism of change; the third requires a confirmed decline relative to the baseline. Their possible contributions to subsequent system dynamics are established separately.

Transferring operations to an external contour may improve joint performance and free participants' resources. An eroding transition requires additional conditions: a reduction in necessary practice and verification, loss of available carriers of critical functions, or restricted opportunities for redirection. A decline in human contribution reduces total available capacity to the extent that other participants or the system's organization do not compensate for the corresponding functions.

**Figure 7. Conditional eroding loop of external substitution.** The diagram connects pressure, reductions in necessary practice and verification, loss of human functions, and further substitution. Dotted arrows indicate transitions that depend on whether these functions are preserved and whether other participants or the system's organization can compensate for them.

```mermaid
flowchart LR
    A["Increasing effective cognitive pressure"] --> B["Overload"]
    B --> C["Transfer of operations to an external contour"]
    C -.->|"If necessary practice and verification decrease"| D["Sustained loss of human functions"]
    D -.->|"If the loss is not compensated for"| E["Reduction in effective available capacity"]
    E --> F["Increase in the effective functional gap"]
    F --> C
```

The loops are asymmetric. The eroding branch may produce rapid local output and become established before long-term losses become visible.

Eroding dynamics may affect the ability to revise a decision before current output declines noticeably. Reductions in independent practice and participants' influence on problem framing may limit access to local conditions and alternative approaches. While the current model remains applicable, external work organization may compensate for these losses. When conditions change, a shortage of available revision methods increases the likelihood of delayed adaptation, additional work, and further pressure. This sequence is treated as a working hypothesis about the mechanism.

A transition to a more general problem formulation involves comparing the expected gain with the full cost of change. Rising costs of local adjustments may make such a transition preferable, but carrying it out depends on resources, authority, and available alternatives. A possible loop arises: pressure increases the need for restructuring while limiting the ability to carry it out. A preserved reserve of approaches may reduce part of the cost of searching for and mastering a new solution.

### 6.12. Hysteresis and Recoverability

Hysteresis expresses the dependence of recovery on the preceding trajectory of losses in abilities, their carriers, and organizational conditions. In the regime considered here, recovery takes longer than loss: practice, the allocation of roles, and conditions for independent performance must be reestablished. The corresponding intervals are determined for a specific ability and baseline. Recovery from a short-term performance change and recovery of a lost ability are considered separately.

```formula-note
RecoveryTime(capability, roles, reference norm)
>
LossTime(capability, roles, reference norm)
```

The same `Gap_effective` may correspond to different states. Here, the reference norm means the system's retained expectation of what level of independent framing, verification, ownership, and reconstruction is ordinary and expected. Technical closure after prolonged substitution does not automatically restore independent carriers, roles, this norm, or recoverability without the external contour.


### 6.13. Boundaries of the Current Model

The macro-level signals used by ATD have independent explanations. Structural-demographic models and models of political economy link instability to inequality, relative incomes, elite competition, and state capacity. Research on planetary boundaries and resource models describes independent sources of biophysical pressure. These lines of research help control for confounding. ATD gains additional support where measures of cognitive density, systematization debt, and effective available capacity explain differences in how systems respond after accounting for the external shock and alternative causes.

```formula-note
N → N+1 → N+2 → N+3
```

For humans, `N+3` is the working boundary of the current model. For AI, it specifies how far the comparison extends and leaves the question of an upper limit open.

```formula-note
N → N−1 → N−2
```

`N−2` is the lowest order in the class of intellectual work considered here. A universal biological limit is outside the scope of this boundary. Beyond it, decline continues as carriers become fewer, participants cease to fulfill their roles, the norm is lost, institutions erode, and verification requirements and dependency increase.


### 6.14. Classification of Outcomes


Table 5. ATD's functional and agency-related outcomes.

| State | Ownership | Human agency | Classification |
|---|---|---|---|
| `Gap > 0` | Any | Any | Functional insufficiency |
| `Gap ≤ 0` temporarily | Any | Unstable | Temporary stabilization |
| `Gap ≤ 0` is sustained | External contour | Low | Functional stabilization through external ownership |
| `Gap ≤ 0` is sustained | Human / shared | Preserved | Agency-preserving adaptation |
| Gap closed with a growing margin | Human / shared | Developing | Expanding adaptation |

Functional stabilization is established for a specified class of tasks, conditions, and observation period. Sustained closure of the functional gap (`Gap_effective ≤ 0`) within these boundaries is compatible with different states of agency, recoverability, and access to alternatives. Classification of the current state is therefore accompanied by a separate assessment of the ability to continue working when material conditions change.

A decline in human agency with maintained output indicates functional risk to the extent that the loss of necessary functions has been established and sufficient compensation is absent. Development of adaptive capability is supported by subsequent mastery and reproducible use of new solution methods. Robustness characterizes the preservation of critical functions under perturbations; adaptability characterizes the possibility of changing the solution method when conditions change substantially. Recoverability characterizes a return to a sufficient result after disruption. An available reserve of alternatives may support these properties; its contribution is assessed with regard to the cost of maintenance and transition.

### 6.15. Full and Fragmental Reactivity

**Full reactivity** arises when a reactive mode takes over the overall flow: framing, selection, coordination, verification, and handoff. **Fragmental reactivity** is localized in particular segments, roles, or time windows and may be compensated for by the rest of the system.

This distinction matters diagnostically: the same proportion of rapid decisions has a different meaning when a higher-order control loop is preserved than when reactivity has become the general norm of the flow.


### 6.16. Three Systemic Risks and the Shock Loop

Research on polycrisis and systemic risk identifies shared, slow-building stresses, rapid triggers, domino effects, and feedback between systems. ATD makes no claim to explain the causes of particular wars, epidemics, or financial or ecological crises. ATD advances the testable hypothesis that accumulated cognitive pressure and declining effective available capacity reduce a system’s ability to contain a shock and increase the likelihood that the shock will cascade.

1. **Increasing reactivity:** rapid decisions with low local costs, weak traces, and fragmental or full reactive closure.
2. **Sustained systemic degradation of decisions:** accumulating debt, declining prediction quality, growing uncertainty and fragility, and mounting consequences of shocks.
3. **Sustained systemic erosion of human agency:** entrenched external substitution, fewer independent carriers, changes in the reference norm, and increasing irreversibility.


Figure 8. How weak decisions increase cognitive pressure, fragility, and observed shock density.

```mermaid
flowchart LR
    A["Low decision quality and accumulating systematization debt (SysDebt ↑)"] --> B["Uncertainty and fragility increase"]
    B --> C["Disruptions propagate more readily between nodes and can have cascading effects"]
    C --> D["Observed shock density increases (SDI_obs ↑)"]
    C --> E["Effective cognitive pressure increases (CDI_effective ↑)"]
    E --> F["Management becomes more reactive"]
    F --> A
```

`SDI_obs` is the observable surface of fragility and phase dynamics, not a direct measurement of `Gap_effective`, order `N`, or human agency. Periods of relative stabilization may be followed by pressure accumulation, peak stress, and relief; no fixed universal lag is asserted.


## 7. Domain Projections of the Mechanism

For each domain, it is necessary to determine:

1. what produces `D_cog / CDI_effective`;
2. what constitutes `K_cog / K_effective`;
3. what counts as orchestration of order `N`;
4. who owns the model;
5. what SysDebt accumulates;
6. which signals are observable;
7. where permissible transfer ends.

**Organization:** a flow of tasks, communications, and dependencies; the owner may be a person, a team, or an external contour; handoff loss, rework, and verification workload are observed.

**State system:** policy interconnections and interagency coordination; order `N` is manifested in coordinating decisions across agencies and time horizons.

**Education:** the volume of material and its update rate; the main ownership criterion is independent framing, verification, and reconstruction.

**Science and development:** literature, data, tools, and dependencies; order `N` connects theory, data, implementation, and constraints.

Projecting the mechanism does not establish identical causality at every scale. Each domain requires its own adapter and separate calibration.


# Part II. Observable Signals, Retrospective Analysis, and Scenario Application

Part I defined ATD's resource, effective, orchestration, and agency architecture. Part II introduces no new mechanism. It addresses three tasks:

1. connecting observable features to specific components of the model;
2. reconstructing the historical trajectory of pressure and its resultant trace;
3. showing conditional system-level outcomes under different architectures of orchestration ownership.


## 8. Signal Diagnostics Method


### 8.1. What Counts as a Signal

ATD distinguishes four levels.

- An **event** is a single episode that does not, by itself, reveal the system's regime.
- A **symptom** is a recurring manifestation across several cycles, nodes, domains, or time windows.
- An **indicator** is a symptom that can be compared and is linked to a specific component of the mechanism.
- An **ATD signal** is a set of indicators that change coherently, exhibit a temporal structure, and allow alternative explanations to be tested.

The dramatic character of an individual fact does not increase its evidentiary strength. A broad macroindex likewise does not replace the local unit of observation.


### 8.2. Map of Diagnostic Channels


Table 6. Diagnostic channels in Part II.

| Channel | Observable features | Connection to the mechanism | What should not be inferred |
|---|---|---|---|
| Pressure | Increasing flow, connectivity, update velocity, dependencies, and checks | `CDI_base / CDI_effective` | Direct measurement of `D_cog` |
| Heavily loaded nodes | Heavy tail of events and decisions | `CDI_high_load` and systemic weight | A universal global multiplier |
| Debt | Rework, repeated reconstruction, handoff loss, lag in model updates | `SysDebt` | A single monetary or physical unit |
| Capacity | Work capacity, retention, decision quality, recovery | Proxies for `K_cog / K_effective` | Direct measurement of latent capacity |
| Orchestration | Dependency coverage, decomposition, fewer iterations | Order `N` and valid transfer | An inference about order from textual coherence |
| Ownership | Framing, alternatives, redirection, reconstruction | Ownership / agency | Ownership inferred from a title or signature |
| Shock surface | Uncertainty, cascading consequences, phases of stress | `SDI_obs` | A complete count of all shocks or direct ATD causality |

### 8.3. Connecting a Signal to the Mechanism

Each signal must answer six questions:

1. Which model component does it approximate?
2. What is the unit of observation?
3. Over what time window was it collected?
4. Does it concern the average or the high-load contour?
5. Which alternative explanations remain?
6. Which indicator should change next if the interpretation is correct?


### 8.4. Temporal Organization and Feedback among the Three Risks

The three systemic risks emerge over different timescales and may reinforce one another. Reactivity affects the organization of current decisions; systemic degradation appears in decision quality and the accumulation of consequences; erosion of agency concerns the preservation of human framing, choice, verification, redirection, and learning. Their temporal order depends on conditions and the architecture of distributed work.

A decline in human agency may arise from overload and external substitution, then become a factor in further reactivity and decision degradation. The mechanism involves fewer independent sources of verification, a smaller accessible reserve of alternatives, and fewer opportunities to initiate revision. If these functions are not compensated for, material changes in conditions are detected later, and transition to a suitable solution requires additional expenditure. Such a regime is possible with a functioning external support when the current model loses applicability.

Retention of the previous problem formulation is assessed in relation to the type of change. Resistance to irrelevant interference may support performance. Insufficient response to changes affecting the solution's conditions of applicability indicates constrained adaptation. Revision frequency alone does not establish preservation or erosion of agency.

Observable features include rework, weak traces, and additional verification; changes in cognitive work capacity and manifestations of fragility; and the preservation of independent carriers, ownership, and recoverability. Each feature is assessed in connection with the proposed mechanism. Observed shock density is not a direct measure of agency or evidence of a specific causal relationship.

<!-- visual-id: VIS-GLOBAL-D23D003739 -->
```mermaid
flowchart TD
    R1["Risk 1: reactivity<br/>near-term operational layer"] --> R2["Risk 2: decision degradation<br/>lagged systemic layer"]
    R2 --> R3["Risk 3: erosion of human agency<br/>reduced independent framing,<br/>choice, and redirection"]

    R3 -->|"Fewer available<br/>methods of revision"| R1
    R3 -->|"Weaker checks of conditions<br/>and delayed adaptation"| R2

    S1["Rework, weak traces, and additional verification"] --> R1
    S2["Declining cognitive work capacity, increasing observed shock density and fragility (CWCI / SDI_obs)"] --> R2
    S3["Carriers of the norm, decision ownership, and recoverability (ownership)"] --> R3
```

The diagram shows directions of mutual reinforcement among the three risks. Their order of emergence, the strength of the connections, and the time lags depend on conditions and the organization of distributed work. Observable features are considered together with the mechanism connecting them to the relevant risk. Functional consequences describe changes in the system's capabilities; normative consequences concern the person's position, rights, and responsibility.


### 8.5. Measurement Discipline

**Comparison with alternative explanations.** Systemic risk and polycrisis serve as bridges between levels, structural-demographic theory as an independent alternative causal model, and planetary boundaries as an external source of pressure. Comparison must test ATD's additional explanatory power after accounting for these causes, rather than relabeling their signals as evidence for ATD.

A signal does not become a measurement of a latent construct merely because it follows the expected direction of a relationship. Each inference must specify:

- the unit of observation;
- the time window;
- the data source and completeness;
- the proposed component of the mechanism;
- alternative explanations;
- the criterion for successful discrimination;
- its `observed / reconstructed / latent / synthetic` status;
- the condition for stopping interpretation.

Operationalization of order `N`, ownership, independent reconstruction, and recoverability is specified in appendix P11g8 and serves as a protocol for future pilots, rather than an already completed large-scale measurement.


## 9. Current Empirical Position


### 9.1. Local Mechanisms and Product–Process Traces

The strongest support concerns interruptions, context recovery, the coordination tax, weak handoffs, rework, and the effects of structuring interventions. This layer supports the plausibility of ATD's proximal mechanisms and the feasibility of measuring them in pilots.


### 9.2. P04: The Heavy Tail of Event Load

A bounded email telemetry dataset covered 986 nodes over 504 days: 18 complete 28-day windows. The top decile, identified separately in each window, accounted on average for 51.6% of recorded email touchpoints; its members' average load was approximately 5.14 times the average across nodes. When the full 504-day core was aggregated, the top decile accounted for 46.9% of touchpoints, with a corresponding multiplier of 4.67. A separately identified group of 89 persistent tail participants accounted for 43.7% of touchpoints in the full core.

The network average understates the number of email interactions among the busiest participants. The size of that difference depends on the observation window and how the top decile is selected. Estimating the total coordination load at decision centers also requires observations from other work channels.


### 9.3. P05: Comparing Load Slices and Specific Decision-Center Contexts

Repeated slices of one email telemetry dataset retained a similar magnitude of concentration: approximately 5.1 times the average for a fixed top decile and approximately 4.2 for the active top decile. Rank agreement across these slices ranged from `rho ≈ 0.833–0.979`; it describes measurement stability on a shared data basis, not independent replication. In a separate IETF role context, WG Chairs' load was approximately 4.2 times the average in one window and approximately 3.5 in another. In a separate dataset of AI-agent pull requests, approximately 20% of episodes generated 69% of human review.

Work is concentrated in each of these settings. The unit of observation is a participant in the email data, an organizational role in the IETF, and an individual change request in code review. The magnitude of concentration therefore has a different interpretation in each dataset. Estimating the causal effect of automation would require comparing reviews of comparable code changes prepared in different ways.


### 9.4. P07c: CWCI as an Analytical Composite

The retrospective P07c construction includes 654 rows, 45 series, 8 families, and 648 observations; six HSE values are interpolated and explicitly marked. The median of five weighting schemes gives the central estimate. The COVID adjustment applies only to 2020–2022; 2023–2024 remain the observed persistent residual.


Table 7. Central CWCI values.

| Year | Observed construction | Structural construction |
|---:|---:|---:|
| 2019 | 110.5 | 110.5 |
| 2020 | 108.3 | 107.6 |
| 2021 | 114.3 | 108.3 |
| 2022 | 116.9 | 111.9 |
| 2023 | 112.6 | 112.6 |
| 2024 | 114.0 | 114.0 |
| 2025 | 110.7 | 110.7 |

All seven components of the annual index extension are available for 2025. Five ONS values cover the United Kingdom in calendar year 2025. Two HSE values cover Great Britain in 2025/26 and are assigned to the starting year. Using the same weights and normalization for both years, CWCI fell by 3.30 points. HSE classifies the year-on-year change in each of its two measures as statistically non-significant.

![Annual CWCI](resources/figures/CWCI-observed.en.svg)

CWCI is a macro-level proxy for the resultant state of human work capacity, not a direct measurement of `K_cog` or `K_effective`. PCA explains 54.7% of the variance and does not turn different outcome families into a single natural quantity.

### 9.5. P08: SDI_obs and Phase Dynamics

`SDI_obs` is constructed from the WUI, GEPU, and GPR channels, using a 1997–2019 baseline and a P75 threshold. Central values were 56.3 in 2019, 53.7 in 2020, 61.3 in 2022, 41.0 in 2023, 39.9 in 2024, and 91.6 in 2025. The identified phases are 2001–2003, 2016, 2018–2020, and 2022–2025.

The `SDI_obs` series shows periods of elevated external pressure of differing duration. Their recurrence, their relationship to the adaptation gap, and the lag in the system’s response require separate tests on comparable series.


### 9.6. Historical Calibration and Temporal Validation

Historical calibration connects the reconstructed functional gap to the composite CWCI indicator of adverse outcomes and the SDI_obs external-pressure index. Over the comparable 2009–2024 interval, the coefficient of determination is R² = 0.904 and the root mean squared error is RMSE = 1.884. These measures describe agreement with the historical series used.

For temporal validation, the model is estimated sequentially on data ending in 2016–2023. In each run, normalization and reconstruction of input series use only the portion of data available before that cutoff. Unknown future external pressure and support and erosion drivers are held at their last levels; CDI is continued from preceding reference values.

Across eight one-year checks, RMSE is 3.680; across six three-year checks, it is 3.661. By comparison, carrying forward the last observation yields 4.179 and 6.580, respectively, while extending the five-year trend yields 4.099 and 5.437. The three-year estimate has a mean bias of −2.926 CWCI points. Error magnitude, direction, and the number of checks are considered together.

Retrospective validation uses a single vintage of the historical series. It can include statistical revisions unavailable at the forecast origin. The model specification is also retrospective. Prospective validation compares a dated calculation with observations that became available later.

The historical layer uses the calibration coefficients. In the control calculation with simultaneous adoption, refitting the coefficients changes Gap by at most approximately 0.0143 points through 2100 and leaves closure years unchanged. Section 12.3 examines sensitivity to the pace of adoption separately.


Table 8. Roles of the main analytical passes in the evidentiary framework.

| Pass | What it supports | Status | What remains unestablished |
|---|---|---|---|
| P04 | Heavy tail of event load | Bounded observation | Global multiplier |
| P05 | Recurrence of decision centers | Analytical triangulation | Universal law of concentration |
| P07c | Resultant human outcome vector | Official-data and analytical composite | Direct `K_cog` |
| P08 | Phase dynamics of the macrocontext | Analytical construction | Causality and a constant lag |
| P11f10b | Historical bridge to the scenario | Proxy calibration | A unique causal model |
| P11f10d | Four conditional trajectories | Synthetic system dynamics | Probability and exact dates |
| P11g0a | Architectural sensitivity of the AI conclusion | Structural stress test | Empirical probability of alternatives |


## 10. Retrospective Analysis of Systemic Lag


### 10.1. Long-Term Growth of Digital Pressure

Growth of the digital flow is not reducible to increasing data volume. It includes faster updates, active connectivity, replication, coordination demand, and the need to verify an increasing number of external results. Migration of older content increases accessibility but carries less weight as new semantic pressure than native creation and active changes in working models.


### 10.2. Falling Access Costs and Changing Relative Benefits

During the 2000s, the costs of external search, storage, copying, and retrieval declined. This expanded opportunities while changing the relative benefits of internal learning and external reuse. External access could accelerate expanding adaptation when its results were incorporated into a strong model, or produce an eroding branch when artifact coherence substituted for internal ownership.

GPT and subsequent generative systems do not create this mechanism from scratch. They further reduce the costs of search, selection, synthesis, and initial adaptation, while increasing the potential flow of outputs, verification costs, and the risk of post hoc reconstruction.


### 10.3. Central Temporal Parameterization

In the central parameterization, intensification of the erosion driver is placed around 2020. In temporal validation, alternatives centered on 2018, 2020, and 2022 produce similar one-year errors: approximately 3.675, 3.680, and 3.685 CWCI points. The transition location therefore remains a testable temporal assumption. Refining it requires observations capable of distinguishing these alternatives and a separate comparison of erosion mechanisms.


### 10.4. Comparing CWCI and SDI_obs Dynamics

The series examined shows a positive association between levels of the resultant human outcome vector and the observed shock surface. This association weakens markedly after detrending and conversion to changes. Testing several time shifts identifies neither a single stable lag nor a causal direction.

Phases of relative stabilization, accumulation, peak stress, and relief remain an interpretation of the model requiring separate testing that accounts for external shocks, debt, capacity margins, and institutional responses.


<a id="105-cohort-pattern-and-reference-influence"></a>

### 10.5. Cohort replacement and the ability to sustain a change of course independently

When demands are high, people can simplify a decision at work by taking the next step and putting off checks on its conditions and consequences. If this repeatedly brings success during school and early working life, it may shape what counts as a sufficient solution. A student earns credit for a suitable answer. An employee closes a case by following a ready-made procedure. Both can succeed without finding out which change in conditions would invalidate their answer. When pressure eases, more time becomes available, but the familiar standard for a completed decision may persist.

This matters after a change of course is already under way. The new practice takes effort today, while its benefits lie in the future. To continue when urgent tasks compete for attention, a person must keep track of the link between today's choice and its delayed outcome. ATD proposes that as the average complexity of decisions people make independently declines within a cohort, more participants need external motivation to sustain that effort.

In the world population projection, Generation Z and Generation Alpha together account for 51.8% of people aged 15–64 in 2034. The scenario calculation weights each cohort separately by its size and the conditions in which its members developed their usual decision practices. Under the central assumption linking that experience to subsequent behavior, the share requiring external motivation to sustain a change of course first exceeds half in **2037**. Moderate variation in this assumption gives a window of **2034–2041**.

The change can become visible later in joint work. An experienced colleague notices that conditions have changed, calls for a fresh check, and helps the team preserve decision quality. While that colleague is present, the team's result reveals little about whether another participant would revisit the decision independently. With partial help from older colleagues, the corresponding threshold in joint work occurs in **2044**. The seven-year difference indicates how much later the shortfall in independent support becomes visible under this assumption.

![Generation Z and Alpha shares and the scenario threshold for independent support](resources/figures/ATD-cohort-course.en.png)

*Figure 8a. Cohort replacement and sustained support for a change of course. The upper panel shows cohort shares among people aged 15–64. In the lower panel, zero corresponds to half of this age group in the behavioral model. Above zero, a majority require external motivation. The 2034–2041 band shows how the crossing year varies with the assumptions. A separate curve shows joint work with partial mentor support. Appendix G gives the calculation.*


## 11. From Retrospective Analysis to Four Ownership Architectures

Sociotechnical transitions theory makes it possible to describe compensation not only as a local choice of tool but also as the possible establishment of a new regime. If infrastructure, norms, and role allocation systematically transfer model construction and decision orchestration to an IIS, technically successful compensation may become a self-sustaining architecture even as independent human reconstruction declines.


### 11.1. Independent Scenario Axes

A scenario is defined not by a single level of “adaptive capacity” but by a combination of axes:

- the position of `CDI_effective` relative to `K_effective`;
- the available orchestration order;
- the quality of valid transfer;
- the owner of the decision model;
- the state of human agency;
- the intensity of external dependency;
- accumulation or repayment of `SysDebt`;
- recoverability after support failure.

An additional axis is the system's ability to revise a decision when material conditions change. It includes access to conditions and alternatives, the ability to initiate revision, and the full transition cost. This axis complements recoverability after support failure: the external IIS may remain operational after the previous solution has lost applicability.


### 11.2. Four Canonical Trajectories


Figure 9. Four trajectories of ownership distribution and development of orchestration ability.

```mermaid
flowchart TD
    START["Shared state in 2025<br/>common historical basis"] --> H["Humans retain ownership<br/>and develop orchestration order<br/>(human: N→N+1→N+2→N+3)"]
    START --> J["Humans and IIS share ownership<br/>and jointly develop order<br/>(human + IIS: N→N+1→N+2→N+3)"]
    START --> A["An external IIS takes ownership<br/>and increases orchestration order<br/>(IIS: N→N+1→N+2→N+3;<br/>human: N→N−1→N−2)"]
    START --> D["Technology diffuses<br/>without increasing orchestration order<br/>(technology: N;<br/>human: N→N−1→N−2)"]

    H --> HO["In the baseline implementation, the gap closes<br/>with high human agency"]
    J --> JO["In the baseline implementation, the gap closes<br/>with shared ownership"]
    A --> AO["Under external ownership the gap closes temporarily<br/>and reopens before the end of the calculation"]
    D --> DO["The functional gap does not close"]
```

`N+2` and `N+3` are phases of the same four trajectories, not additional scenarios.

### 11.3. Criterion for Valid Scenario Success

A scenario outcome is assessed through the functional gap, ownership, human agency, external dependency, and the ability to continue working after conditions change.

Initial closure means the first interval of five consecutive years with Gap_effective ≤ 0. Sustained closure means maintaining this state from the specified year to the end of the defined calculation horizon. When conditions change, reopening of the gap, its duration, and accumulated functional losses are recorded separately.

Recovery of decision quality is determined by fit to the new conditions. It may occur while an overall capacity deficit persists; the functional gap may also close while some applicability error remains. Decision recovery time and the time to close Gap again are therefore recorded separately.

The functional experiment tests change detection, evaluation of alternatives, and initiation of revision. The system first uses available improvements within the current approach; it moves to a higher level of problem formulation when the expected gain justifies the full cost and the necessary resources are available. Revision level and orchestration order N describe different properties of a solution.

Scenario testing includes preserved functions, their decline, external compensation, absence of a reserve, duplicate options, and constrained transition resources. When functions, resources, and available alternatives are equal, changing the owner's label alone does not change the calculated result.


### 11.4. Observation Model

Local events and original statistical series form the primary layer. CDI, CWCI, and SDI_obs composites are obtained by analytically processing these observations. Effective capacity, the functional gap, ownership, and human agency are represented as reconstructed or latent states.

The four 2025–2100 trajectories describe conditional scenarios. They are supplemented by a dated short-term continuation of the current reconstructed dynamics and experiments involving changes in conditions. Each calculation records the model version, available data, assessment date, and horizon. The observation period is retained separately from the source's release date.

Comparison with subsequent observations uses a common measurement scale. Changes in index composition or normalization are treated as measurement changes; the effects of a new model specification are tested on identical input data.

The complete annual CWCI fell from 114.00 in 2024 to 110.70 in 2025, based on the data available on 19 November 2026. The 2026–2030 CWCI scenarios use the 2025 value as their starting point.

The two simulated conditions assume equal answer quality and the same background checks. They differ only for new adoptions after 2025. In one condition, the person takes a ready-made solution. In the other, the person selects and adapts it. Selection and adaptation are assumed to use 25% of the gross local workload relief from AI and to yield sufficient understanding in 50% of adoptions that would otherwise remain unassimilated. Both fractions are scenario parameters. Debt accumulates at adoption and its contribution to modeled CWCI becomes visible after one or two years. Both conditions use fixed historical calibration coefficients and hold SDI at its 2025 level.

Under AI diffusion without a higher order of orchestration, a one-year lag gives a 2030 CWCI of 116.71 with a ready-made answer and 116.51 with independent adaptation. With a two-year lag, the values are 116.69 and 116.49. The modeled debt stocks reach 3.94 and 3.84, respectively, under either lag. In the other three scenarios, ready-made answers also produce more debt while yielding a lower CWCI in 2030. The annual change in CWCI alone therefore cannot identify the debt stock or establish the effect of AI.

![Ready-made solutions and adaptation](resources/figures/CWCI-scenarios.en.svg)


## 12. Scenario Forecast


### 12.1. The Forecast as a Map of Conditions

The four scenarios start from a common state in 2025. Each group of tasks follows a particular architecture of ownership, transfer and dependency, but the date when work moves to new practices varies. Until adoption, work follows the common trajectory. Each group carries its prevailing demand, capacity and accumulated debt into the transition. Higher-order coordination develops with experience. The historical P11f10b coefficients and the order bounds from `N−2` to `N+3` are retained.


### 12.2. Central Results of the Four Trajectories


Table 9. Four trajectories with gradual adoption of new practices. Initial closure starts in the first of five consecutive years with `Gap ≤ 0`. Sustained closure persists through 2100 inclusive.

| Trajectory | Initial / sustained closure, first year | `Gap` in 2100 | `CDI_effective` in 2100 | `K_effective` in 2100 | Agency in 2100 | Outcome at the end of the calculation |
|---|---:|---:|---:|---:|---:|---|
| Human ownership | 2054 / 2054 | −10.29 | 100.05 | 110.34 | 0.998 | Capacity margin persists |
| Shared ownership | 2055 / 2055 | −8.73 | 100.16 | 108.89 | 0.915 | Capacity margin persists |
| External IIS ownership | 2060 / — | +0.50 | 103.62 | 103.12 | 0.006 | Demand exceeds capacity again from 2095 |
| Diffusion without increasing order | — / — | +30.08 | 116.84 | 86.76 | 0.001 | Capacity deficit persists |

All dates and numerical levels are synthetic outputs. Agency and dependency are internal model indices, not population percentages or psychometric measures.


Figure 10. Gradual adoption of new practices in four scenarios. Colored lines connect the annual model values. Historical inputs extend through 2025. The black dotted line through 2030 continues recent dynamics. The band shows sensitivity to the length of the estimation window. Beyond 2030 the black line shows conditional saturation of the common trajectory. Independent support for a change of course is assessed separately in §10.5, Figure 8a.

![Four gradual-adoption scenarios and the conditional continuation of current dynamics. Orange line: Decision ownership transferred to the IIS](resources/figures/ATD-practice-gap.ownership.en.png)

### 12.3. Robust Results

In the central specification, capacity continues to cover demand through 2100 under human ownership from 2054 and under shared ownership from 2055. Under external IIS ownership, capacity covers demand from 2060 through 2094 inclusive. The deficit reappears in 2095. Under diffusion without a higher orchestration order the gap stays positive in every model year.

The pace of adoption changes the timing of closure. Across combinations of 3, 5 or 8 years for half the work to transition and 3, 7 or 12 years for half of the norm to take hold, the first five-year closure begins in 2049–2061 under human ownership and in 2050–2062 under shared ownership. Under external ownership, seven of the nine parameter combinations produce a five-year closure, beginning in 2054–2069. Diffusion alone produces none.

The experiment involving changed conditions demonstrates a separate mechanism of functional risk. With detection, evaluation, and revision-initiation functions preserved, the approach is restructured in two calculation steps. Sufficient external compensation produces a comparable result. Without an accessible reserve, recovery takes nine steps; duplicate options do not replace distinct approaches. Reduced functions without compensation, prohibition of the necessary revision level, or insufficient resources may sustain the mismatch to the end of the interval examined.

A reserve incurs costs even in a stable environment. Its contribution is assessed through reductions in losses and recovery costs under changes for which the retained approaches prove applicable. Current output, human agency, and subsequent adaptation are therefore assessed as related but distinguishable system characteristics.


### 12.4. The Conditional Result of External IIS Ownership

In the P11f10d structural calculation all work switches at once. Under external ownership of orchestration, technical closure is possible in this calculation even with near-total erosion of human agency. Sustained closure occurs in 73.4% of the P11f10d ensemble runs. The gradual-adoption analysis reports central annual trajectories in §12.2 and sensitivity to nine combinations of adoption and consolidation times in §12.3.

P11g0a examines the sensitivity of the simultaneous-adoption scenario to specific changes in the architecture.

In a separate experiment with simultaneous adoption, conditions change in 2055 after initial closure in 2049. When critical functions are preserved or sufficiently compensated externally, the gap reopens for two years and then remains closed from 2057. When functions decline without compensation, it stays open through 2100.

The difference arises while the external IIS is operational: the fit between the solution and conditions changes, followed by the possibility of revising the solution. These years result from the specified scenario perturbation. The P11f10d ensemble and the changed-conditions experiment answer different questions and are considered separately.


Table 10. Sustained closure under external IIS ownership in the P11f10d structural test with simultaneous adoption.

| Variant | `Gap` in 2100 | Sustained closure | Ensemble share |
|---|---:|---:|---:|
| Simultaneous-adoption control | −2.14 | 2049 | 73.4% |
| Declining independent carriers after `N−2` | +1.03 | None | 37.2% |
| Dependency penalty ×1.5 | −0.50 | 2049 | 56.6% |
| Slower maturation of `N+3` | −0.63 | 2065 | 57.8% |
| Rebound in complexity after technical closure | +1.57 | None | 28.4% |
| Combined conservative variant | +6.84 | None | 0.3% |


Figure 11. Sensitivity of the functional gap under external IIS ownership. Figures 11 and 12 show results from the structural test with simultaneous adoption.

![Sensitivity of the functional gap under external IIS ownership to changes in key assumptions](resources/figures/0d696fcef4ce-ATD_AI_structural_stress_gap.png)


Figure 12. Share of runs with sustained closure of the functional gap under different assumptions.

![Share of runs with sustained closure of the functional gap under different assumptions](resources/figures/88f74b5ca508-ATD_AI_durable_closure_share.png)

Under external IIS ownership, the functional gap can close even when human agency has substantially eroded. Whether closure lasts depends on the number of independent carriers of the solution, the cost of dependence on the IIS, the cost of verification, the time required to master higher-order coordination, and the rebound in complexity after the initial relief.

Relying on external IIS ownership as the sole support poses a strategic risk. While the existing solution continues to work, fewer people may retain the ability to detect a change in conditions, test another approach, and switch to it. If people lack these capabilities by the time the solution needs revision, recovery depends on whether the IIS can supply them. In the calculation without such compensation, the gap remains open even when the IIS is working.

### 12.5. Trajectory Monitoring

Trajectory monitoring covers current results and a set of separately assessed features. Their interrelationships are considered when comparing tasks, conditions, and observation periods.

- rework and the number of revision cycles;
- context handoff loss and recovery cost;
- dependency coverage;
- implementation predictability;
- independent reconstruction of the decision;
- the ability to redirect the model substantively;
- recoverability of the functions tested after temporary assistance is withdrawn, access to external support is restricted, or the working configuration changes; these test conditions are recorded separately;
- the number of independent carriers;
- verification cost;
- the external dependency index;
- rebound in complexity after initial closure.

With the external support operational, observations cover the time to detect a material change, the ability to initiate revision, access to suitable alternatives, transition time and full cost, and decision quality after conditions change. Responses to material changes are compared with responses to irrelevant interference. This distinction characterizes the system's ability to retain an approach under permissible changes and restructure it when applicability is lost.

Assessment of the reserve includes differences in the grounds of approaches, preservation of their carriers, opportunities for reconstruction and verification, and actual use after conditions change. Diversity of generated answers is considered separately. Analysis of external assistance records its involvement in generating initial options and in refining solutions formed beforehand.

Well-founded delegation is characterized by agreement between expectations and actual performance and by changes in operation allocation after feedback. Changes in individual ability are established by comparing the baseline, supported performance, independent performance after support withdrawal, and delayed testing. Result quality, persistence, and expended effort are assessed separately.

Temporal assessment distinguishes initial Gap closure, continued closure over a specified horizon, and recovery after conditions change. Alongside event dates, it records reopening duration, accumulated losses, expenditure on preserving alternatives, and the full transition cost.

**Continuation of current dynamics.** The assessment as of November 16, 2026 uses reconstructed states through 2025. The dotted line in Figure 10 continues median annual changes in effective demand and capacity over the last three transitions, from 2022 to 2025, through 2030. Windows of two and five transitions are compared for sensitivity. Under these conditions, Gap increases from approximately 5.64 to 10.23 points. This line shows the consequence of maintaining recent dynamics; the four scenarios specify conditions for changing them subsequently.

For initial year t₀ and h subsequent years, the continuation is:

```formula-note
D_cont(t₀+h) = D(t₀) + h · median(ΔD)
K_cont(t₀+h) = K(t₀) + h · median(ΔK)
Gap_cont(t₀+h) = D_cont(t₀+h) − K_cont(t₀+h), 0 ≤ h ≤ 5
```

Here, D and K denote effective demand and available capacity on the same scale as the four scenarios. Losses and costs already included in reconstructed capacity are not charged again. Partial 2026 data are retained as separate dated indicators until comparability with the model's input series is established.

**Model history and forecast evaluation.** The ATD monitoring plan calls for monthly comparisons of new data with saved calculations, alongside the current calculation, dated snapshots, and a log of refinements. Each change entry connects new grounds to a formula, parameter, or measurement method and its test results. A historical snapshot preserves the model and data used when it was created.

Data availability is checked monthly. Updating a series creates a new calculation; changing a mechanism or formula creates a new model version. Comparing versions on identical data shows the effect of refinement. Comparing forecasts saved in advance with subsequent observations shows changes in predictive accuracy. For each horizon, observation count, error, interval coverage, and interval width are recorded; retrospective tests are retained as a separate series.


Figure 13. Measuring functional outcomes, decision ownership, and the long-term robustness of a scenario trajectory.

```mermaid
flowchart LR
    O["Output volume and execution speed"] --> F["Achieved functional outcome"]
    R["Rework, handoff losses, and verification"] --> F
    D["Coverage of dependencies between task components"] --> N["Integrity of order and valid transfer"]
    I["Ability to reconstruct the decision independently"] --> W["Human decision ownership and agency"]
    B["Performance without information-intellectual system support (fallback without IIS)"] --> W
    C["Number of independent carriers, rebound in complexity, and external dependency (carrier count / rebound / dependency)"] --> S["Long-term robustness"]

    E["Change in a material condition<br/>with external support operational"] --> A["Change detection, available alternatives,<br/>and revision justified by its full cost"]
    A --> T["Recovery time, accumulated losses,<br/>and full transition cost"]
    T --> S

    F --> CLASS["Scenario outcome classification"]
    N --> CLASS
    W --> CLASS
    S --> CLASS
```

### 12.6. Computational Conditions of the Forecast Layer

Demand, capacity, debt and agency are aggregated by each group's share of the work. At `t` years after 2025, the share of work using new practices is `F(t) = 1 − 2^(−(t/5)²)`. The share first adopting in a given year equals the annual increment in `F`. At `a` years after a group adopts the practice, its degree of norm consolidation is `1 − 2^(−a/7)`. Half the work adopts within five years. In each adopting group, the norm takes seven years to reach half consolidation. Both times are scenario assumptions. By 2030, adoption reaches 50% and the weighted degree of consolidation across all work is about 10.4%.

The remaining share `1 − F(t)` follows the common trajectory. Beyond 2030 the calculation assumes conditional saturation with a limiting Gap of about 19.42 points. Adopting groups inherit demand, capacity and debt at entry and subsequently follow their specified architecture. The annual gap equals weighted demand less weighted capacity. Technological change follows calendar time, while the development of new coordination practices depends on a group's time since adoption. The chart uses smooth, shape-preserving monotone interpolation between annual points. Closure is assessed from the annual values.

Historical calibration, temporal validation, the functional experiment, and the dated continuation of current dynamics have separate computational bases. Detection, evaluation, revision-initiation, reserve-maintenance, and transition-cost coefficients in the functional experiment specify testable scenario conditions. They are not estimated from historical CWCI and CDI.

The extended calculation adds losses from solution inapplicability and actual adaptation expenditure to baseline Gap. The baseline capacity trajectory is specified separately; additional applicability error is not automatically fed back into the baseline systematization-debt equation. This relationship defines the scope of the experiment performed.

[Five-year closure](#five-year-closure) starts in the first of five consecutive years in which the gap remains nonpositive. For [sustained closure](#sustained-closure), the gap must remain nonpositive through the end of the calculation horizon H, inclusive. The functional experiment uses a separate recovery criterion following a change in conditions: the loss of applicability of the solution must be below 0.25 model points for three consecutive steps. In studies with participants, the [independent reconstruction test](#p11g85-independent-reconstruction-test) examines whether a person can reconstruct the decision and transfer it to a changed task. The [recoverability test](#p11g86-recoverability-and-external-dependency) shows how to measure the time, quality, and cost of revision when conditions change.

The four baseline scenarios can be reproduced from the [N+3 recurrence equations](#p11g73-exact-n3-recurrence-equations), [scenario coefficients](#p11g74-parameters-of-the-four-scenarios), and [central-run and ensemble parameters](#p11g75-central-run-and-ensemble). [Table 9 in §12.2](#122-central-results-of-the-four-trajectories) compares the results. The corresponding monitoring snapshot specifies the conditions of the functional experiment and the short-term continuation of current dynamics.


# Computational Appendix P11g7. Scenario Model Implementation

  



## P11g7.1. Purpose and Scope

This appendix documents the exact implementation of the **N+3 overlay P11f10d**, the rules for producing summary measures, the sensitivity ensemble, and structural stress test P11g0a.

The P11f10c generator reproduces the `P11f10b → P11f10c → P11f10d` chain from the P11f10b inputs. The maximum numerical difference from the reference tables was `0.0`.

```mermaid
flowchart LR
    B["Historical backcast<br/>(P11f10b)"] --> C["Baseline dynamics of higher orders<br/>(N+1 / N+2; P11f10c)"]
    C --> D["Exact overlay of a further higher order<br/>(N+3; P11f10d)"]
    D --> R["Frozen central and ensemble tables"]
    R --> G["Portable replay and stress test<br/>(P11g0a)"]

    H["Recalculation from source inputs"] --> C
```


## P11g7.2. N+3 Overlay Input Interface

For each scenario and year, the overlay receives the following from the P11f10c baseline trajectory:

- `valid_Nplus1_to_Nplus2_transfer`: valid transfer to `N+2`;
- `Nplus2_maturity`: maturity of `N+2`;
- `agency_stock`: the baseline latent state of human agency;
- `human_Nminus2_regression`: the baseline human regression index;
- `CDI_effective` and `K_effective`: baselines before N+3;
- `external_dependency`: the baseline external dependency index;
- `reconstruction`: the scenario coefficient for reconstruction ability inherited from P11f10c.

These inputs connect the scenario calculation to the upstream model. The P11f10c generator computes them from recurrence equations.


## P11g7.3. Exact N+3 Recurrence Equations

Below, `T2_t` denotes `N+1→N+2` transfer, `M2_t` denotes N+2 maturity, `r` denotes reconstruction, `A_base,t` is baseline `agency_stock`, and `N2_base,t` is baseline `human_Nminus2_regression`.


### P11g7.3.1. N+2 Consolidation

For external IIS ownership:

```formula-note
C_t = sqrt(max(T2_t · M2_t, 0))
```

For shared ownership:

```formula-note
I_t = 0.40 + 0.60 · r · max(A_base,t + ΔA_(t−1), 0)
C_t = sqrt(max(T2_t · M2_t · I_t, 0))
```

For human ownership:

```formula-note
I_t = max(A_base,t + ΔA_(t−1), 0)
C_t = sqrt(max(T2_t · M2_t · I_t, 0))
```

This distinction is part of the scenario implementation: under functional external ownership by an IIS contour, consolidation is not multiplied by human reconstruction or agency.


### P11g7.3.2. Readiness, Transfer, and Maturity

```formula-note
θ = clip(trigger + trigger_shift, 0.58, 0.86)
E_t = max((C_t − θ) / (1 − θ), 0)
```

```formula-note
R_t = clip(
  R_(t−1) + readiness_rate · m_rate · E_t · (1 − R_(t−1)),
  0, 1
)
```

```formula-note
T3_t = min(ceiling · m_ceiling · R_t, 0.95)
```

```formula-note
O_eff = o_h + 0.76 · o_j · r + 0.10 · o_ai
I_owner = O_eff if o_ai < 0.8; otherwise 1
```

```formula-note
M3_t = clip(
  M3_(t−1)
  + maturity_rate · m_maturity · T3_t · quality
  · (0.45 + 0.55 · I_owner)
  · (1 − M3_(t−1)),
  0, 1
)
```

```formula-note
Eff_t = T3_t · quality · (0.35 + 0.65 · M3_t)
```


### P11g7.3.3. Expanding and Eroding Signals

```formula-note
X_t = Eff_t
· (o_h + 0.70 · o_j · r)
· max(A_base,t + ΔA_(t−1), 0)
```

```formula-note
Y_t = Eff_t · o_ai · (1 − r)
```

`X_t` is used as the expanding-loop signal and `Y_t` as the eroding-loop signal.


### P11g7.3.4. Human Agency, Dependency, and N−2

```formula-note
A_prev = clip(A_base,t + ΔA_(t−1), 0, 1)

ΔA_t = clip(
  0.94 · ΔA_(t−1)
  + agency_learning · m_learning · X_t · (1 − A_prev)
  − agency_loss · m_loss · Y_t · A_prev,
  −A_base,t,
  1 − A_base,t
)
```

```formula-note
ΔD_t = max(
  0,
  0.96 · ΔD_(t−1)
  + dependency_gain · m_dependency · o_ai · T3_t
  − dependency_recovery · X_t · r
)
```

```formula-note
ΔN2_t = clip(
  0.95 · ΔN2_(t−1)
  + nminus2_growth · m_growth · Y_t · (1 − N2_base,t)
  − nminus2_recovery · m_recovery · X_t · N2_base,t,
  −N2_base,t,
  1 − N2_base,t
)
```

```formula-note
N2_bounded,t = clip(N2_base,t + ΔN2_t, 0, 1)
```

`N2_bounded` is an index of regression saturation in the model, not a human biological scale.


### P11g7.3.5. Overlay on CDI and K

```formula-note
Compression_t = compression_coeff · m_compression · Eff_t
Capacity_t = capacity_coeff · m_capacity · Eff_t
DepTerm_t = tanh(ΔD_t / 1.0)
```

```formula-note
CDI3_t = CDI_base,t
− Compression_t
+ dependency_cdi_penalty · DepTerm_t
+ 0.75 · ΔN2_t
```

```formula-note
K3_t = K_base,t
+ Capacity_t
+ 2.8 · ΔA_t
− dependency_capacity_penalty · DepTerm_t
− regression_capacity_penalty · ΔN2_t
```

```formula-note
Gap3_t = CDI3_t − K3_t
```

The coefficients `0.75` and `2.8`, like all scenario penalties, belong to the P11f10d implementation. They are not transferred to Part I as universal laws of ATD.

In this scenario implementation, the effect of changes in human agency on capacity is partly specified directly through a coefficient, while consolidation under functional external IIS ownership is allowed without a human-agency multiplier. The resulting trajectories show the consequences of these premises. They are not an independent test of the mechanism linking agency to detection of changed conditions, preservation of alternatives, and revision of problem framing.

This mechanism is not isolated as a separate dynamic component of the current implementation. Its subsequent testing requires separate representations of access to material conditions, solution methods, opportunities for redirection, and transition cost. Changing existing scenario coefficients alone does not confirm the proposed causal relationships.


## P11g7.4. Parameters of the Four Scenarios


### Ownership and Activation

| Scenario | enabled | owner_human | owner_joint | owner_ai |
|---|---:|---:|---:|---:|
| `human_owned_Nplus1` | 1.000 | 0.950 | 0.050 | 0.000 |
| `joint_owned_Nplus1` | 1.000 | 0.150 | 0.720 | 0.130 |
| `AI_owned_Nplus1` | 1.000 | 0.000 | 0.030 | 0.970 |
| `diffusion_only_N_human_Nminus1` | 0.000 | 0.000 | 0.000 | 0.000 |


### N+3 Transition

| Scenario | trigger | readiness_rate | ceiling | quality | maturity_rate |
|---|---:|---:|---:|---:|---:|
| `human_owned_Nplus1` | 0.720 | 0.200 | 0.620 | 0.920 | 0.110 |
| `joint_owned_Nplus1` | 0.670 | 0.230 | 0.680 | 0.880 | 0.120 |
| `AI_owned_Nplus1` | 0.700 | 0.300 | 0.840 | 0.840 | 0.170 |
| `diffusion_only_N_human_Nminus1` | 1.000 | 0.000 | 0.000 | 0.000 | 0.000 |


### Direct Benefits of the Overlay

| Scenario | capacity_coeff | compression_coeff |
|---|---:|---:|
| `human_owned_Nplus1` | 4.200 | 3.500 |
| `joint_owned_Nplus1` | 4.800 | 4.000 |
| `AI_owned_Nplus1` | 8.000 | 6.000 |
| `diffusion_only_N_human_Nminus1` | 0.000 | 0.000 |


### Dynamics of Dependency, Human Agency, and Regression

| Scenario | dependency_gain | dependency_recovery | agency_learning | agency_loss | nminus2_growth | nminus2_recovery |
|---|---:|---:|---:|---:|---:|---:|
| `human_owned_Nplus1` | 0.002 | 0.055 | 0.050 | 0.004 | 0.000 | 0.110 |
| `joint_owned_Nplus1` | 0.012 | 0.045 | 0.032 | 0.014 | 0.006 | 0.065 |
| `AI_owned_Nplus1` | 0.045 | 0.000 | 0.000 | 0.040 | 0.055 | 0.000 |
| `diffusion_only_N_human_Nminus1` | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |


### Penalties

| Scenario | dependency_capacity_penalty | dependency_cdi_penalty | regression_capacity_penalty |
|---|---:|---:|---:|
| `human_owned_Nplus1` | 1.500 | 1.800 | 2.200 |
| `joint_owned_Nplus1` | 1.900 | 2.100 | 2.500 |
| `AI_owned_Nplus1` | 2.400 | 2.700 | 2.700 |
| `diffusion_only_N_human_Nminus1` | 0.000 | 0.000 | 0.000 |

Complete long-form registry: `evidence/frozen/ATD/computation/P11g7/P11G7_scenario_parameter_registry.csv`.


## P11g7.5. Central Run and Ensemble

The central run uses frozen P11f10c baseline dynamics and the central N+3 parameters.

The ensemble is specified as:

```text
seed = 20260715
draws = 320
forecast_end = 2100
```

Each draw generates:

1. a common set of baseline-dynamics modifiers;
2. a common set of N+3 modifiers;
3. four scenarios with identical draw modifiers for comparability.

Most multipliers have a lognormal distribution with median `1` and hard clipping. `trigger_shift` has a normal distribution `N(0, 0.025)`. The complete exact registry of expressions is in `P11G7_uncertainty_registry.csv`.

The ensemble tests parametric sensitivity **within the selected architecture**. It does not cover all alternative functional forms.


## P11g7.6. Aggregation Rules


### Emergence of N+3

The first year in which:

```formula-note
valid_Nplus2_to_Nplus3_transfer ≥ 0.10
```

The `0.30` threshold is used as a conditional midpoint for reporting.


### Five-Year Closure

The first year starting a sequence of five annual points with:

```formula-note
∀s ∈ {t, t+1, …, t+4}: Gap3_s ≤ 0,  t+4 ≤ H
```


### Sustained Closure

The first year t from which the gap remains nonpositive through the end of the specified calculation horizon H, inclusive:

```formula-note
∀s ∈ {t, t+1, …, H}: Gap3_s ≤ 0
```

For baseline trajectories, H = 2100. Initial five-year closure is recorded separately. After conditions change, reopening of the gap and the recovery time of an applicable solution are additionally assessed. In the functional experiment, recovery is recorded when applicability losses remain below 0.25 model points for three consecutive steps; this threshold belongs to the specified experimental design.


### Envelope

For eight metrics, `p10`, `p50`, and `p90` are calculated across 320 draws for each scenario and year.


## P11g7.7. Central Results

Table 9 in §12.2 gives the results under gradual adoption. The annual values combine groups with different lengths of experience in the practice. Each group starts its scenario path with the demand, capacity, and debt reached at the time of adoption. Higher-order coordination develops with experience within the group.



The source materials include the [annual values for the four trajectories](resources/evidence/ATD-20261122/annual_comparison.csv) and the [sensitivity analysis for the two timescales](resources/evidence/ATD-20261122/sensitivity.csv). The `gap_transition` column gives the gap after accounting for the spread and consolidation of the practice. In the sensitivity table, `first_five_year_closure` denotes the first year of five-year closure.


## P11g7.8. Structural Stress Test P11g0a

The stress test is applied to the frozen AI-owned trajectory and does not alter the P11f10d baseline tables.


### Continued Decline in Independent Carriers

```formula-note
Attr_t = Attr_(t−1)
+ 0.025 · 1[N2_bounded,t ≥ 0.90] · (1 − Attr_(t−1))

ΔGap_attrition,t = 5.5 · Attr_t
```


### Increased Dependency Penalty

```formula-note
ΔGap_dependency,t = 0.5 · (2.7 + 2.4) · tanh(ΔD_t)
```


### Slower N+3 Maturation

```formula-note
lag = 8 years
DelayedCompression_t = 0.85 · Compression_(t−8)
DelayedCapacity_t = 0.85 · Capacity_(t−8)

ΔGap_slow,t =
(Compression_t − DelayedCompression_t)
+ (Capacity_t − DelayedCapacity_t)
```


### Rebound after the First Five-Year Closure

```formula-note
Rebound_t = 1 − exp(−0.05 · years_since_closure)
TotalDependency_t = tanh((external_dependency_t + ΔD_t) / 1.5)

ΔGap_rebound,t =
4.2 · Rebound_t · (0.5 + 0.5 · TotalDependency_t)
```

The combined conservative variant uses a rebound coefficient of `3.0`, with the other three stress components added together.

| Variant | Central sustained closure | Gap 2100 | Share of sustained closure |
|---|---:|---:|---:|
| Simultaneous-adoption control | 2049 | -2.14 | 73.4% |
| `carrier_attrition_after_floor` | — | 1.03 | 37.2% |
| `dependency_penalty_x1_5` | 2049 | -0.50 | 56.6% |
| `slowed_Nplus3_benefit` | 2065 | -0.63 | 57.8% |
| `post_closure_rebound` | — | 1.57 | 28.4% |
| `combined_conservative` | — | 6.84 | 0.3% |

The result shows the architectural sensitivity of AI-owned closure. It is not a new fifth scenario and is not calibrated as a more likely future.


## P11g7.9. Reproducibility

| Calculation checked | Reproduction result |
|---|---|
| Four scenario input series | Dimensions and bounds agree with the specification. No values are missing or infinite. |
| Summary statistics | Exactly reproduced. |
| Scenario envelopes | Maximum difference of `2.84 × 10⁻¹⁴`. |
| P11g0a structural test | The input tables reproduce six variants of external IIS ownership. |
| N+3 model | The portable implementation reproduces the N+3 outputs. |
| Complete calculation | P11f10b → P11f10c → P11f10d is reproduced from the inputs. |



> The P11f10b → P11f10c → P11f10d chain reproduces the central and ensemble tables of the structural calculation. The structural stress test uses its fixed outputs. In the gradual-adoption calculation, groups enter the same scenario dynamics in different years (§12.6). With simultaneous adoption and immediate consolidation, the four annual gap series reproduce the P11f10d control to within 10⁻⁸ points.


## P11g7.10. File Map

- Frozen P11f10d: `ATD/evidence/assemblies/P11F10D_BOUNDED_NPLUS3_NMINUS2/`;
- portable replay: `ATD/evidence/assemblies/P11g0a/`;
- exact appendix registries: `ATD/computation/P11g7/`;

- validation: `ATD/validation/ATD_P11g7_validation.json`.


## P11g7.11. Limits of Interpretation

This appendix does not establish:

- the causal uniqueness of the selected equations;
- statistical identification of the N+3 coefficients;
- probabilities of the four trajectories;
- exact calendar dates of transitions;
- universality of N−2;
- the autonomous ability of actual AI to own any high order;
- statistical identification and causal uniqueness of the upstream coefficients.


# Evidence and Measurement Appendix P11g8

  



## P11g8.1. Purpose and Scope

This appendix translates ATD's mechanistic constructs into a testable architecture of observations. It does not declare `N`, ownership, agency, `K_effective`, or `CDI_effective` to be directly measured quantities. Its purpose is to determine:

- which observations pertain to each construct;
- which tests can distinguish an outwardly coherent result from mastered transfer;
- how to separate functional stabilization from preservation of human agency;
- how to test recoverability without IIS-based support;
- which designs support claims about temporal sequencing and possible causality;
- where interpretation must stop.

The central rule is:

```formula-note
LatentConstruct ≠ SingleProxy

EvidenceSupport(construct) =
convergence of predeclared independent observations,
temporal order, discriminating tests and alternative-model checks.
```

No single indicator is treated as a direct measurement of the entire construct.


## P11g8.2. General Measurement Architecture


Figure P11g8-1. How observable features support or weaken an inference about a latent mechanism.

```mermaid
flowchart LR
    O1["System behavior and work telemetry"] --> V["Set of measurable features"]
    O2["Work artifacts and decision versions"] --> V
    O3["Outcomes and amount of rework"] --> V
    O4["Test of the ability to reconstruct a decision"] --> V
    O5["Performance without information-intellectual system support (fallback without IIS)"] --> V

    V --> D["Inference that discriminates between competing explanations"]
    A["Alternative explanations of the observed outcome"] --> D
    T["Temporal sequence of changes"] --> D
    D --> L["Support for an inference about a latent mechanism (latent construct)"]
    L -.-> G["Not a direct measurement or a universal scalar"]
```

Every pilot requires four levels of outcomes:

1. **Proximal mechanism:** switching, context recovery, dependency coverage, verification, and handoff loss.
2. **Intermediate process:** rework, delays, defects, implementation predictability, and handoff quality.
3. **Agency contour:** framing, redirection, reconstruction, and retention after support removal.
4. **Distal outcome:** durability of results, the number of independent carriers, external dependency, and rebound in complexity.


## P11g8.3. Orchestration Order `N` and Valid Transfer

Order `N` cannot be measured by the number of tasks, answer length, complexity of terminology, or a participant's position. The unit of observation is a **connected decision episode** containing a set of interdependent `N−1` decisions, a common dependency model, and subsequent decomposition.


Table P11g8-1. Feature vector for orchestration order and valid transfer.

| Dimension | Observable feature | Minimum test | What defeats a strong inference |
|---|---|---|---|
| Dependency coverage | Share of critical dependencies identified before implementation | Independent expert dependency map | Dependencies added only after an error |
| Internal coherence | Absence of incompatible decisions and hidden conflicts | Adversarial review / conflict check | Coherence exists only in the text |
| Decomposition | Executable subdecisions traceable to the overall model | Implementation by another team | The outcome cannot be decomposed without its author or AI |
| Predictability | Agreement with expected timing, risks, and implementation behavior | Preregistered forecast versus outcome | Success is explained post hoc |
| Rework reduction | Fewer revision cycles at comparable complexity | Matched baseline / crossover | Speed increased, but rework and defects also increased |
| Transfer | Application of the model to a changed task | Perturbation task | Only the original template is reproduced |
| Independent reconstruction | Recovery of grounds and constraints without the original support | Delayed reconstruction test | The participant can only repeat a prepared answer |

The recommended pilot outcome is a dimensional profile, not a single `N-score`. Classification of a transition `N → N+1` requires convergence: improvements in the artifact, implementation, rework, and independent reconstruction must occur together and persist on a changed task.


## P11g8.4. Decision Ownership and Human Agency

Ownership is defined by the distribution of actual actions in the decision cycle, not formal responsibility. Each stage records who performed the initial operation, who could substantively modify it, and who can reproduce its grounds.


Table P11g8-2. Map of actual ownership.

| Stage | Observable question | Human-owned | Joint-owned | External-owned |
|---|---|---|---|---|
| Framing | Who defined the problem and success criteria? | Human | Jointly | The external contour supplied the frame; the human accepted it |
| Model | Who constructed the causal and dependency structure? | Human | Jointly, with traceable contributions | The human cannot reconstruct the model |
| Alternatives | Who generated and compared options? | Human | Jointly | Options and comparison are external |
| Choice | Who selected the trajectory and its grounds? | Human | Shared choice | The human gave formal approval |
| Redirection | Who can change the frame and reject a prepared path? | Human | Both sides | The external system effectively defines the solution space |
| Consequences | Who learns from the outcome and updates the model? | Human | Jointly | Updating remains within the external contour |
| Reconstruction | Who reproduces the grounds without support? | Human | The human retains sufficient reconstruction | The human cannot reconstruct the decision |

Human agency is not reducible to ownership, but its preservation requires at least the ability to form an intention, choose, redirect, and accept consequences. External IIS ownership is a functional classification of operation allocation and does not attribute human moral or legal agency to AI.


## P11g8.5. Independent Reconstruction Test

The test is conducted after the main task has been completed and, where possible, after a delay. The original AI dialogue, prepared diagram, and final artifact are temporarily unavailable.


Figure P11g8-2. Independent reconstruction protocol.

```mermaid
flowchart LR
    A["Main task"] --> B["Delay"]
    B --> C["Removal of the original support"]
    C --> D["Reconstruct the problem, model, and constraints"]
    D --> E["Name the alternatives and explain why they were rejected"]
    E --> F["Apply to a changed task"]
    F --> G["Compare with the reference and the original solution"]
```

Minimum outputs:

- completeness of dependency reconstruction;
- accuracy of constraints and conditions of applicability;
- ability to explain why alternatives were rejected;
- recognition of one's own uncertainties;
- transfer to a perturbation task;
- time and number of prompts;
- discrepancy between initial confidence and actual reconstruction.

The test should not assess verbatim memory. Its subject is retention of the working model and the ability to generate the solution again.


## P11g8.6. Recoverability and External Dependency

Recoverability is the ability to continue, restore, or safely degrade work when a particular IIS-based support, provider, model, dialogue memory, or external orchestration contour disappears.

Three modes are recommended:

1. **Fallback:** the task is performed without the original IIS-based support.
2. **Degraded support:** a less capable system or one without the history is available.
3. **Transfer:** work is handed off to another person or team using retained traces.


Table P11g8-3. Dimensions of recoverability.

| Channel | Metric | Interpretation |
|---|---|---|
| Continuation | Share of critical functions preserved without the original support | Functional robustness |
| Time | Time to restore a working state | Cost of dependency |
| Quality | Change in errors, rework, and decision quality | Depth of internal-model loss |
| Handoff | Another participant's success in working from traces | Strength of external memory and handoff |
| Redirection | Ability to change goals and constraints without the original AI | Preservation of ownership |
| Learning | Change in performance on repeated fallback | Recovery of practice |

A separate adaptation test examines a change in a material condition while the original support remains operational. In such an episode, the external system remains available, but the previous problem formulation or solution method requires revision. This distinguishes the consequences of losing a tool from limits on the ability to change a solution.

Observations separately record detection of the new constraint, initiation of revision, available approaches, time to a justified change, result quality, and full transition cost. The reserve is assessed through differences in grounds and methods of action and through their applicability to changed conditions. A subsequent task tests whether the relevant participants in distributed work retained the method they mastered.

Comparison of episodes accounts for baseline qualification, task complexity, support quality, resource constraints, and the allocation of authority. Observations of agency and functional outcomes are defined separately so that answer quality is not used simultaneously to define agency and to prove its influence.

Deterioration only after support removal primarily supports an explanation in terms of external dependency. Additional deterioration when conditions change while support remains available may support the hypothesis of constrained revision, provided the corresponding process sequence is established and alternative explanations are considered. Compensation for lost functions by another participant is accounted for when moving from a local inference to a system-level assessment.

`external_dependency` remains a dimensionless intensity index. It may include failure cost, inability to reconstruct the model, lock-in, skill decline, and concentration of critical functions. Values above one are permissible for an internal index and are not interpreted as a share or probability.


## P11g8.7. `CDI_effective`, `K_effective`, and `SysDebt`


### Pressure

Proxies for `CDI_effective` are grouped by channel:

- active work information per participant;
- density of incoming events;
- number of active dependencies;
- update velocity;
- coordination demand;
- cost of verifying AI outputs;
- repeated requests and rework;
- pressure at heavily loaded nodes.

Email is one channel and does not substitute for messaging, video meetings, task systems, documents, code repositories, or AI chats.


### Capacity

Proxies for `K_effective` should include:

- decision quality under comparable pressure;
- recovery time after interruption;
- stability of context retention;
- ability to work with several dependencies;
- verification accuracy;
- transfer to a new task;
- independent reconstruction;
- preservation of performance during fallback.


### Systematization Debt

`SysDebt` is approximated through a separate vector:

- age of unverified decisions;
- share of obsolete or contradictory artifacts;
- orphaned decisions without an owner or grounds;
- cost of finding the current version;
- handoff loss;
- number of repeated explanations;
- rework caused by incomplete traces;
- discrepancy between formal and actual work.

The same observed episode cannot automatically be counted as an increase in `CDI_effective`, a decline in `K_effective`, and an increase in `SysDebt` simultaneously. Channels must be assigned in advance or estimated in a model with explicit error dependence.


## P11g8.8. Minimum Pilot Design

The preferred design is a randomized or stepped rollout with a comparable baseline. When randomization is impossible, crossover, matched controls, or interrupted time series with predefined outcomes are used.

Minimum conditions:

- a consistently defined task unit;
- prior assessment of complexity and dependencies;
- modes of `no AI / AI as support / structured joint work`;
- preserved versions of problem formulations, answers, edits, and decisions;
- a delayed reconstruction test;
- controlled fallback;
- observation of rework and downstream errors;
- separate identification of heavily loaded nodes;
- recording of incidents and environmental changes.


Table P11g8-4. Minimum pilot dataset.

| Block | Required fields |
|---|---|
| Identification | episode_id, actor_id pseudonym, team, role, domain |
| Time | start, end, interruption windows, delayed-test time |
| Task | version, baseline complexity, critical dependencies, success criteria |
| AI | system/model class, mode of use, context availability, generated artifacts |
| Process | prompts/actions, human edits, alternatives, decisions, handoffs, review events |
| Outcome | quality, defects, cycle time, rework, predictability, downstream outcome |
| Ownership | framing, model, choice, redirection and consequence owner |
| Reconstruction | recovered dependencies, constraints, alternatives, transfer score |
| Fallback | retained functions, recovery time, quality loss, assistance required |
| Load | active information, events, meetings, messages, verification time |
| Debt | stale artifacts, orphaned decisions, search and reconstruction cost |
| Context | shocks, staffing, policy or tooling changes, missingness flags |


## P11g8.9. Matrix of Evidentiary Roles in the Current Corpus


Table P11g8-5. Evidentiary roles.

| Layer | Status | What it supports | What it does not establish |
|---|---|---|---|
| Local studies and pilots | observed / external evidence | Interruptions, recovery, coordination tax, structuring interventions | The macrothreshold and future scenarios |
| P04 | observed episode | Heavy tail of event load | A universal tail multiplier |
| P05 | triangulated episodes | Concentration of coordination at decision centers | A single global causal explanation |
| P07c | analytically reconstructed | CWCI outcome vector and composite dynamics | Direct `K_cog` |
| P08 | analytically reconstructed | Phase dynamics of observed shock density | A universal lag and causal threshold |
| P11f10b | reconstructed backcast | Compatibility of the historical pattern with the model | Mechanism uniqueness and causal identification |
| P11f10d | synthetic | Differences between four ownership architectures | Probability and exact dates |
| P11g0a | synthetic stress | Sensitivity of AI-owned closure to secondary loops | A more likely fifth scenario |
| P11g7 implementation | Numerical verification | Reproduction of reference tables and the full calculation from source inputs (§P11g7.9) | Empirical validation of the causal mechanism |
| P11g8 | measurement protocol | A testable program for future pilots | An empirical result already obtained |


## P11g8.10. Causal Discipline and Limitations

The minimum set of alternative explanations includes:

- baseline qualification and self-selection;
- differences in task complexity;
- team structure and management quality;
- changes in tools and processes;
- economic and institutional shocks;
- learning and novelty effects;
- changes in participant composition;
- incomplete telemetry;
- reverse causality: stronger participants are more likely to choose a particular AI mode.

A causal inference requires a temporal sequence:

```text
Change in the mechanism
→ change in the proximal process
→ change in rework / quality / handoff
→ change in reconstruction and recoverability
→ sustained outcome
```

If only output changes, without improved dependency coverage, reconstruction, or downstream outcomes, this is insufficient to infer valid order transfer.

Interpretation must stop if:

- there is no comparable baseline;
- the task or criteria changed materially;
- data on downstream errors are unavailable;
- reconstruction was tested with access to the original answer;
- fallback does not distinguish loss of the tool from loss of the model;
- one proxy is used to confirm several independent constructs;
- the status of data or missingness cannot be reconstructed.


## P11g8.11. Measurement criteria and remaining empirical questions

The constructs, their scope, and the vectors of observable features are defined. The protocol specifies independent reconstruction and recovery tests and the minimum data for a pilot. Validated scales of orchestration order, ownership, and agency are unavailable. A large-scale pilot of the protocol has not been conducted, and the full sequence of transitions has no established causal identification.


Orchestration order, decision ownership, and agency are assessed separately.


## Limits of Scenario Inference

ATD provides a research framework, a scenario model, and a measurement protocol. Distant closure dates and the possibility of IIS-mediated functional stabilization are conditional. Estimating trajectory probabilities requires separate data and probabilistic calibration. The observations remain compatible with multiple causal explanations of macrosystem dynamics.

Section 12.2 describes four ownership architectures under gradual adoption. Structural test P11g0a examines the sensitivity of external IIS ownership to six sets of assumptions under simultaneous adoption. The calculation excludes the semantic layer. P11g7.9 describes numerical reproducibility; P11g8.11 gives the conditions for measuring order, ownership, and human agency.

# Appendices A–H

| Appendix | What readers can verify |
|---|---|
| A. Glossary | Terms used in Part I, their English equivalents, and formula notation. |
| B. Evidentiary foundations | Links between claims and sources, units of observation, and supported inferences (§§8–10, P11g8.9). |
| C. Measurement architecture | Observable indicators and how to test them under protocol P11g8. |
| D. Figure and table map | How figure and table identifiers correspond to the calculations that produced them. |
| E. Direct losses | The order of magnitude of direct losses under the R3a calculation parameters. |
| F. Lag of the second risk | How the lag varies with scenario conditions (§6.16 and §10). A universal lag and transition probability have not been estimated. |
| G. Third risk | Conditions for norm entrenchment (§10.5, §12, and P11g8). Estimating cohort dynamics requires observations. |
| H. Summary of three risks | Mechanisms of the three risks in relation to the four trajectories in §§11–12. The indicators have different units. |


### Appendix A. Glossary of Variables and Working Terms

The glossary pairs Russian terms with English equivalents and the symbols used in formulas. A blank symbol cell indicates that the concept has no separate model variable.

Some terms belong to ATD's own operational layer. Cognitive capacity of the system of cognition (`K_cog`) denotes the overall resource limit, while adaptation to complexity is work that consumes this resource alongside substantive activity, coordination, recovery, and debt servicing. The normalized effective cognitive density indicator (`E_CDI_norm`), normalized cognitive capacity (`K_cog_norm`), and proximity-to-adaptation-threshold coefficient (`rho_ATD`) form a heuristic formal layer: raw cognitive density (`CDI`) and cognitive capacity cannot be represented as homogeneous quantities without a common normalized scale. The M-contour is used only as a source model to explain strategy selection under limited resources; the detailed mechanics of the mobilization budget (`M_budget`), stress-dependent mobilization budget (`M_stress`), task version (`TaskVersion`), and actual nesting depth (`N_depth_actual`) remain in THM.


Table 19. Glossary of ATD variables and working terms.

| Russian term | English equivalent | Symbolic notation | Brief definition | Role in ATD |
|---|---|---|---|---|
| Когнитивная система | cognitive system |  | The execution contour—a cognitive agent or distributed cognitive system—that performs intellectual work, retains the model, verifies the result, and produces a trace | Shows where cognitive work is performed; not identical to the enabling system of cognition |
| Распределённая когнитивная система | distributed cognitive system |  | A stable carrier of joint cognitive work distributed among people, IIS-based supports, roles, and artifacts | General designation for the carrier of distributed cognitive work; a particular temporary assembly is called a system configuration |
| Система когниции | system of cognition |  | The enabling layer: people, supports, documents, interfaces, roles, procedures, rhythms, IIS-based supports, environmental memory, and verification | The central object of analysis of total cognitive demand (`D_cog`) and cognitive capacity (`K_cog`) |
| Номинальная порция когнитивного цикла | nominal cognitive-cycle portion |  | The minimum accounted-for portion of cognitive work that must be opened, retained, verified, and closed with a sufficient trace | Basis for the operational interpretation of `CDI` |
| Когнитивная плотность | cognitive density | `CDI` | The number of nominal cognitive-cycle portions that a system of cognition must support per unit of time | Specifies the required load on the system of cognition |
| Эффективная когнитивная плотность | effective cognitive density | `effective CDI` | Cognitive demand actually operating after accounting for supports, handoff losses, recovery, rework, and systematization debt | Shows how weak traces and accumulated debt increase future work costs; only the normalized form is used in threshold comparisons |
| Когнитивная ёмкость системы когниции | cognitive capacity of the system of cognition | `K_cog` | The system's bounded ability to support the aggregate cognitive flow over a comparable working window without sustained deterioration in decision quality, adaptation, coordination, and recovery | The overall resource limit; adaptation work consumes it alongside other components of the flow |
| Доступная когнитивная ёмкость | available cognitive capacity |  | The portion of `K_cog` remaining after current work, coordination, recovery, `SysDebt` servicing, and the necessary reserve | The resource remainder in a particular window, not a separate constant parameter |
| Общий когнитивный спрос | total cognitive demand | `D_cog` | Aggregate demand from substantive, adaptation, coordination, and recovery work and debt servicing | A heuristic aggregate layer; not automatically identical to external cognitive-load constructs |
| Предметная работа | task work | `W_task` | Cognitive work involved in framing, solving, executing, and verifying current substantive tasks | A component of `D_cog` |
| Адаптационная работа | adaptation work | `W_adapt` | Work involved in detecting mismatch, restructuring models and strategies, and verifying and consolidating changes | A component of `D_cog`, not a separate resource |
| Координационная работа | coordination work | `W_coord` | Work involved in coordinating actions, roles, and dependencies and handing off context | A component of `D_cog` |
| Восстановительная работа | recovery work | `W_recovery` | Work involved in recovering context, correcting errors, and reassembling the grounds of a decision | A component of `D_cog` |
| Обслуживание долга систематизации | systematization-debt servicing work | `W_debt` | Work necessary to maintain functioning with accumulated `SysDebt` | A component of `D_cog` and a channel reducing available capacity |
| Нормированный эффективный CDI | normalized effective CDI | `E_CDI_norm` | A normalized proxy for cognitive demand actually operating after additional costs are accounted for | Used only for comparison with `K_cog_norm` on a common scale |
| Нормированная когнитивная ёмкость | normalized cognitive capacity | `K_cog_norm` | A normalized proxy for cognitive capacity on a common analytical scale | Not presented as a direct measurement of `K_cog` |
| Коэффициент близости к адаптационному порогу | adaptation-threshold proximity ratio | `rho_ATD` | The heuristic ratio `E_CDI_norm / K_cog_norm`, indicating the proximity of demand to capacity | A formal framework, not a validated universal index |
| Адаптация к сложности | adaptation to complexity |  | The portion of the overall cognitive flow directed toward restructuring models, strategies, skills, roles, traces, and external supports in response to changing environmental complexity | A neutral general process and a distinct type of cognitive work; does not mean acceptance or mass adoption of technology |
| Адаптационный цикл | adaptation cycle |  | The sequence: mismatch → model reconstruction → strategy selection or construction → verification → consolidation | One portion of adaptation work consuming cognitive capacity |
| Расширяющая адаптация | expanding adaptation |  | A direction of adaptation-cycle completion that expands the available class of tasks and strategies, preserves verification and transfer, and reduces future cognitive cost | Increases available cognitive capacity relative to comparable demand and helps retire `SysDebt` |
| Эрозивная адаптация | eroding adaptation |  | A direction of adaptation-cycle completion that preserves current results by narrowing the repertoire, weakening verification and transfer, and increasing dependence on substitution | Shifts part of the cost into the future, increases `SysDebt`, and reduces available cognitive capacity |
| Локальный адаптационный вектор | local adaptation vector |  | The direction of change in an episode defined by `node × TaskVersion × window × position`: expanding, eroding, mixed, or indeterminate | A unit of substantive assessment; describes the outcome of a local adaptation cycle, not a permanent personal property |
| Системная результирующая адаптации | system-level adaptation resultant |  | The system-weighted distribution of local adaptation vectors accounting for criticality, dependencies, reversibility, duration, and propagation | Connects local responses to an observable system-level trace and is not reducible to a simple average or a single scalar |
| Адаптационный порог | adaptation threshold |  | A gradient region in which aggregate cognitive demand, including adaptation work, approaches or persistently exceeds the system's cognitive capacity | The central diagnostic point of reference; neither a separate resource nor a single exact crossing date |
| Градиент адаптационного порога | adaptation-threshold gradient |  | A gradual transition from a regime with a margin through a mixed regime to sustained excess of demand over capacity | Prevents interpretation of the threshold as a binary point; may be described formally through `rho_ATD` |
| Пороговая зона | threshold zone |  | A diagnostically observable region of sustained increases in overload, weak traces, reactivity, unfinished cycles, and loss of predictability | An empirical projection of the adaptation threshold, not identical to a single formal boundary |
| Долг систематизации | Systematization Debt | `SysDebt` | The accumulated remainder of unfinished, weakly consolidated, or erosively closed substantive and adaptation cycles | Increases `effective CDI`, creates debt-servicing work, and reduces available cognitive capacity |
| Остаток незавершённой предметной работы | task-work residual | `Residual_task` | The uncompleted or incorrectly closed portion of a substantive cycle that creates future rework | One source of `SysDebt` |
| Остаток незавершённой адаптации | adaptation residual | `Residual_adaptation` | The uncompleted, insufficiently verified, or unconsolidated portion of an adaptation cycle | One source of `SysDebt` |
| Погашение долга систематизации | systematization-debt retirement | `Debt_retirement` | Reduction of `SysDebt` through cycle completion and updates to models, traces, and procedures | The subtractive component of debt change |
| Индекс когнитивной трудоспособности | Cognitive Work Capacity Index | `CWCI` | A macro-level proxy for the ability of individuals and groups to retain context, verify decisions, learn, and update models without a sustained decline in quality | Indicates the state of the human component of cognitive work capacity; not a direct measurement of total `K_cog` |
| Наблюдаемая плотность шоков | observed Shock Density Index | `SDI_obs` | A dynamic indicator of aggregate pressure from shock episodes accounting for frequency, severity, recovery duration, cascading effects, and phase shifts in systemic sensitivity | Connects phase dynamics of fragility and predictability with `effective CDI`, `SysDebt`, and the state of cognitive capacity |
| Внешняя плотность шоков | exogenous Shock Density Index | `SDI_exo` | External shock density before passage through an overloaded or unsystematized environment | Helps distinguish an external shock from a signal amplified by internal fragility |
| Передача контекста | handoff |  | Transfer of the result, grounds, constraints, and conditions of applicability to the next cycle or another participant | A critical point for preserving traces and reducing future `effective CDI` |
| Потери передачи контекста | handoff loss | `handoff-loss` | Loss of grounds, constraints, decision history, or conditions of applicability during handoff | One source of `SysDebt` and rework |
| Повторная работа | rework | `rework` | Repeated execution or reassembly of a previously closed portion of work because of a weak trace or poor handoff | An observable proxy for weak systematization |
| Качество следа | trace quality | `Trace_quality` | The extent to which a cycle's result can be reconstructed, verified, transferred, and used in the next cycle | Connects local closure to the future cost of work |
| Обновление следа за окно времени | trace update per time window | `Trace_update / ΔW` | The speed and quality of updates to reconstructible traces over a specified time interval | A bridge to THM and a proxy for systematization |
| Ограниченный ресурс решения | limited decision resource |  | A state in which time, retention, verification, attention, and reconstructible coherence are insufficient for the previous depth of solution | Explains the transition to less costly decision modes in ATD |
| Эрозия качества решений | erosion of decision quality |  | A decline in N-complexity, verification, temporal depth, and quality of current decisions under a capacity deficit | The first effect of entering the threshold gradient |
| Эрозия качества адаптации | erosion of adaptation quality |  | Incomplete restructuring of models and strategies, with weak verification and consolidation of adaptation results | The second effect; reduces the system's ability to adapt further |
| Рамка задачи | task frame | `TaskFrame` | A stable problem-formulation frame specifying the goal, constraints, and criteria for a permissible solution. | A bridge to THM; used in ATD only to describe a local adaptation episode. |
| Версия задачи | task version | `TaskVersion_i` / `TaskVersion` | A particular version of the task formulation within the frame, current for the given cycle. | A bridge to THM and the unit for locating an adaptation vector. |
| Стратегия выполнения | execution strategy | `Strategy_i` / `Strategy` | The selected way of performing and verifying the task in the current cycle. | A bridge to THM for explaining strategy selection under limited resources. |
| Бюджет выполнения | execution budget | `M_budget` | The available budget of time, retention, verification, and switching for the selected strategy. | The detailed mechanics belong to THM; in ATD this is used only as a reference to the source model. |
| Стрессовая калибровка мобилизации | stress calibration of mobilization | `M_stress` | Change in the mobilization contour under stress; not a separate consumable budget. | The detailed mechanics belong to THM. |
| Рабочий горизонт | working horizon | `H_work` | The horizon actually retained by a cognitive agent or distributed cognitive system in the current task. | A THM variable used in ATD only as an explanatory bridge. |
| M-контур | M-contour |  | An integrative model of internal prioritization under limited resources; the detailed mechanics are developed in THM | A source model for explaining transitions to solutions of lower N-complexity |
| Смещение к минимальной ожидаемой когнитивной стоимости | shift toward minimum expected cognitive cost |  | An increase in the relative weight of immediate cost, deadlines, and manageable complexity in strategy selection | A narrow bridge to the M-contour; not asserted as a universal biological law |
| Понижение уровня N-сложности рабочих решений | lower N-complexity of working decisions |  | A recurring shift toward solutions retaining fewer levels of causality, conditions of applicability, consequences, checks, and temporal depth | Connects environmental pressure to reactivity, weak traces, `SysDebt`, `effective CDI`, and `SDI_obs` |
| Сжатие режима решения | decision-mode compression |  | An observable shift toward faster, formal, template-based, or defensively rapid modes of task closure | In diagnostics (§8) and the scenarios (§12), one sign of a decline in the N-complexity of working decisions |
| Полная реактивность | full reactivity |  | A regime in which the task as a whole shifts to a short, template-based, or low-recursion solution method | A diagnostic refinement of the predictive–reactive channel |
| Фрагментальная реактивность | fragmental reactivity |  | A regime in which the overall assembly appears coherent, but individual decomposed fragments are solved using simpler moves | Explains hidden weak nodes within an outwardly well-developed assembly |
| Фактическая глубина вложенности | actual nesting depth | `N_depth_actual` | The depth of nested levels actually retained and developed in the given decision cycle. | Used in ATD only as a bridge to THM; the detailed apparatus remains in THM. |
| Ложная адаптация | false adaptation |  | A diagnostic discrepancy in which measurable output improves without a confirmed reduction in future cost, retirement of `SysDebt`, or expansion of reproducible ability | Often conceals an eroding vector, but is not its full synonym |
| ИИС-усиление | AI augmentation |  | Use of AI to expand available ability, verification, learning, transfer, or resources for more complex work | A separate axis of the mechanism; does not guarantee expanding adaptation |
| ИИС-замещение | AI substitution |  | Transfer of an operation or part of a solution to an IIS contour in place of human execution | A separate axis of the mechanism; becomes eroding when independent reconstruction, verification, transfer, and fallback ability for independent execution are lost |
| Зависимость от замещения | substitution dependency |  | A state in which maintaining results requires external execution of an operation without preserved independent reconstruction, verification, and transfer | A mechanism of eroding adaptation and a possible source of `SysDebt` |
| Измеримый результат | output | `output` | An observable product of work: a document, report, decision, metric, action, or artifact | Needed to distinguish actual from false adaptation |
| Ключевые показатели эффективности | key performance indicators | `KPI` | Formal indicators used to assess performance | May support management or conceal false adaptation |
| Прямые системные координационные и контекстные потери ATD | direct systemic coordination and context losses | `Direct_ATD_Loss` | A scenario estimate of the annual cost of losses from repeated context recovery, weak handoffs, revisions after errors, verification friction, and reduced decision quality | Provides the magnitude layer for ATD's economic projection |
| Валовой внутренний продукт | Gross Domestic Product | `GDP` | The macroeconomic basis of the calculation | The first factor in the scenario decomposition |
| Доля трудового дохода | labor income share | `LaborShare` | The share of the economy associated with the labor / human-involved base | Narrows the calculation from the entire economy to human work |
| Доля когнитивно-координационной работы | cognitive-coordination share | `S_cogcoord` | The share of the labor base in which coordination, context, verification, communication, and recovery of meaning are material | Calibrated through work about work, communication time, search cost, and other indirect indicators |
| Зона повышенной когнитивной плотности | elevated cognitive-density exposure | `E_CDI` | The share of the cognitive-coordination base exposed to elevated `CDI / effective CDI` | Calibrated through fragmentation, interruptions, search friction, uncertainty, and overload |
| Чистая интенсивность потерь | net loss intensity | `L_net` | The share of net losses after controlling for overlap between loss channels | Protects the calculation against double counting |
| Системная предсказуемость | systemic predictability |  | The system's ability to explain its actions, predict consequences, and retain the boundaries of applicability of decisions | The main qualitative proxy for distance to the threshold zone |
| Реактивность | reactivity |  | A shift toward short responses to urgent inputs instead of reconstructing the model and preventing recurrence | Reinforces the threshold feedback loop |
| Системный лаг | systemic lag |  | The accumulated lag of the system of cognition behind the environment's complexity, speed, and connectivity | The retrospective layer of section 10 |
| Сценарная развилка | scenario fork |  | A conditional point at which the subsequent trajectory depends on the cognitive-capacity margin relative to demand, the direction of adaptation, `SysDebt`, `effective CDI`, and systematization quality | The basis for the scenario forecast in section 12 |


#### A.1. Model Terms and Variables


Table A-RC-1. Correspondence between model terms and variables.

| Active term | Symbol | Canonical meaning | Limitation |
|---|---|---|---|
| Baseline environmental pressure | `CDI_base` | Operational construction of digital-pressure channels | Weights depend on the domain |
| Effective pressure | `CDI_effective` | The actually operating analytical proxy for demand after debt, friction, and compression | Not identical to `D_cog` |
| Effective available capacity | `K_effective` | Actually available portion of `K_cog` | Part of the total resource; `adaptive_capacity` denotes a different measure in calculation P11c2-E14 |
| Effective gap | `Gap_effective` | `CDI_effective − K_effective` on a common scenario scale | Closure does not establish agency |
| Orchestration order | `N` | Coordination of a flow of interdependent `N−1` decisions | Not identical to `N_depth_actual` |
| Valid order transfer | `ValidTransfer` | A sustained increase in order with dependency coverage, decomposition, and reconstruction | Not measured by textual coherence |
| Decision ownership | `ownership` | Actual participation in framing, modeling, selection, and redirection | A formal signature is insufficient |
| Human agency | `agency` | Ability to be a source of choice and responsibility | Not attributed to AI as a moral or legal status |
| External dependency | `external_dependency` | Intensity of unrecoverable dependency | A dimensionless index, not a share |
| `N+3 / N−2` boundaries | — | Boundaries of the current comparative modeling | Not universal limits of humans or AI |

ATD describes the resource limit in terms of the cognitive capacity of a system of cognition. “Adaptive capacity” carries the meaning given by the external source that uses the term. `Adaptation to complexity` denotes system change under the pressure of complexity. The terms `adoption`, `mass adoption`, and `technology adoption` refer to the acceptance or diffusion of a practice. Minimum expected cognitive cost describes a bias in strategy selection. The principle of least effort has a broader scope.


#### A.2. THM↔ATD Cross-Model Crosswalk


Table A-RC-2. Boundaries of transfer between THM and ATD.

| THM | ATD | Connection | Required limitation |
|---|---|---|---|
| Working horizon (`H_work`) | Effective available capacity (`K_effective`) | The state of a human or distributed carrier affects available system capacity | The measures belong to different levels and are not identical |
| Actual nesting depth (`N_depth_actual`) | Orchestration order (`N`) | Reduced solution depth decreases the likelihood of independently retaining orchestration | `N_depth_actual ≠ N`; the transition `N→N+1` is not itself horizon expansion |
| Net effect of support (`Support_net`) | Valid transfer (`ValidTransfer`) | Beneficial support may reduce cost and support transfer | Positive `Support_net` does not guarantee preserved ownership or agency |
| Working-model ownership / cognitive authorship | Decision ownership (`ownership`) | Both layers require reconstruction of grounds and substantive redirection | Cognitive authorship concerns the semantic assembly of an artifact; ownership concerns the decision cycle |
| External co-processor and IIS-based support | External IIS ownership of orchestration | An external contour may functionally retain a higher order | Functional IIS ownership does not mean expansion of human `H_work` and does not attribute human agency to AI |
| Trace and working-model update (`Trace_update`, `ΔW`) | `SysDebt` and valid transfer | A complete trace reduces the cost of repeated reconstruction and helps reduce debt | There is no direct scalar identity between the variables |
| Distributed cognitive system | System of cognition | The former performs distributed work; the latter enables that work | Execution and enabling contours must not be conflated |
| Lower actual N-complexity of a solution | Erosion of the order of independent participation | Sustained simplification may reduce orchestration ability | The THM term does not imply an automatic change in ATD's system-level order `N` |


### Appendix B. Registry of Evidentiary Foundations and Claim Boundaries

This appendix distinguishes formal architecture, observed data, analytical constructions, and synthetic bridges. Compatibility among several sources strengthens the interpretation of a particular component while preserving differences in observational units and the prohibition on automatic causal combination.

The complete 2024 and 2025 CWCI values use the ONS sickness absence tables and the HSE tables for stress and working days lost. Both annual values use the same scale. As of 19 November 2026, the sources reviewed in §9 contain no comparable annual CDI value for 2026. In the central conditional continuation, the gap between demand and available capacity (Gap) rises from 5.64 in 2025 to 10.23 in 2030. With gradual adoption of new practices, the gap stays closed through 2100 from 2054 under human ownership and from 2055 under shared ownership. Under external IIS ownership the gap is closed from 2060 through 2094 inclusive and reopens in 2095. With technology diffusion and no increase in the order of orchestration, the gap persists through 2100.

The evidence register connects claim identifiers to publications, fixed datasets, and analytical calculations. These three types of evidence allow readers to trace the data and the reasoning behind each claim.


#### B.0. How claims relate to their evidence


Table B-RC-1. Current evidentiary roles.

| Layer | Supports | Does not support |
|---|---|---|
| P04 / P05 | Heavy-tailed load and decision centers | A universal global multiplier |
| P07c | Reconstructed CWCI outcome vector | Direct measurement of `K_cog` |
| P08 | Phase dynamics of `SDI_obs` | Direct `Gap → shock` causality |
| P11f10b | Historical compatibility of the pattern and the 2018–2020 interval | Uniqueness of the causal model |
| P11f10c / P11f10d | Conditional higher-order scenarios | A calendar or probabilistic forecast |
| P11g0a | Structural sensitivity of the AI-owned conclusion | A fifth canonical scenario |
| P11g8 | A testable measurement protocol | Empirical validation already performed |
| Numerical reproduction | Agreement with reference tables | Causal validation of the model |
| Comparison of THM and ATD | Correspondences in terminology and levels of analysis | Identity of individual and system-level constructs |
| Source provenance | Links from claim identifiers to supporting material | Stronger evidentiary status of the claim itself |

#### B.1. Families of Evidentiary Foundations

**Foundations for comparison.** The comparison covers multilevel information overload in the digital environment; architecture-dependent IIS effects; dynamic models of complexity costs; critical transitions; sociotechnical entrenchment; polycrisis; and systemic risk. Structural-demographic theory is registered as a substantive alternative causal model, and planetary boundaries as an independent external source of pressure. These sources strengthen particular components and bridges across levels but do not establish the complete ATD cascade.

| Family | Role in ATD | Permissible conclusion | Boundary |
|---|---|---|---|
| Digital information overload | Direct foundation | Load arises at individual, platform, and environmental levels | Does not establish a civilizational cascade |
| Human–IIS interaction and learning | Direct foundation and constraint | Results depend on task architecture; output is not equivalent to growth in ability | Does not establish universal harm or benefit |
| Complexity costs and critical transitions | Bridge across levels | Diminishing returns, loss of recoverability, and nonlinear transitions are possible | Does not validate particular ATD series as early-warning signals |
| Polycrisis and systemic risk | Bridge across levels | Shocks may cascade through shared stresses and feedback | Does not establish cognitive causality |
| Structural-demographic theory | Independent alternative | Instability may have a political-demographic mechanism | Requires comparative testing |
| Planetary boundaries | External pressure | Biophysical overshoot creates an independent risk | Does not establish ATD's internal mechanism |


Table 20. Families of evidentiary foundations.

| Family | Role | Status | Boundary |
|---|---|---|---|
| P04: internal email events | Heavy tail and persistence | scoped empirical | One historical dataset and one channel |
| P05: network / IETF / AI review | Functional centers of control | scoped triangulation | Different units of observation; no common W |
| P06: software rework | Multicomponent trace of revision | scoped + architecture | No causal P04→P06 link |
| P07/P07c: CWCI | Outcome vector and analytical composite | official panels + analytical | Neither CDI nor a single latent factor |
| P08: WUI/GEPU/GPR | Phase surface of SDI_obs | scoped analytical | No fixed cycle |
| P09: joint analytics | Agreement and lag constraints | analytical limit | No causal lag |
| P11d3: retrospective synthesis | Joint window of adjusted CDI, CWCI, and SDI_obs | cross-domain analytical synthesis | Different statuses, geographies, and units; no causal threshold point |
| P09bR2: IRI evidence synthesis | Conditional mechanism of norm transmission and entrenchment | Supported synthetic pathway | No scalar, date, or population-level decline |
| AI diffusion / policies | Context of practice diffusion | Bounded context | Technology adoption ≠ substitution ≠ norm entrenchment |
| P11d4: direct losses from Risk 1 | Nonlinear ranges of direct losses for 2026–2035, calculated from the 2026 estimates of `Direct_ATD_Loss` and scenario functions for pressure and compensation | D2: synthetic scenario | Constant 2026 US dollars. The calculation does not specify probabilities or GDP growth, or directly extrapolate CWCI. |
| P11d5: variable lag of the second risk | P09 lag grid + normalized P11d4 trajectories | D2 synthetic scenario with analytical boundary | The 0–5-year window does not specify causal weights; the index is not an SDI_obs forecast, probability, or monetary estimate |
| P11d6: intergenerational risk | Normalized P11d5 corridor + P09bR2 contextual proxies | D2: multidimensional synthetic scenario | No unified GNR/IRI, probability of irreversibility, observed cohort decline, or calendar date of norm entrenchment (lock-in) |
| P11d7: integrated forecast architecture | Key outputs of P11d4, P11d5, and P11d6 | D2: integrated synthetic scenario synthesis | Different units and horizons are preserved; no single composite indicator, probability, or estimated causal transition |

#### B.2. Claim matrix


Table 21. Claims, evidence, and scope of inference.

| ID | Section | Type of evidence | Supported claim | Scope | What requires separate evidence |
|---|---|---|---|---|---|
| ATD-P10-C01 | ATD front / §1 / §4 | formal_architecture | ATD's primary unit of analysis is the person as a cognitive node × comparable working window × task version × position in the distributed flow. | This is a model definition, not an empirical result. | The inference applies to a person in a particular task, time window, and flow position. |
| ATD-P10-C02 | §§6–7 system state | formal_architecture | System state must be represented simultaneously through the typical node, the distribution of nodes, system-weighted pressure, and the share of influence associated with overloaded nodes; systemic weight belongs to a decision episode, not to a person as a permanent property. | A single numerical weight W_i has not been identified. | The system state depends on the distribution of roles and episode weights. |
| ATD-P10-C03 | §6.6 / §9 | scoped_empirical | In the organizational email dataset examined, load measured by internal communication events has a heavy-tailed distribution: a small group of nodes receives a disproportionate share of events, and part of the tail persists across windows. | This is an event proxy from one channel and one historical organization; it does not measure minutes, NodePressure, or a universal share of overloaded people. | The shares apply to the observed sample. Email activity is an indirect indicator of load. |
| ATD-P10-C04 | §6 / §9 | scoped_empirical | The load tail may overlap with functional coordination and control centers: this is supported by a network check using the same data, independent IETF role aggregates, and the episode-level tail of human review in AI-agent PRs. | The sources use different observational units; common W_i and decision-center identification accuracy have not been estimated. | Communication volume alone does not establish a decision's systemic weight. |
| ATD-P10-C05 | §6.6 / Appendix C | scoped_empirical_boundary | The system-level trace of rework should be retained as a multicomponent vector: size, propagation, radius, failure, delay, recurrence, testing, and provenance confidence. | The components have not been calibrated in one dataset and do not form a validated unified index. | A causal link between the P04 load tail and the P06 rework tail has not been established. |
| ATD-P10-C06 | §9 / Appendix B | analytical_empirical | CWCI is represented by heterogeneous cognitive work-capacity outcomes; a transparent composite is permissible as an analytical summary, not as a discovered single latent variable. | Geographies and outcomes partly differ; the COVID adjustment is scenario-based; PCA does not support a natural single-factor index. | CWCI describes observed outcomes at work. Its causal relationship with CDI requires separate testing. |
| ATD-P10-C07 | §6.7 / §10 | scoped_empirical | The observed macrocontext of risk and uncertainty exhibits wave-like phase dynamics: periods of relative stabilization alternate with accumulation and peak stress. | SDI_obs is an analytical surface built from selected channels, not a count of all shocks or a universal cycle. | Neither a fixed period nor a single cause has been identified. The index gives an indirect description of the macrocontext. |
| ATD-P10-C08 | §§9–10 / Appendix B | analytical_limit | CWCI and SDI_obs align in their level dynamics during 2009–2024, but detrending and conversion to changes do not identify a stable unique lag. | Few annual observations, different geographies, and common trends limit the inference. | Neither a causal direction between SDI_obs and CWCI nor a universal lag has been identified. |
| ATD-P11D3-C01 | §10.4 / Appendix B | cross_domain_retrospective | Adjusted CDI, observed/structural CWCI, and SDI_obs can be compared over the common 2009–2024 window as heterogeneous signals of pressure, functional harm, and phase sensitivity. | Standardization is visual only; CDI is reconstructed, CWCI concerns GB/UK, and SDI_obs concerns the global macrocontext; 2018–2021 is a candidate interval. | Agreement among heterogeneous signals over one interval does not identify a system index, K_cog, rho_ATD, a causal threshold date, or a complete cascade. |
| ATD-P10-C09 | Abstract / §6.4 / §9 | triangulated_boundary | The P04–P11d3 datasets are mutually compatible with ATD's architecture and can be assigned to pressure, exposure, proximal functional traces, and the lagged macrocontext. | They do not directly measure `D_cog`, `K_cog`, `rho_ATD`, total `SysDebt`, or the direction of local adaptations; observational units and populations differ. | Agreement among sources is compatible with the architecture of ATD. Causal transitions between the three risks require separate estimates. |
| ATD-P10-C10 | §10.5, §11.2 | observed_context_boundary | Rapid generative-AI diffusion and institutional responses are observable, but usage and policy-count indicators measure practice diffusion and formalization, not metadomain internalization or normative entrenchment. | Adoption rate is not equivalent to substitution dependency, ReferenceAdoption, or OwnershipGap. | The share of AI users describes diffusion. The decision norm requires behavioral observations. |
| ATD-P10-C11 | §10.5, G.1 | supported_mechanism | Intergenerational reference influence arises as conditional transmission of a prior way of acting: carriers and contact create an opportunity, while trust, perceived relevance, and actual borrowing determine the outcome. | The functional form of IRI and component weights are not calibrated. | Age, co-residence, and contact indicate opportunities for transmission. Adoption of a practice requires its own test. |
| ATD-P10-C12 | §6.7, §10.5 | synthetic_bridge | A repeated way of acting within a domain may transfer across life roles and enter a broader repertoire; ATD uses this transition as a cautious bridge to THM's metadomain operators. | Direct measurement of metadomain internalization is absent; the THM term is an interpretive bridge. | An occupational habit and a cross-domain horizon in THM refer to different scales. |
| ATD-P10-C13 | §6.12, §10.5, G.2 | synthetic_risk_mechanism | Repeated eroding closure of cycles may entrench a narrower reproducible repertoire, substitution dependency, and a sufficiency norm; in ATD, this is a long-term mechanism of norm entrenchment (lock-in) and hysteresis. | There is no direct longitudinal observation of a reduced cognitive norm becoming entrenched across society. | Actual irreversibility, its probability, and the date of full norm entrenchment have not been established. |
| ATD-P10-C14 | §11.2 / §6.4 | balanced_emerging_evidence | External IIS-based support has two systemic branches: it can strengthen and disseminate strong practices, or replace an internal operation and weaken ownership of the result; the direction depends on task architecture, verification, and preserved independent reconstruction. | Cognitive offloading is often adaptive; there is no longitudinal intergenerational proof of norm decline. | The effect of AI depends on how verification, ownership, and reproduction of a decision are organized. |
| ATD-P10-C15 | §10.5 / Appendix G | context_anchor | Cohort replacement increases the weight of practices acquired during formative years. In the UN projection the combined share of Z and Alpha among people aged 15–64 first exceeds half in 2034. | The 2034–2041 window for independent support assumes a relationship between experience and behavior. | Age weights do not determine individual ability. |
| ATD-P10-C16 | §8.4, §10.5, G | synthetic_risk_pathway | ATD's third risk is a conditional pathway in which sustained predominance of eroding cycles narrows the reproducible repertoire, increases substitution dependency, and may become a sufficiency norm as reference contrast declines. | This is a synthetically supported long-term pathway, not a measured historical curve, a generational characteristic, or a direct continuation of CWCI/SDI_obs. | Formative experience varies within cohorts. The conditional pathway does not establish cohort decline or irreversibility. |
| ATD-P10-C17 | §12 | scenario_boundary | ATD scenario figures specify a grammar of conditions and directions, not probabilities, calendar forecasts, or estimated trajectories. | All parameters and assumptions must be visible; observed and modeled layers remain separate. | The ranges describe sensitivity to assumptions. Scenario probabilities are not estimated. |
| ATD-P10-C18 | Front matter / §9 / limitations | scope_of_inference | The ATD data do not yield estimates of `K_cog`, `rho_ATD`, the total stock of `SysDebt`, the distribution of local adaptation vectors, a unified IRI/GNR, the probability of intergenerational risk, or the complete causal cascade. | Section 9.4 and Appendix B specify the units of observation and data coverage. | The qualitative diagram specifies relationships. Quantitative identification requires independent observations. |
| ATD-P11D4-C01 | §6.6 / Appendix E | scenario_forecast_boundary | The model describes direct losses from the first risk using nonlinear scenario corridors of acceleration, compensation, and plateau, anchored to a common 2026 working range. | Corridors are assumption ranges; `K_cog`, `rho_ATD`, scenario probabilities, and nominal GDP growth are not estimated. | The bounds reflect specified conditions. Linking the monetary trajectory to CWCI would require a separate mechanism. |
| ATD-P11D5-C01 | §6.7 / Appendix F | synthetic_lag_forecast_with_analytical_boundary | The model of the second risk covers a range from nearly simultaneous to multiyear pressure propagation through dependencies and SysDebt. | P09 constrains only the width of the 0–5-year window; kernels and thresholds are synthetic. | This calculation does not identify a universal lag, causal direction, future SDI_obs, monetary loss, or event probability. |
| ATD-P11D6-C01 | §8.4, §10.5, Appendix G | multidimensional_generational_scenario | The model describes the third risk using separate corridors for the reproducible repertoire, reference contrast, normative entrenchment, and return cost. | P11d5 provides only a bounded source of sustained pressure; P09bR2 supplies context, not numerical coefficients. | The four outputs retain separate scales. They do not demonstrate a decline in an observed cohort or estimate a date or probability of irreversibility. |
| ATD-P11D7-C01 | §8.4, Appendix H | D2_integrated_scenario | The three risks can be compared across common scenario families as fast, lagged, and slow contours while retaining their own units and horizons. | The comparison is an architectural synthesis; transitions have no estimated causal coefficients. | Units differ across risks. Scenario probabilities and a composite scale would require a separate model. |

#### B.3. Appendix Figures

1. Concentration and persistence of the load tail: P04 E2/E3.
2. Retrospective synthesis of adjusted cognitive density (`CDI`), the Cognitive Workforce Capacity Index (`CWCI`), and observed shock density (`SDI_obs`): P11d3 E13R. Comparing delays does not identify a unique lag.
3. AI diffusion and institutional response: ONS/Eurostat/HEPI/DfE; context of use and formalization only.
4. Cohort replacement and independent support for a change of course appear in Figure 8a (§10.5). P08 supplies demographic weights and P09b defines formative exposure. Appendix G reports sensitivity to the behavioral assumption and the effect of mentors.


#### B.4. Limits of Evidentiary Interpretation

The model does not estimate the complete causal cascade in one population or directly measure total cognitive demand (`D_cog`), cognitive capacity of the system of cognition (`K_cog`), the adaptation-threshold proximity ratio (`rho_ATD`), the full stock of systematization debt (`SysDebt`), or the distribution of local adaptation vectors. Agreement between series at the level of values does not determine causal direction. Email events are not a direct measure of cognitive demand. The Cognitive Workforce Capacity Index (`CWCI`) is not a direct measurement of cognitive capacity or cognitive density. Observed shock density (`SDI_obs`) is neither a universal shock counter nor a direct outcome of the second risk. AI diffusion does not measure substitution dependency. Age structure does not identify carriers of a cognitive norm.

For intergenerational risk, §10.5 gives a conditional window for crossing the majority threshold. An observational test would assess independent persistence and outcomes with a mentor separately. The probability and timing of societal norm entrenchment remain open.

Polycrisis, critical transitions, complexity costs, and sociotechnical regimes are bridges; they cannot serve as direct validation of `CDI`, `CWCI`, `SDI_obs`, `rho_ATD`, human agency, or scenario probabilities.


### Appendix C. Measurement Architecture

Appendix C describes observable indicators. Measurement Appendix P11g8 specifies the terms, criteria, and pilot design for testing orchestration order, ownership, reconstruction, and recoverability.

Appendix C describes how ATD can move from the theoretical loop to observable data. The main model text describes the mechanism: cognitive density (`CDI`) increases total cognitive demand; substantive and adaptation cycles compete for cognitive capacity of the system of cognition (`K_cog`); their unfinished or weakly consolidated remainders accumulate systematization debt (`SysDebt`). Debt increases effective cognitive density (`effective CDI`) through rework, recovery, and coordination while reducing available cognitive capacity through the servicing of deferred costs. The measurement architecture enables this mechanism to be tested through stable, comparable, and cautiously interpreted features.

ATD does not introduce a single universal metric that “measures the adaptation threshold.” The threshold zone appears as a configuration of features. Measurement must therefore be multilayered: some data describe incoming load, some the state of the system of cognition, some trace and context-handoff quality, some signs of decision-mode compression, and some the resulting consequences of rework, reduced predictability, and increased effective cognitive density (`effective CDI`).

The measurement architecture must not replace the mechanism with a convenient set of numbers. A metric is useful only when its location in the loop, the type of inference it supports, and the alternative explanations requiring examination are clear.


Figure 37. How observations become measurement, diagnostic, and management inferences.

```mermaid
flowchart TD
    A["Changes in adaptation under environmental pressure<br/>(ATD: cognitive pressure CDI / systematization debt SysDebt / effective available capacity K_effective)"] --> B["Observable processes and work artifacts<br/>(tasks / cycles / documents / context handoff / rework)"]
    B --> C["Measurable indirect signs of the mechanism (proxy indicators)"]
    C --> D["Pilot measurements for comparison over time and across contours"]
    D --> E{"Does the interpretation fit the proposed mechanism?"}
    E -->|"Yes"| F["Diagnostic inference about the strength or weakness of the hypothesis"]
    E -->|"No"| G["Contextual observation without diagnostic-signal status"]
    F --> H["Decision to change the environment or process<br/>(supports / work rhythms / roles / verification)"]
    H --> I["Repeated measurement and updated inference (learning loop)"]
    I --> D
```


#### C.1. Measurement Levels

Measurement in ATD comprises six levels.

1. **Mechanism:** the portion of the systemic loop to be tested—increasing cognitive density (`CDI`), task-work residual (`Residual_task`), adaptation residual (`Residual_adaptation`), weak traces, accumulation or retirement of systematization debt (`SysDebt`), increasing effective cognitive density (`effective CDI`), reduction in the available portion of cognitive capacity of the system of cognition (`K_cog`), decision-mode compression, or false adaptation.
2. **Observable manifestation:** what can be seen in work—context-handoff failure, repeated reconstruction of meaning, more rework, formal closure, weak verification, team fatigue, or more exceptions.
3. **Proxy indicator:** an observable feature that indirectly points to the mechanism but is not equivalent to it.
4. **Pilot metric:** a method of regularly recording the proxy over time, comparing it with neighboring features, and testing sensitivity to changes in the system of cognition.
5. **Diagnostic inference:** a cautious interpretation—the signal is consistent with the mechanism, strengthens or weakens the hypothesis, or requires an alternative explanation.
6. **Intervention decision:** a change in supports, roles, rhythms, verification protocols, context-handoff structure, or the way IIS-based supports are used.

This sequence protects the model against premature measurement reductionism. A single number cannot lead directly to a conclusion about the threshold. It is necessary to show which mechanism is connected to the proxy, how alternative explanations are ruled out, and whether the indicator changes after the system of cognition improves.


#### C.2. Map of Proxy Indicators

Table 22 provides an initial proxy map. It is intended for future pilots, not automatic diagnosis. Each proxy requires domain-specific operational refinement: organizations, education, medicine, scientific review, platforms, public communication, or public administration.


Table 22. Proxy indicators for ATD's measurement architecture.

| ATD contour | Possible proxies | Data sources | Cautious inference | What the proxy does not establish |
|---|---|---|---|---|
| Cognitive density (`CDI`) | Tasks and subtasks per unit of time; switches; share of tasks requiring context recovery; coordination and verification events | Task trackers, calendars, meeting records, change logs, interviews | Whether demands on the system of cognition are increasing | Does not by itself establish overload or a threshold |
| Total cognitive demand (`D_cog`) | Time and volume of substantive, adaptation, coordination, recovery, and debt-servicing work within one window | Event logs, task trackers, process maps, work diaries, interviews, sampled observations | How work is distributed among `W_task`, `W_adapt`, `W_coord`, `W_recovery`, and `W_debt` | Components overlap. Adding them requires a validated `D_cog` scale |
| Cognitive capacity of the system of cognition (`K_cog`) | Stable quality under comparable demand; access to verification; recovery after load; throughput of supports and coordination | Comparable task series, decision quality, load windows, surveys and observations, support audits | Whether the system preserves overall flow quality and a reserve at the given demand | `CWCI` is not a direct measure of `K_cog`; no universal scale is yet available |
| Threshold proximity ratio (`rho_ATD`) | Joint normalized dynamics of demand and capacity; share of local exceedances; critical tail | Future jointly calibrated `E_CDI_norm` and `K_cog_norm` panels, node-distribution metrics | Whether the system is approaching the gradient of sustained exceedance | Raw `CDI` and `K_cog` cannot be divided; `rho_ATD` remains a heuristic framework |
| Effective cognitive density (`effective CDI`) | Repeated context recovery; repeated questions; returns to resolved questions; increasing hidden coordination | Comments, chats, task and issue trackers, retrospectives, handoff maps | Whether the actual cost of the same tasks has increased | Does not automatically distinguish poor support from changes in external complexity |
| Systematization debt (`SysDebt`) | Share of unfinished or incorrectly closed substantive cycles; adaptation without model and procedure updates; rework; weak decision logs; handoff loss; dependence on “memory carriers” or external substitution; completion and retirement of old residuals | Task and change trackers, documents, knowledge bases, procedures, decision logs, process audits, retrospectives, interviews | Whether `Residual_task` and `Residual_adaptation` accumulate, which channels increase future cost, and whether `Debt_retirement` occurs | Does not establish that all unfinished work or all rework is SysDebt; the cause requires full-cycle analysis |
| Cognitive Workforce Capacity Index (`CWCI`) | Fatigue, retention errors, declining verification quality, more conflicting interpretations, shorter planning horizons | Surveys, observations, quality reviews, retrospectives, HR/process data | Whether individuals and groups are losing the ability to sustain intellectual-work quality | Not a medical diagnosis |
| Erosion of decision quality | Reduced verification, temporal depth, and explainability; more errors and rework | Decision logs, reviews, postmortems, transfer tests, repeated solutions to comparable tasks | Whether current substantive work deteriorates under a capacity deficit | Not every simplification or acceleration is erosion |
| Erosion of adaptation quality | Unfinished model and procedure changes; temporary workarounds; weak consolidation of new strategies | Change history, procedures, training, retrospectives, `Residual_adaptation` audits | Whether the system completes adaptation cycles adequately and on time | The presence of changes does not show their direction or quality |
| Substitution dependency | Inability to reconstruct, verify, transfer, or execute a critical part without external support | Ownership audits, support-removal tasks, delayed testing, transfer to a new context | Whether substitution has become necessary to maintain the result | AI or automation use alone does not establish erosion |
| Observed shock density (`SDI_obs`) | Dynamics of unexpected failures, abrupt requirement changes, emergency switching, unplanned decisions, and recovery time | Incident logs, risk registers, annual uncertainty series, domain materials, management reports | How phases of systemic sensitivity, severity of consequences, and speed of return to manageability change | Requires separation of external pressure, internal fragility, and differences between shock-dynamics channels |
| Decision-mode compression | Rapid formal closure of complex tasks; less verification; more template answers; weak decision grounds | Decision logs, review notes, postmortems, coordination records | Whether the system indicates limited decision resources | Does not establish that a rapid mode is always wrong |
| False adaptation | Increasing output alongside increasing rework; improving local KPI alongside poorer context handoff; automation without lower future cost | KPI, rework logs, quality reviews, customer/support feedback, audit trails | Whether apparent success diverges from future `D_cog`, the `K_cog` margin, and the reproducible repertoire | Does not establish harm from the tool itself |
| Node-weighted state | Distribution of node states; tail; system-weighted pressure; exposure of critical decisions | Event and network logs, episode roles, dependency maps | Whether the typical node, tail, and systemic influence differ | Does not create a permanent ranking of people or a single `W_i` |
| Intergenerational reference influence | Presence of carriers; intergenerational contact; trust and relevance; observed borrowing | Repeated surveys, family and social panels, social-learning research | Whether a channel exists for transmitting an alternative way of acting | Contact and age do not establish actual transmission or norm entrenchment |

```formula-note
Systemic_Rework_Trace = [R_SIZE, R_SPREAD, R_RADIUS, R_FAILURE, R_DELAY, R_REPEAT, R_TEST, R_ORIGIN_CONF]
```

The components of systemic rework are assessed separately.


#### C.3. Future Empirical Validation Program

Research synthesis and scenario calculations form the basis of the model. The research design calls for successive empirical tests to calibrate individual components.


Table 23. Directions for future empirical validation.

| Direction | Required data | What can be tested | Requirements for empirical testing |
|---|---|---|---|
| `D_cog` and its components | Annotation of substantive, adaptation, coordination, recovery, and debt-servicing work in comparable windows | Domain-specific decomposition of demand and component overlap | Adding the components requires testing for overlap |
| `K_cog` | Comparable task series, quality, recovery, and access to supports under varying load | Domain-specific capacity and reserve scale | Calibration requires comparable task series under different loads |
| `rho_ATD` | Jointly calibrated `E_CDI_norm` and `K_cog_norm`, local exceedances, and tail | Threshold-proximity gradient without false physical homogeneity | Estimation requires a common scale for demand and available cognitive capacity |
| Dual erosion and substitution | Traces of decision quality, adaptation-cycle quality, ownership, and fallback independent performance after support removal | Distinguishing `Residual_task`, `Residual_adaptation`, and substitution dependency | Repeated observations after support is removed are needed |
| Node pressure | Comparable windows, task versions, and flow positions | Tail distribution and persistence | Comparisons across nodes require calibration on comparable tasks |
| Systemic weight of an episode | Reach, dependency, reversibility, recovery cost | DCP and system-weighted pressure | Weights require calibration against the consequences of episodes |
| Rework trace | Traces of decisions and consequences | `Systemic_Rework_Trace` components | The P06 calculation covers a subset of the rework trace components |
| IRI | Contact, trust, relevance, and actual borrowing | Conditions for transmission of the prior norm | Observations linking contact to actual uptake of the norm are needed |
| OwnershipGap | Supported performance, reconstruction, transfer, and delayed testing | Augmentation or substitution of the internal operation | Comparable tests of transfer and delayed independent performance are needed |
| Calendar timing of norm entrenchment | Long panels of norms, transmission, and metadomain transfer | Temporal calibration of the mechanism | Dating norm entrenchment requires longitudinal observations of norm transmission |


#### C.4. Measurement Limitations and Interpretation Rules

ATD's measurement architecture must be used cautiously. A proxy indicator is not equivalent to a mechanism. More tasks do not automatically mean a higher threshold; more rework does not always mean systematization debt (`SysDebt`); rapid decisions are not always degradation; and high load is not always harmful when the system of cognition has sufficient capacity and strong supports.

A second limitation is the risk of metrics becoming a source of false adaptation. If an organization optimizes only the observable indicator, it may accelerate measurable output while weakening traces, verification, or context handoff. Every metric must therefore be checked for side effects: whether it increases hidden work, shifts costs to the next cycle, increases dependence on individuals' unarticulated memory, or reduces the ability to explain a decision's grounds.

A third limitation is domain calibration. The same proxy may have different meanings in education, medicine, development, public administration, or scientific review. Measurement should therefore begin with a cycle map for the specific domain rather than a universal checklist.

Proxies at different levels are not combined into a single composite indicator without separate validation. Observed tool use does not replace measurement of ownership. Scenario parameters are not presented as confidence intervals. Each component is paired with the data and study design needed to test it.


### Appendix D. Figures and tables in the P10/P11d analyses

The identifiers link each analytical item to its source calculation. The location column points to the ATD section that discusses the corresponding data or mechanism.


#### D.1. Figures

**Figure 8a (§10.5).** Cohort replacement, independent support for a change of course, and temporary mentor support. The upper panel uses demographic weights and the lower panel uses the conditional behavioral model from Appendix G.


Table 24. P10/P11d figures and their evidentiary basis.

| Source analysis | Material identifier | Title | Where to check | Scope of inference |
|---|---|---|---|---|
| P10-F01 | `ATD-VN-FIG-01` | Thinking cycle, trace, and return of the result | §2 | The diagram represents external support and traces within a decision cycle. THM describes the complete M-contour. |
| P10-F02 | `ATD-VN-FIG-04` | Node-weighted state of a distributed system | §1.3, §3 | W applies to an episode in the distributed flow. |
| P10-F03 | `ATD-VN-FIG-EMP-EMAIL` | Uneven distribution of communication events across nodes | §9.2 | Email events indicate activity. Assessing work time and node pressure requires separate measures. |
| P10-F04 | — | Concentration and persistence of the load tail | §9.2 | The concentration shares apply to one dataset. |
| P10-F05 | `ATD-VN-FIG-EMP-CONTROL` | Load tail and functional coordination/control centers | §9.3 | Activity volume and the systemic weight of a decision are assessed separately. |
| P10-F06 | `ATD-VN-FIG-REWORK-TRACE` | Systemic rework trace vector | §8.2, C.2 | The association between the P04 load tail and P06 rework has no established causal interpretation. |
| P11d4-E15R | `ATD-VN-FIG-RISK1-FORECAST` | Nonlinear scenario corridors of direct losses from the first risk | E.4 | The ranges reflect scenario assumptions. Values are expressed in constant 2026 US dollars. |
| P10-F07 | `ATD-VN-FIG-CWCI` | CWCI: observed and structural analytical summary | §9.4 | CWCI combines observed components. It does not independently identify a causal effect. |
| P10-F08 | `ATD-VN-FIG-SDI-PHASE` | SDI_obs: phase dynamics of the macrocontext | §9.5, §10.4 | The index describes phases of the observed macrocontext. |
| P11d5-E16R | `ATD-VN-FIG-RISK2-LAG-FORECAST` | Variable lag and scenario corridors of the second risk | F.1–F.2 | P09 correlations constrain the lag interval. The manifestation index has a conditional scale with no conversion to money or event probabilities. |
| P11d3-E13R | `ATD-VN-FIG-CWCI-SDI-LAG` | Retrospective synthesis of CDI, CWCI, and SDI_obs | §10.4 | The series differ in geographic scope and evidentiary status. The 2018–2021 window supports comparison; it does not identify a causal crossing or a fixed lag. |
| P10-F10 | `ATD-VN-FIG-EVIDENCE` | Map of ATD evidence layers | B.1 | The arrows represent relationships with different degrees of empirical support. |
| P10-F11 / P11d6-E17R | `ATD-VN-FIG-IRI-CALENDAR` | ATD's third risk: multidimensional intergenerational scenario corridors | G.2 | The four indices are assessed separately. Their joint signal window has a diagnostic interpretation. |
| P11d7-E18R | `ATD-VN-FIG-INTEGRATED-FORECAST` | Integrated forecast architecture of ATD's three risks | H | The three risks have different units. Scenario probabilities and causal coefficients for transitions have not been estimated. |
| P10-F12 | `ATD-VN-FIG-09` | Intergenerational reference influence and normative entrenchment | §10.5, G.1 | Reference influence depends on contact and reproduction of the practice. Calendar outputs are conditional. |
| P10-F13 | `ATD-VN-FIG-AI-DUAL` | AI as augmentation and substitution | §6.10–6.11, §11.2 | Both pathways depend on work arrangements and the availability of verification. |
| P10-F14 | — | Demographic cohort replacement as a secondary amplifier | §10.5, G.2 | The age boundary defines a demographic group. It does not establish an individual's ability. |
| P10-F15 | `ATD-VN-FIG-20` | Scenario map of resource position and adaptation direction | §6.14, §11.2 | Resource position and the direction of adaptation are assessed separately. Scenario probabilities are unspecified. |
| P11d2-E10R | `ATD-VN-FIG-CDI-PANEL` | CDI of the digital working environment: observed trace and adjusted pressure | §6.2, §9.4 | The digital trace covers a component of cognitive work. Bounds express sensitivity to assumptions. |
| P11d2-E11R | `ATD-VN-FIG-CDI-CWCI-GRADIENT` | Adjusted CDI proxy and CWCI: diagnostic divergence | §10.1, §10.4 | The 2018–2021 interval is used to compare series. It identifies neither a causal boundary nor a value of `rho_ATD`. |
| P11c2-E14 | `ATD-VN-FIG-SCENARIO-CURVES` | Synthetic trajectories of ATD resource state and risk | §12.2 | The field `adaptive_capacity` is a conditional proxy for K_cog. Effective capacity K_effective in Table 9 has a different definition. |

A scenario assumption of linear norm entrenchment in 2015–2020 requires independent observations. Mentoring and professional transmission cover only some of the conditions for norm entrenchment.

#### D.2. Tables


Table 25. P10/P11d analytical tables and their evidentiary basis.

| Source analysis | Material identifier | Title | Where to check | Scope of inference |
|---|---|---|---|---|
| P10-T01 | `ATD-VN-TBL-EVIDENCE` | Map of evidentiary statuses | B.1 | Status specifies the type of evidence supporting a given inference. |
| P10-T02 | `ATD-VN-TBL-01-PRIMARY` | Primary unit and node variables | §1.1 | The unit concerns a person in a particular task, position, and interval. |
| P10-T03 | — | Indicators of node and system state | §1.3–1.4, §7 | The indicators characterize distinct aspects of the state. |
| P10-T04 | — | Components of systemic weight and DCP levels | §1.4, §6.3 | DCP identifies a validation level, independent of job rank. |
| P10-T05 | — | Summary of the heavy-tailed load | §9.2 | The result applies to the size and composition of the sampled dataset. |
| P10-T06 | `ATD-VN-TBL-REWORK-TRACE` | Systemic rework trace vector | C.2 | Rework components are assessed separately. |
| P10-T07 | `ATD-VN-TBL-09-EMP` | CWCI families and composite status | §9.4, B.1 | CWCI is a secondary analytical composite. |
| P11d3-T15 | `ATD-VN-TBL-10-JOINT` | Lines of retrospective synthesis and evidentiary boundaries | §10.4, B.1 | The series differ in geography and evidentiary status. A causal threshold and fixed lag have not been identified. |
| P10-T10 | — | Proxies for practice diffusion and institutional response | B.3 | Adoption and diffusion policy describe conditions for norm formation. |
| P10-T11 | `ATD-VN-TBL-04-IRI` | Claim matrix for IRI and normative entrenchment | §10.5, G.1 | A single scale, an observed entrenchment date, and an observed population decline are unavailable. |
| P10-T12 | `ATD-VN-TBL-AI-DUAL` | Conditions for AI augmentation and substitution branches | §6.10–6.11, §11.2 | Augmentation and substitution are possible under different conditions. |
| P10-T13 | `ATD-VN-TBL-09` | Resource position and adaptation direction | §6.14 | Resource position, adaptive direction, and the support mechanism are assessed separately. |
| P10-T14 | — | Directions for empirical testing | C.3 | Calibration requires comparable observations of individual links. |
| P11d4-T29 | `ATD-VN-APP-E-TBL-04` | Central parameters of first-risk scenario families | E.4 | Parameter values are specified by the scenario. |
| P11d4-T30 | `ATD-VN-APP-E-TBL-05` | Key corridors of direct losses from the first risk | E.4 | The bounds describe variation in scenario assumptions. |
| P11d5-T31 | `ATD-VN-APP-F-TBL-01` | Synthetic variable-lag kernels of the second risk | F.1 | Kernel shapes are scenario assumptions. P09 does not supply probability weights. |
| P11d5-T32 | `ATD-VN-APP-F-TBL-02` | Key manifestation corridors of the second risk | F.2 | The index is dimensionless. Its crossing of a specified level is a diagnostic reference. |
| P11d6-T33 | `ATD-VN-APP-G-TBL-01` | Status of contextual proxies for the third risk | G.1 | The channels provide a context for testing. These observations do not quantify norm transmission. |
| P11d6-T34 | `ATD-VN-APP-G-TBL-02` | Key corridors of the third risk | G.2 | The indices have separate meanings. The multisignal window describes joint satisfaction of specified conditions. |
| P11d7-T35 | `ATD-VN-APP-H-TBL-01` | Integrated forecast architecture of the three risks | H | The risks are compared in their respective units and over different intervals. Scenario probabilities are not estimated. |

P10/P11a/P11d identifiers refer to source analyses. Items reproduced in this document as figures or tables carry a separate figure or table number.


### Appendix E. Direct-Loss Calculation Layer

Appendix E provides a reproducible estimate of direct losses under specified parameters. Sections 11–12 describe the four scenario trajectories. The scenario parameters require separate empirical estimation.

The calculation uses a decomposition scenario estimate. It narrows the base first to the labor share of the economy and then to the work exposed. An overlap adjustment limits double counting across loss channels. The method does not estimate a single causal coefficient.

R3a calculation archive:

```text
ATD/calculations/R3a_reproducible_calculation_pack_v1/
```

Input tables, calculation programs, and outputs:

```text
data/macro_anchors.csv
data/calibration_values_numeric.csv
data/parameter_bounds.csv
data/scenario_inputs.csv
data/loss_channels_overlap_template.csv
data/parameter_interpretation_thm_atd.csv
scripts/validate_calculation_inputs.py
scripts/compute_atd_direct_losses.py
outputs/computed_scenario_results.csv
outputs/computed_summary.md
```


#### E.1. Basis of the Formula

```formula-note
Direct_ATD_Loss = GDP × LaborShare × S_cogcoord × E_CDI × L_net

The formula's validity is limited to scenario decomposition:
1. GDP specifies the overall macroeconomic magnitude.
2. LaborShare narrows the base to labor / human-involved work.
3. S_cogcoord retains only the cognitive-coordination component.
4. E_CDI retains the zone of elevated cognitive density.
5. L_net specifies net loss intensity after overlap control.
```

Gross domestic product (`GDP`) and labor income share (`LaborShare`) are used as external macroeconomic anchors. Cognitive-coordination share (`S_cogcoord`), elevated cognitive-density exposure (`E_CDI`), and net loss intensity (`L_net`) are scenario-calibrated parameters: their values are not presented as direct measurements. Numerical proxies and sources used to check order of magnitude constrain them, after which scenario sensitivity is tested.


#### E.2. Mechanical Interpretation of Parameters through THM/ATD

A mechanical interpretation is needed so that scenario parameters do not appear to be arbitrary coefficients. Cognitive-coordination share (`S_cogcoord`) specifies the calculation's scope: work whose results depend on retaining a model, handing off context, and verifying conditions of applicability. Elevated cognitive-density exposure (`E_CDI`) indicates the portion of this domain subject to threshold pressure. Net loss intensity (`L_net`) describes net losses within the active zone after controlling for overlap.

The connection to THM is specified through the M-contour and working horizon. As environmental pressure increases, retaining the model becomes more costly, the permissible complexity of working decisions decreases, and short, fragmentary, or less thoroughly verified moves become more frequent. The calculation does not directly measure the horizon; it translates these effects into observable consequences: handoff loss, context recovery, verification friction, and revisions after errors.

Table linking parameters to mechanisms:

```text
evidence/frozen/ATD/calculation_packs/R3a_reproducible_calculation_pack_v1/data/parameter_interpretation_thm_atd.csv
```

The file does not change the final calculation values; it records what each parameter means, which sources may calibrate it, and which claims the current calculation does not make.


Table 26. Numerical calibration anchors for the direct-loss calculation.

| Anchor | Value | Parameter | Calculation role | Use status |
|---|---:|---|---|---|
| World GDP 2024 | `$111.669T` | `GDP` | 2024 macroeconomic base | Direct input |
| World GDP 2025 | `$118.350T` | `GDP` | 2025 macroeconomic base | Direct input |
| World GDP 2026, forecast | `$126.300T` | `GDP` | Forecast 2026 macroeconomic base | Forecast input |
| Labor income share 2024 | `0.524` | `LaborShare` | 2024 labor / human-involved base | Direct input |
| Labor income share 2025 | `0.526` | `LaborShare` | 2025 labor / human-involved base | Direct input |
| Labor income share 2026, forecast | `0.526` | `LaborShare` | Forecast 2026 labor / human-involved base; last available anchor carried forward | Forecast input |
| Work about work, Asana 2023 | `0.58` | `S_cogcoord` | Upper anchor for coordination load within knowledge work | Numerical proxy, not a direct global parameter |
| Work about work, Asana 2026 | `0.60` | `S_cogcoord` | Robustness check of the upper anchor | Numerical proxy, not a direct global parameter |
| Communication time, Microsoft 2023 | `0.57` | `S_cogcoord` | Upper anchor for communication load in digital knowledge work | Vendor telemetry proxy |
| Searching and gathering information, McKinsey | `0.20` | `S_cogcoord` | Lower anchor for the information-search component | Consulting proxy |
| Too much time spent searching for information, Microsoft 2023 | `0.62` | `E_CDI` | Proxy for elevated `effective CDI` through search friction | Survey proxy |
| Uninterrupted focus time deficit, Microsoft 2023 | `0.68` | `E_CDI` | Proxy for fragmentation and insufficient context retention | Survey proxy |
| Chaotic and fragmented work, Microsoft 2025 | `0.48` | `E_CDI` | Lower anchor for contemporary digital fragmentation | Survey proxy |
| Productivity improvement potential of interaction workers, McKinsey | `0.20–0.25` | `L_net` | Upper order-of-magnitude check for losses; scenario `L_net` is lower because of overlap | Sanity-check proxy |
| Productivity loss from depression and anxiety, WHO | `$1T / year` | Sanity check | Order-of-magnitude check, not a direct component of `Direct_ATD_Loss` | Do not add to `Direct_ATD_Loss` |
| Productivity loss from low engagement, Gallup | `$10T / year` | Sanity check | Upper order-of-magnitude check; a multifactor outcome signal | Do not add to `Direct_ATD_Loss` |


Table 27. Scenario inputs and parameter bounds.

| Scenario | `S_cogcoord` | `E_CDI` | `L_net` | Interpretation |
|---|---:|---:|---:|---|
| Floor | `0.25` | `0.40` | `0.06` | Strict lower order of magnitude: a small share of the labor base, moderate elevated-CDI exposure, and low net loss intensity |
| Cautious working estimate | `0.45` | `0.50` | `0.09` | Lower working range: a substantial cognitive-coordination base but cautious `L_net` |
| Central working estimate | `0.50` | `0.55` | `0.10` | Central scenario: half the relevant base and moderate net loss |
| Upper working range | `0.55` | `0.65` | `0.12` | Upper working range: broader exposure to elevated `CDI / effective CDI` |
| Extended range | `0.68` | `0.72` | `0.13` | Appendix scenario: close to upper evidence proxies, but still below simple addition of channels |
| Upper bound of the model's estimation range | `0.75` | `0.80` | `0.16` | Upper order-of-magnitude check with high exposure and elevated net loss intensity |


Table 28. Results of the ATD direct-loss scenario calculation.

| Scenario | 2024 | 2025 | 2026, forecast | Share of 2026 GDP | Interpretation |
|---|---:|---:|---:|---:|---|
| Floor | `$0.351T` | `$0.374T` | `$0.399T` | `0.316%` | Lower order-of-magnitude estimate |
| Cautious working estimate | `$1.185T` | `$1.261T` | `$1.345T` | `1.065%` | Lower working range |
| Central working estimate | `$1.609T` | `$1.712T` | `$1.827T` | `1.447%` | Central working scenario |
| Upper working range | `$2.510T` | `$2.671T` | `$2.850T` | `2.257%` | Upper combination of working-range parameters |
| Extended range | `$3.724T` | `$3.962T` | `$4.228T` | `3.348%` | Sensitivity to extended parameter values |
| Upper bound of the model's estimation range | `$5.617T` | `$5.976T` | `$6.378T` | `5.050%` | Upper scale check |

#### E.3. Calculation Limitations

Direct systemic coordination and context losses (`Direct_ATD_Loss`) indicate an order of magnitude rather than a final statistical estimate. The main limitations are:

1. The archive includes a subset of the external raw datasets. Independent reproduction of the remaining source values requires access to the corresponding sources.
2. Vendor telemetry and survey sources represent particular segments, not the entire global economy.
3. Cognitive-coordination share (`S_cogcoord`), elevated cognitive-density exposure (`E_CDI`), and net loss intensity (`L_net`) remain scenario-defined, although constrained by numerical anchors.
4. Net loss intensity (`L_net`) requires further modeling of overlap between loss channels.
5. The calculation does not estimate parameter heterogeneity across countries, sectors, or occupations.

Refining the estimate requires raw data from APIs or CSV exports. Once the sources have been normalized to comparable units, parameters can be estimated by country, sector, and type of work to recalculate direct systemic coordination and context losses (`Direct_ATD_Loss`).


#### E.4. Nonlinear Forecast Corridor of the First Risk

The forecast layer uses three 2026 working points—the cautious, central, and upper working-range estimates—as the common starting point for all scenario families. After 2026, gross domestic product (`GDP`) and labor income share do not increase: all values are expressed in constant 2026 dollars. The corridors therefore reflect only scenario changes in the direct-loss mechanism multiplier.


Table 29. Central parameters of the first-risk scenario families.

| Scenario family | `G_max` | `t_G` | `k_G` | `C_max` | `t_C` | `k_C` | Mechanical interpretation |
|---|---:|---:|---:|---:|---:|---:|---|
| Inertial continuation with delayed compensation | `0.70` | `3.0` | `0.90` | `0.20` | `5.0` | `0.80` | Pressure accelerates earlier and more strongly; compensation is delayed, producing a high plateau. |
| Partial compensation | `0.55` | `2.5` | `0.90` | `0.38` | `3.5` | `0.90` | Compensation limits growth after a transition phase but does not durably return losses below the anchor. |
| Expanding adaptation | `0.35` | `2.0` | `0.90` | `0.58` | `2.5` | `1.00` | Systematization and augmentation reduce future costs; direct losses decline after the transition. |
| Eroding stabilization through substitution | `1.20` | `3.0` | `0.90` | `0.25` | `5.5` | `0.80` | Output stabilizes under high pressure and dependency; direct losses reach a high plateau. |

The parameters are not estimated coefficients. Lower / central / upper variants change the amplitude, timing, and speed of pressure and compensation around the central form.


Table 30. Nonlinear scenario corridors of direct losses from the first risk, `$T` in constant 2026 dollars.

| Scenario family | 2026 | 2030 | 2035 |
|---|---:|---:|---:|
| Inertial continuation with delayed compensation | `$1.35–1.83–2.85T` | `$1.62–2.55–4.58T` | `$1.60–2.50–4.47T` |
| Partial compensation | `$1.35–1.83–2.85T` | `$1.17–2.02–3.82T` | `$1.05–1.76–3.32T` |
| Expanding adaptation | `$1.35–1.83–2.85T` | `$0.62–1.26–2.67T` | `$0.52–1.04–2.18T` |
| Eroding stabilization through substitution | `$1.35–1.83–2.85T` | `$1.91–3.16–5.91T` | `$1.86–3.06–5.70T` |

Each cell shows lower, central, and upper bounds. The ranges express sensitivity to scenario assumptions, not confidence intervals. The model does not assign scenario probabilities, measure cognitive capacity of the system of cognition (`K_cog`) or the adaptation-threshold proximity ratio (`rho_ATD`), derive a monetary forecast directly from the Cognitive Workforce Capacity Index (`CWCI`), or interpret an apparent plateau as evidence of reduced systematization debt (`SysDebt`) or substitution dependency.


### Appendix F. Variable-Lag Scenario Layer of the Second Risk

Appendix F varies the lag of the second risk in a synthetic calculation. Sections 6.16 and 10 describe the interpretation, and P08 and P11f10b delimit the empirical evidence.


#### F.1. Variable-Lag Kernels


Table 31. Synthetic variable-lag kernels of the second risk.

| Kernel | Weights `year:share` | Scenario role |
|---|---|---|
| Direct shock: 0–2 years | `0:0.65; 1:0.25; 2:0.10; 3:0.00; 4:0.00; 5:0.00` | Rapid transmission of a direct perturbation. |
| Mixed propagation: 0–5 years | `0:0.20; 1:0.10; 2:0.15; 3:0.30; 4:0.20; 5:0.05` | Simultaneous and distributed transmission through connected contours. |
| Mediated propagation: most of the weight falls in years 2–5 | `0:0.02; 1:0.06; 2:0.16; 3:0.30; 4:0.28; 5:0.18` | Slow propagation through dependencies, unfinished cycles, and SysDebt. |

All weights sum to one but are not probabilities. They are not derived from P09 correlations: the empirical grid permits a broad range, while the kernels specify three distinct propagation forms for sensitivity analysis.

#### F.2. Key Corridors


Table 32. Scenario manifestation corridors of the second risk, index `2026=100`.

| Scenario family | 2030: lower / central / upper bounds | 2035: lower / central / upper bounds | Central crossing of 105 | Combinations crossing 105 |
|---|---:|---:|---:|---:|
| Expanding adaptation | `51.8–90.5–103.3` | `38.9–59.1–83.4` | — | 1/9 |
| Partial compensation | `90.1–107.5–136.1` | `78.4–100.4–128.4` | 2029 | 6/9 |
| Inertial continuation | `106.5–120.6–163.2` | `124.9–152.7–181.3` | 2028 | 9/9 |
| Eroding stabilization | `117.1–144.6–222.3` | `165.4–223.1–282.2` | 2028 | 9/9 |

Each cell's range comprises all combinations of the first-risk source's lower / central / upper bounds and the three lag kernels. The combinations column shows how many of the nine combinations reach the synthetic level `105` at least once. This measures robustness of scenario manifestation to assumptions, not event probability. Level `110` in the machine table is used only to count years of elevated scenario pressure and does not denote shock frequency.

#### F.3. Interpretation Boundaries

- The second-risk manifestation index (`R2`) is not a forecast of observed shock density (`SDI_obs`) and does not replace its retrospective analytical surface.
- The `0–5-year` window does not establish the direction of the relationship between the Cognitive Workforce Capacity Index (`CWCI`) and observed shock density (`SDI_obs`).
- The normalized first-risk source does not retain the monetary unit.
- Scenarios and lag kernels are not assigned probabilities.
- A diagnostic-level crossing date is not a crisis or threshold date.
- The forecast describes the form of a possible lagged manifestation, not the exact amplitude of a systemic event.


### Appendix G. Multidimensional Scenario Layer of the Third Risk

Appendix G examines components of the third risk under specified scenarios. Estimating actual cohort trajectories, the probability of irreversibility, and the timing of norm entrenchment requires independent observations.


#### G.1. Contextual Proxies and Transfer Boundaries


Table 33. Status of contextual proxies for the third risk.

| Component | Evidentiary status | Forecast role | Boundary |
|---|---|---|---|
| Intergenerational contact and support | `observed_indirect_channel` | `context_only_not_numeric_input` | Contact does not establish transmission of a cognitive standard. |
| Trust and perceived relevance | `contextual_moderator_partial_support` | `context_only_not_numeric_input` | General trust does not measure trust in a particular carrier or actual borrowing. |
| Actual borrowing of an alternative way of acting | `direct_longitudinal_evidence_missing` | `scenario_mechanism_only` | Cannot be inferred from age, contact, or frequency of technology use. |
| Dependence on external substitution | `conditional_emerging_evidence` | `scenario_mechanism_only` | AI use is not equivalent to dependency and does not automatically determine an eroding direction. |
| Normative entrenchment and return cost | `general_mechanism_supported_synthetic_ATD_application` | `scenario_output_not_observed_measure` | No unified IRI/GNR scalar, probability of irreversibility, or calendar date of norm entrenchment (lock-in). |

Contextual proxies are used to examine mechanism plausibility and design future measurements. They do not specify scenario-curve coefficients or establish actual transmission of a cognitive standard between generations.

#### G.2. Key Corridors


Table 34. Scenario corridors of the third risk by 2050, index `2026=100`.

| Scenario family | Repertoire: lower / central / upper risk variant | Reference contrast | Entrenchment pressure | Return cost | First multisignal window |
|---|---:|---:|---:|---:|---:|
| Expanding adaptation | `130–122–112` | `120–112–103` | `73–86–105` | `75–90–110` | — |
| Partial compensation | `100–92–80` | `95–80–65` | `115–145–185` | `114–150–205` | 2035 |
| Inertial continuation | `82–70–55` | `72–58–42` | `145–190–245` | `165–230–310` | 2031–2039 |
| Eroding stabilization | `65–50–38` | `55–40–28` | `195–280–380` | `250–380–520` | 2029–2034 |

A multisignal window occurs only when four synthetic conditions hold simultaneously: repertoire `<90`, reference contrast `<85`, entrenchment pressure `>125`, and return cost `>125`. The triples express sensitivity to lower, central, and upper scenario-risk variants. This is an ordering of premises, not ascending indicator values: repertoire and reference contrast may decrease as risk increases. The resulting window is not a probability, a date of societal norm entrenchment, or an estimate of irreversibility. The expanding family has no such window; under partial compensation, it appears only in the upper variant in 2035.

**Calculating independent support for a change of course (§10.5).** Age weights come from the UN World Population Prospects world projection (P08). The denominator includes everyone aged 15–64. Generation Z comprises the 1997–2012 birth cohorts and Generation Alpha the 2013–2024 cohorts for this calculation. Later cohorts are included separately. P09b assigns each birth cohort an exposure to the new norm during its formative years. This value ranges from 0 to 1 and accounts for the gradual change in that norm. In the central specification, environmental change starts in 2015, takes hold over five years, and is assessed across ages 10–24. Exposure represents the assumed change in the average complexity of decisions made independently. Absolute complexity levels within cohorts remain to be measured.

Let E be age-weighted mean exposure. Let p₀ and p₁ be the shares requiring external motivation at minimum and maximum exposure. Under a linear relationship the aggregate share is p₀ + (p₁ − p₀)E. If p₀ < ½ < p₁, a majority is reached when (1 + r)E > 1, where r = (p₁ − ½)/(½ − p₀). For r = 1 the central crossing occurs in 2037. The crossing occurs in 2034 for r = 4/3 and in 2041 for r = ¾. With r = ½ the crossing occurs in 2046. With r = ¼ there is no crossing through 2050. Reducing the assumed decline in decision complexity by a quarter for either Z alone or Alpha alone gives 2041 in each case under the other central assumptions. These ranges describe sensitivity. Absolute behavioral shares by age group have yet to be measured.

In joint work, participants aged 20–34 may receive help from people aged 35–64 who retain the earlier practice. When this compensates for 0, ¼, ½ or ¾ of the shortfall accessible to such help, the central joint-work crossing occurs in 2037, 2041, 2044 or 2046, respectively. The calculation assumes help operates during contact. Independent motivation after the mentor leaves requires separate observation. This calculation is distinct from the multisignal window in Table 34 and the practice adoption times in §12.2.

[Annual results](resources/evidence/ATD-20261122/course_change_by_year.csv) · [Sensitivity](resources/evidence/ATD-20261122/course_change_sensitivity.csv)

#### G.3. Interpretation Boundaries

- The four outputs describe different mechanisms and do not form a single scalar index.
- `2026=100` is a common normalization base, not a common physical unit.
- P11d5 is used as a bounded source of sustained pressure, not a causal coefficient.
- Observed P09bR2 proxies do not establish standard transmission, dependency, or normative entrenchment.
- Scenarios do not measure population-level cohort decline or assign probabilities of irreversibility.
- Diagnostic windows are not dates of norm lock-in, crisis, or a social-norm transition.


### Appendix H. Integrated Forecast Architecture of the Three Risks

Appendix H compares the three risks. The indicators in Appendices E–H use different units and are interpreted separately. Sections 11–12 describe the four ownership architectures.


Table 35. Integrated forecast architecture of the three risks by scenario family.

| Scenario family | Contour | Horizon | Central value | Sensitivity range | Interpretation |
|---|---|---:|---:|---:|---|
| Expanding adaptation | Risk 1 / fast | 2035 | `$1.04T` | `$0.52–2.18T` | Direct losses in constant 2026 dollars. |
| Expanding adaptation | Risk 2 / lagged | 2035 | `59.1` | `38.9–83.4` | Manifestation index `2026=100`; not an `SDI_obs` forecast. |
| Expanding adaptation | Risk 3 / slow | 2050 | `R 122; C 112; N 86; V 90` | See separate lower and upper bounds in CSV | Four independent indices: repertoire, contrast, entrenchment, and return. |
| Partial compensation | Risk 1 / fast | 2035 | `$1.76T` | `$1.05–3.32T` | Direct losses in constant 2026 dollars. |
| Partial compensation | Risk 2 / lagged | 2035 | `100.4` | `78.4–128.4` | Manifestation index `2026=100`; not an `SDI_obs` forecast. |
| Partial compensation | Risk 3 / slow | 2050 | `R 92; C 80; N 145; V 150` | See separate lower and upper bounds in CSV | Four independent indices: repertoire, contrast, entrenchment, and return. |
| Inertial continuation | Risk 1 / fast | 2035 | `$2.50T` | `$1.60–4.47T` | Direct losses in constant 2026 dollars. |
| Inertial continuation | Risk 2 / lagged | 2035 | `152.7` | `124.9–181.3` | Manifestation index `2026=100`; not an `SDI_obs` forecast. |
| Inertial continuation | Risk 3 / slow | 2050 | `R 70; C 58; N 190; V 230` | See separate lower and upper bounds in CSV | Four independent indices: repertoire, contrast, entrenchment, and return. |
| Eroding stabilization | Risk 1 / fast | 2035 | `$3.06T` | `$1.86–5.70T` | Direct losses in constant 2026 dollars. |
| Eroding stabilization | Risk 2 / lagged | 2035 | `223.1` | `165.4–282.2` | Manifestation index `2026=100`; not an `SDI_obs` forecast. |
| Eroding stabilization | Risk 3 / slow | 2050 | `R 50; C 40; N 280; V 380` | See separate lower and upper bounds in CSV | Four independent indices: repertoire, contrast, entrenchment, and return. |

Lower / central / upper bounds are ranges of scenario assumptions. They are not probabilities or confidence intervals. Row-wise comparison is intended to assess the coherence of a scenario family across timescales, not to calculate an overall index.

#### H.1. Integration Boundaries

- Risk 1 retains its monetary unit and is not converted into Risk 2/3 indices.
- Risk 2 retains its dimensionless status and is not treated as a forecast of observed shock density (`SDI_obs`).
- The four Risk 3 outputs remain separate and do not form a scalar GNR/IRI.
- Transitions between risks have no estimated causal coefficients.
- Scenarios are not assigned probabilities.
- The inertial forecast describes a conditional sequence if the current direction persists, not inevitability.

The fast, lagged, and slow timescales characterize distinct processes. The order in which risks appear depends on conditions. Capacity for revision can decline while output is maintained and then become visible as direct losses and delayed adaptation when conditions change. Norm entrenchment operates over a longer interval. Table 35 compares the results for each risk. The calculation does not estimate numerical feedback coefficients between risks.
