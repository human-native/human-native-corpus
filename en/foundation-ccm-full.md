---
version: "1.0"
---

# Cross-Scale Cognitive Mechanics

*From Mechanisms of Intellectual Work to the Dynamics of Cognitive Systems*



## 1. Introduction to Cross-Scale Analysis of Cognitive Work

Cross-Scale Cognitive Mechanics (CCM) is a theoretical and methodological synthesis linking the organization of intellectual work to the dynamics of human systems. It examines how mechanisms for constructing, verifying, and transferring working models interact with the distribution of cognitive functions and the use of external supports, as well as the conditions under which these mechanisms can explain collective, organizational, and institutional processes. A working model is understood here as a coherent representation of a task, its grounds, and possible actions that enables work to continue and decisions to be revised as new data become available.

Cognitive mechanics brings together foundations from cognitive science and related fields within a common system for describing human cognition. The individual is considered through their contribution to a distributed organization that includes other people, accumulated experience, symbolic means, and tools used in activity. Shared concepts and mechanisms make it possible to trace relationships among these components; specialized research clarifies particular dependencies and their conditions of applicability. The present work addresses the coherence of this description: how mechanisms jointly produce systemic effects and how the resulting organization, in turn, changes the conditions of participants' cognitive work.

The synthesis draws on the Think Horizons Model (THM) and Adaptation Threshold Dynamics and Systemic Effects of Distributed Cognition (ATD). THM describes the construction, retention, verification, revision, and transfer of a working model in the activity of an individual or group. ATD examines the dynamics of systems of cognition: the relationship between work requirements and the available means of meeting them, coordination costs and the consequences of insufficient systematization of work, adaptation, and the ability to restore the necessary organization of work. *Cognitive Mechanics: A Disciplinary Manifesto* establishes the general subject and research agenda. CCM develops their joint analysis by making the relationships between model descriptions and the conditions for moving between scales of analysis explicit.

CCM aims to construct a cross-scale explanation that identifies the mechanism behind each transition, its operating conditions, and the grounds for testing it. The document's specific contribution is to systematize intermodel relationships and explain the consequences of interactions among mechanisms: the transfer of costs between participants, the accumulation of gaps in the grounds for decisions, changes in available capability, and the feedback of established norms on subsequent work. This synthesis allows the immediate outcome of an action, the distribution of costs within the system, and delayed changes in its ability to continue functioning to be considered together. The scale of analysis and time horizon are specified explicitly because the same process reveals different aspects of its consequences at the levels of an episode, an organization, and a long-term trajectory.

These relationships are especially relevant to the transfer of results, organizational learning, automation, and the assessment of effectiveness. For example, faster recording and handoff of tasks may be accompanied by a loss of grounds that other participants must reconstruct. When repeated, such losses increase rework, impede the accumulation of experience, and, under certain conditions, become embedded in norms defining an adequate handoff. The spread of the practice may extend these consequences to many organizations. As the number of connected episodes grows, the frequency of losses and the conditions that reproduce them become consequential; subsequent dynamics depend on mechanisms of detection, compensation, and feedback.

Aggregate indicators reflect these processes through the selected accounting method. A reduction in the time required for a single operation is compatible with an increase in the costs of the full cycle if the grounds for the work are reconstructed later or by other participants. Comparisons between organizations can also obscure a general deterioration in practice when the reference norm changes along with it. Assessing the system-level outcome therefore requires checking assumptions about the completeness of accounting, the comparability of observations, and the stability of criteria. Sector-level data can reveal the aggregate effect of distributed losses; explaining that effect requires establishing its connection to the processes that reproduce it. Local observations and aggregate indicators acquire explanatory force within a coherent causal model.

Confirmation of individual mechanisms and confirmation of their systemic relationship are distinct research tasks. CCM preserves this distinction when formulating intermodel transitions, hypotheses about joint dynamics, and conditions for transferring conclusions. Each explanation depends on the boundary of the system under consideration, the temporal sequence of changes, alternative causes, and observations that can distinguish competing interpretations. Applied decisions are examined in terms of the consequences of changing these relationships and conditions, including their effects on the system's ability to learn, revise decisions, and recover functioning when support changes.

The following sections define cognitive organization and the scales at which it is described, explain the intermodel relationships between THM and ATD, and examine the systemic dynamics arising from their interaction. They then consider ways to test cross-scale explanations, conditions for transfer, and the scope of applied conclusions. This sequence presents cognitive mechanics as an integrated system of understanding in which relationships among mechanisms can explain the joint development of activity, its means, and its forms of organization. Terminological distinctions are collected in Appendix 1; the complete map of intermodel relationships appears in Appendix 2; and the catalog of mechanisms and chains appears in Appendix 3. Appendix 4 sets out the conditions for testing and applied transfer in detail.



## 2. Cognitive Organization and Its Scales of Description

Cognitive organization denotes the way participants, means, rules, and processes are connected so that a working model can be constructed, verified, retained, and transformed. Its description encompasses the distribution of operations, the accessibility of grounds, the way partial results are coordinated, and the possibility of continuing work after conditions change. Individual contributions are distinguished within this organization: a person retains a particular part of the model, performs operations and checks, draws on accumulated experience, and interacts with other carriers of knowledge. The composition and properties of these relationships help explain what intellectual work is actually feasible.

The primary unit of analysis is a work episode of a particular cognitive node—an individual or group—within a specified time window. An episode connects the current formulation of the task, outcome criteria, available means, actions performed, and verification status. Its position in a wider process is defined by incoming dependencies, the consequences of a possible error, and the conditions for continuation. A change in a consequential constraint, the task formulation, or ownership of the next step is recorded as a state transition or the boundary of a new episode. This distinguishes changes in the task itself from changes in how it is performed.

The boundary of the system under consideration is determined by the process being explained and the dependencies material to its execution and continuation. Within that boundary, the analysis identifies carriers of the working model, means for retaining and checking grounds, coordination channels, and centers of decision. Consequential influences beyond the boundary are described as environmental conditions. For example, an external expert review is included in the system when its contribution to forming a decision is being studied; in an analysis of subsequent execution, constraints already accepted may serve as input conditions. Defining the boundary in this way relates a conclusion to a specific set of processes and makes explicit which dependencies the explanation covers.

ATD distinguishes execution and support contours. The cognitive system denotes the execution contour: an individual or distributed configuration that actually performs intellectual work, retains the working model, and verifies the result. The system of cognition enables this work through people, roles, procedures, interfaces, documents, environmental memory, and supporting means. This is a functional distinction: the same participant may perform a substantive operation in one relationship while providing conditions for others' work in another. Similarly, a document may retain the result of a completed episode and support the next one. The analysis relates these functions to a specific task and the time at which it is performed.

The functional relationships among these components are shown in Figure 2.1. Cognition flow connects work episodes over time, while the trace retains model states and the grounds for decisions. The distribution of ownership determines participation in framing, choice, revision, and continuation of work.

**Figure 2.1. Functional Organization of Cognitive Work**

```mermaid
flowchart TB
    environment["Environment: requirements, pace, risk, and feedback"]
    subgraph systemBoundary["Boundary of the system under analysis"]
        support["Support contour: roles, procedures, interfaces, and memory"]
        execution["Execution contour: constructing and verifying the working model"]
        flow["Cognition flow: episodes, transitions, and handoffs"]
        trace["Trace: model states and grounds for decisions"]
        ownership["Distribution of ownership, authorship, and responsibility"]
        support -->|"means and conditions of work"| execution
        execution -->|"work over time"| flow
        flow -->|"retaining grounds"| trace
        trace -->|"supports for continuation"| support
        ownership -.->|"framing, choice, and revision"| execution
        ownership -.->|"ownership of the next step"| flow
    end
    environment -->|"requirements and constraints"| execution
    environment -->|"conditions for support"| support
```

Solid arrows denote relationships of support, execution, and retention; dashed arrows denote the distribution of ownership. The direction of each relationship is specified by its label. The diagram represents functional organization and provides a basis for analyzing a particular process; the quantitative strength of the relationships and their causal contributions are established within the corresponding research design.

The integrity of a distributed cognitive system is maintained by integrating partial models and results. Participants possess different knowledge and perform different operations; joint work requires a coordinated task state, access to critical constraints, the detection of contradictions, and clarity about the next step. The integration contour connects local results to the shared model and enables its revision. The capability of a distributed system therefore depends both on participants' capacities and on the quality of the relationships among them: coordination, verification, and context recovery consume part of the available resource while also creating the conditions for joint work.

The environment sets outcome requirements, the rate at which tasks arrive, interdependencies among processes, the cost of error, and the available feedback. These conditions interact with participants' current states and the means they use. An external support changes the cost of searching for, retaining, verifying, or recovering a model; it also introduces costs for learning to use the support, accessing it, coordinating its use, and checking its results. A description of cognitive organization therefore considers both sides of the change: work requirements and the actual means available to meet them. A support's usefulness in a particular operation and its contribution to the system's capacities are assessed within the relevant boundaries and time windows.

The concept of cognition flow (cg-flow) explains the temporal continuity of this organization. In THM, it denotes a sequence of cognitive cycles in which continuity of the task is maintained or altered: its frame, working model, priority, verification, trace, and next step. The flow includes entry into work, execution, revision, interruption, recovery, completion, and handoff. When work is distributed among participants, continuity is maintained by synchronizing the shared model state. A handoff of results communicates what has been obtained; a handoff of context also retains the grounds for choices, constraints, open questions, and conditions for further decisions. These functions connect separate episodes into a continuing process.

The working-model trace consists of retained states and grounds from which the course of work can be reconstructed, a decision checked, and the possibility of continuation determined. What matters are the relationships among the task formulation, data, accepted assumptions, checks performed, and unresolved questions. The adequacy of the trace is determined by the purpose of its subsequent use: resuming after a pause, handing work to another participant, revising a conclusion, or drawing on experience under changed conditions. Its volume and form are assessed relative to these functions. The availability of a record acquires cognitive significance through the possibility of reconstructing the necessary distinctions and relationships.

The distribution of work is accompanied by the distribution of ownership, authorship, and responsibility. Four distinctions relevant to the analysis are summarized in Table 2.1. They establish who controls a decision, who continues the process, who owns the semantic assembly of the result, and who has an obligation to act regarding its consequences.

**Table 2.1. Ownership, Cognitive Authorship, and Responsibility**

| Relationship | Content | Basis for Establishing It |
| --- | --- | --- |
| Decision ownership | Actual control over problem framing, the working model, alternatives, and choice | A participant or a specified configuration of participants connects critical grounds and can redirect the decision |
| Ownership of the next step | The obligation to initiate continuation of work from the recorded state | The participant or role, next step, conditions for starting it, and handoff procedure are defined |
| Cognitive authorship | Ownership of the semantic assembly of the result | The origins of consequential relationships, the grounds for choices, and the checks performed can be reconstructed |
| Responsibility | The obligation to accept consequences, remain accountable for open risk, stop an action, or initiate revision | The bearer of the obligation, its subject, and the authority to take the necessary action are established |

These relationships may coincide in one participant or be distributed among roles. Decision ownership is established through actual participation in controlling the model; cognitive authorship is established through ownership of its semantic assembly. Formal approval of a result and execution of an individual operation are described in addition to these relationships. When artificial intelligence is used, functional control over part of the process is considered separately from human agency and responsibility.

The scale of organization, time horizon, and complexity of the working model provide distinct coordinates of description. At the scale of an individual participant, the analysis examines the distinctions, operations, and ways of verifying and recovering the model available to that person. At the group scale, it examines the coordination of partial models, distribution of functions, and integration of results. The organizational scale reveals how these relationships are reproduced through roles, procedures, resource allocation, and the memory of joint activity. The institutional scale encompasses persistent norms, forms of training, and sufficiency criteria reproduced across groups and organizations. At each transition, the carriers of the model, channels of interaction, and mechanism for maintaining shared coherence are established separately. The degree of integration and the presence of a single center of decision remain properties of the particular configuration.

The level of decision revision is determined by which grounds are subject to change. A working model specifies relations and requirements to be preserved while leaving a space of permissible implementations. Changes to a tool, sequence of actions, or distribution of operations can occur within this space. Revising the parent-level formulation changes the space itself: accepted constraints, sufficiency criteria, or relationships among tasks. The level of such revision is considered separately from the system's scale, the working horizon, and the actual depth of the cognitive cycle (THM, §§26, 28.6, 31; ATD, §§6.10–6.11).

The time horizon determines which consequences are included in observation. A work episode allows assessment of task execution and the costs of verification and recovery after interruption. A sequence of episodes or a project reveals the accumulation of rework, changes in coordination, and the retention of grounds during handoffs. A long-term trajectory reveals capability development, changes in dependence on support, and the reproduction of norms that define the usual way of working. The immediate outcome and changes in capability are distinct temporal characteristics of the same process; their relationship is established through how execution experience is retained and used in subsequent episodes.

**Table 2.2. Map of Organizational Scales and Time Horizons**

| Scale of Organization | Work Episode | Sequence of Episodes or Project | Long-Term Trajectory |
| --- | --- | --- | --- |
| Individual participant | Model retention, execution, verification, and return after interruption | Retention of grounds across tasks; accumulation of rework | Development of capability, recoverability, and dependence on support |
| Group | Coordination of partial models and determination of the next step | Continuity across handoffs, coordination costs, and integration of results | Persistent practices of mutual verification and distribution of ownership |
| Organization | The operation of roles, procedures, and supports in a particular task | Distribution of workload, delays, and rework among processes | Reproduction of organizational memory, procedures, and forms of training |
| Institutional scale | The operation of shared norms and sufficiency criteria in a particular episode | The spread of practices and criteria among groups and organizations | Consolidation or drift of norms, forms of training, and reference expectations |

In Table 2.2, organizational scale and time form independent coordinates. The cells identify objects of observation rather than established relationships among indicators. The institutional row concerns the reproduction of norms and practices; the existence of a single carrier of the model or center of decision requires separate justification. Time windows are defined by the nature of the process under study. Working-model complexity is assessed additionally through the distinctions, relationships, and checks required.

Comparisons across scales require alignment of the system boundary, set of tasks, time windows, and rules for accounting for results and costs. The distribution of workload also matters: an average indicator can conceal overload at a node on which verification or continuation of many tasks depends. System capability is expressed through the coordinated work of participants and means, the retention of critical grounds, and the possibility of reorganizing the process when conditions change. Cognitive organization thus provides a shared object for analyzing local execution and systemic dynamics. The next section explains the intermodel relationships through which these descriptions are related in THM and ATD.



## 3. Intermodel Relationships Between THM and ATD

THM and ATD describe interrelated aspects of cognitive organization. THM addresses the construction and retention of a working model, strategy selection, control of cognition flow, and the grounds for attributing a result to a participant or group. ATD examines the relationship between requirements and available capacity, the coordination of interdependent decisions, and changes in system capability over time. Both models apply to distributed work. Their difference lies in what they explain; the scale of organization is determined by the research question.

An intermodel relationship establishes how a construct or observation in one description contributes to an explanation formulated in the other. This requires specifying a common task, system boundary, time window, and method of verification. This section distinguishes three kinds of relationship: correspondence between descriptions of the same process, inclusion of a local test within a broader assessment profile, and a hypothesis about the accumulation or propagation of effects. This distinction preserves the specificity of the original concepts and makes the grounds for a cross-scale inference explicit.

The twelve relationships form three groups (Figure 3.1). The first connects descriptions of organization, resources, and control; the second connects transfer, support, and recoverability to changes in system state; and the third connects local processes to long-term and systemic effects.

**Figure 3.1. Map of Intermodel Relationships Between THM and ATD**

```mermaid
flowchart LR
    subgraph thm["THM"]
        t1["Working model<br/>and flow control"]
        t2["Support, transfer,<br/>and recovery"]
        t3["Depth of mastery, trace,<br/>and cycle switching"]
    end
    subgraph links["Intermodel relationships"]
        b1["1–4 · Comparison<br/>of constructs"]
        b2["5–8 · Verification<br/>and accumulation of effects"]
        b3["9–12 · Dynamics<br/>of capability and the system"]
    end
    subgraph atd["ATD"]
        a1["Capacity, ownership,<br/>and coordination order"]
        a2["Valid transfer,<br/>adaptation, and systematization debt"]
        a3["Flattening, hysteresis,<br/>reactivity, and outcome"]
    end
    t1 --- b1 --- a1
    t2 --- b2 --- a2
    t3 --- b3 --- a3
```

The lines connect the domains of description being compared. The numbers correspond to the relationships in Tables 3.1–3.3. For each relationship, the common task, system boundary, time window, and type of basis—definition, methodological inclusion, or testable hypothesis—are established separately.

**Organization, resources, and control.** The execution contour constructs and verifies the working model. The support contour provides the conditions for this work: memory, tools, procedures, role allocation, and means of coordination. THM explains how model retention depends on these conditions; ATD allows the organization of the supporting system itself to be examined. The first relationship requires a functional account of each component's contribution. The involvement of an external support is established through the function it performs, while changes in human capability are established through the preservation and development of independent performance.

The second relationship connects the working horizon and effective capacity. The working horizon, denoted in THM by H_work, characterizes the complexity of the model actually retained in a particular task. Effective capacity, denoted in ATD by K_effective, represents the part of the system's capacity for cognitive work available under the given conditions. Retaining a complex model depends on available resources, but the indicators themselves measure different things. The same working horizon can be achieved with different costs, support quality, and workload distributions; similar available capacity permits different strategies for its use. The relationship is therefore established through an account of the task and the organization of work, with complexity and resources assessed separately (THM, §10.4; ATD, §6.5).

The third relationship concerns ownership and human agency. cg-flow ownership characterizes actual control over the framing, execution, verification, and continuation of work. Human agency characterizes a person's ability to originate intentions, make choices, and redirect action. In distributed cognition, its functional contribution is expressed in detecting local conditions, independently assessing a decision, and being able to change the shared framing of the problem.

A participant perceives constraints through their own actions, domain experience, interactions with others, and the state of their resources. This perspective can reveal conditions not yet represented in the shared model. Its contribution is realized through access to consequential information, substantive verification, and the ability to influence a decision. Independent assessments maintain differences among approaches and the criteria for their applicability. Verification and comparison of results allow these differences to be used while preserving the shared task.

Reduced human agency creates a functional risk when the system loses the corresponding channels for detecting conditions, checking decisions, and revising them. Current results may nevertheless be maintained through external support. Vulnerability becomes apparent when changes require a different framing or course of action. What matters is the preservation of these functions across the distributed organization: delegation can free resources for performing them, and other participants can take on part of the verification and control (THM, §31; ATD, §§6.10–6.14).

The fourth relationship requires a distinction between processing depth and orchestration order. Actual processing depth, N_depth_actual, concerns how far the model is worked through within the selected strategy: the relationships, constraints, and grounds for verification and transfer that are available. Orchestration order, N, concerns the coordination of interdependent decisions. Moving to the next order involves integrating them into a single decision that remains decomposable into its components. In-depth analysis provides grounds for such coordination; realizing it also depends on coverage of dependencies and the quality of organization. Reduced depth under a limited budget primarily characterizes a particular episode. A change in persistent capability is established across a series of comparable tasks (THM, §8.14; ATD, §§6.7–6.9).

**Table 3.1. Comparing Organization, Resources, and Control**

| No. | Comparison | Content of the Relationship | Condition for Interpretation |
| --- | --- | --- | --- |
| 1 | Execution and support contours | Conditions for constructing the working model are related to the organization of the supporting system | The actor, support used, and support function are established for each action |
| 2 | Working horizon and effective capacity | The complexity actually retained is related to the resources available to the system for work | The task, system boundary, and time window are the same; complexity and capacity are assessed separately |
| 3 | cg-flow ownership, ownership of the decision cycle, and human agency | Control of the work process is included in the analysis of framing, choice, verification, and redirection of a decision | The actual carriers of the functions are identified; formal approval of the result is considered separately |
| 4 | Processing depth and orchestration order | Working through the model provides grounds for coordinating interdependent decisions | The depth of the selected strategy and the quality of coordination have separate criteria |

The first four relationships establish correspondences between descriptions. They preserve differences in units of analysis and methods of verification: model complexity, available capacity, ownership, and coordination order characterize different aspects of the same organization of work.

**Transfer, support, and recoverability.** The fifth relationship connects transfer in THM to a valid transition to a higher coordination order in ATD. Transfer is expressed in applying a model beyond the original situation: when conditions, task structure, or available support change. Independent reconstruction reveals which relationships and grounds are available to a participant or group. A valid transition to a higher order, denoted in ATD by ValidTransfer, additionally requires coverage of consequential dependencies, internal consistency, predictability of implementation, quality of decomposition of the overall decision, and reduced rework. An independent explanation of an individual decision forms part of this test; the integrity of coordination is assessed at the level of interdependent decisions (THM, §8.13; ATD, §§6.8–6.9).

The sixth relationship distinguishes the local effect of support from the adaptation trajectory. A local assessment considers the useful result and the full costs of using a support, including verification, correction, coordination, and resumption of work. The trajectory characterizes changes in available capability, practice, ownership, and dependence on support across a sequence of episodes. On an expansive trajectory, freed resources are accompanied by sustained transfer and mastery of more complex coordination. On an erosive trajectory, the external contour sustains output while independent practice and the ability to reconstruct a decision weaken. Distinguishing these trajectories requires observations over time, including performance under changed support conditions. A rapid current result is compatible with either trajectory (THM, §14.8; ATD, §§6.11–6.12).

The seventh relationship clarifies recoverability. Within a work episode, the test concerns the possibility of returning to the model, reconstructing its grounds, and continuing the process. In an analysis of capability, independent performance is tested after a particular support is changed or removed. At the system level, the analysis considers the reproduction of carriers of competence, role allocation, verification practices, and the expected level of independence. Restored output with external support maintained characterizes a functional result. Recovery of independent capability requires additional observations of who retains the model, verifies it, and controls the continuation of work. Conditions for changing support must be appropriate to the risk of the process under study (THM, §§14.8, 17.9; ATD, §6.12).

The eighth relationship describes the accumulation of systematization debt. A weak trace leaves part of the work state and the grounds for a decision unavailable for subsequent use. When such situations recur, participants search for information again, reconstruct dependencies, check actions already performed, and redo the result. In ATD, systematization debt, denoted by SysDebt, characterizes the accumulating gap between changed activity and stable, verifiable, transferable models of that activity. Attributing costs to this mechanism requires recurrence and a common cause within a specified system boundary. The state of the debt and the costs it produces are accounted for separately so that the same rework occupies only one place in the calculation of total losses (THM, §§8.14, 15.4; ATD, §5).

**Table 3.2. Transfer, Support, Recoverability, and the Accumulation of Costs**

| No. | Comparison | Content of the Relationship | Condition for Interpretation |
| --- | --- | --- | --- |
| 5 | Transfer and a valid transition to a higher order | Independent reconstruction and transfer are included in testing sustained coordination of decisions | Coverage of dependencies, consistency, decomposability of the decision, predictability of implementation, and reduced rework are additionally verified |
| 6 | Local support effect and adaptation trajectory | A series of episodes connects current gains to changes in practice, ownership, and available capacity | Full costs, independent performance, and transfer are compared over time |
| 7 | Return to the working model and system recoverability | Recovery of an individual process is included in assessing the reproduction of capability, roles, and verification practices | Recovery of the result, independent capability, and the organization of work are distinguished |
| 8 | Weak trace and systematization debt | Recurrent loss of grounds increases the gap between the work state and the available model | Recurrence, a shared mechanism producing costs, the system boundary, and the accumulation period are established |

In relationships 5–7, a local test is included in a broader assessment profile. Relationship 8 describes a hypothesized accumulation mechanism: its presence is established through recurring costs and a persistent gap between work and its model.

**Long-term dynamics and the system-level outcome.** The ninth relationship connects THM's distinction between breadth and depth of mastery to domain flattening in ATD. Breadth characterizes the range of recognizable objects, tasks, and procedures. Depth concerns the causal relationships, constraints, exceptions, and methods of verification available. Expansion of recognizable content can outpace mastery of these relationships: an individual or group navigates familiar forms successfully but encounters difficulties when the task changes. This profile differs from a loss of previously available depth, which requires a baseline for comparison. Both cases are tested through reconstruction, transfer, and the nature of rework. Changes in the available horizon require a separate assessment (THM, §§10.3, 28.6; ATD, §4).

The tenth relationship introduces the history of changes in capability. Hysteresis in ATD expresses a hypothesized asymmetry between loss and recovery: after prolonged substitution for independent work, the return of capability is associated with restoring practice, its carriers, roles, and the reference norm. This norm is understood as the level of independent framing, verification, and reconstruction expected within the system. The same current result can therefore correspond to different possibilities for further work. Testing hysteresis requires comparison of the same capability over comparable time intervals while accounting for changed conditions. Prolonged recovery indicates the cost of returning; a claim of irreversibility requires separate grounds (THM, §39.6; ATD, §6.12).

People learn what counts as sufficient partly as they learn the work itself. If results are routinely accepted during training and early practice before anyone checks the conditions under which they apply, a person may come to use that same criterion to decide when a task is complete. When the workload eases, time becomes available for verification, but the familiar criterion for deciding that a solution is ready may persist. Being able to do more complex work when asked and being willing to devote effort to it on one’s own initiative show up under different conditions (ATD, §10.5).

The eleventh relationship connects initiative capture by a local cognitive cycle to systemic reactivity. In THM, such capture means that a new cycle begins to determine immediate actions and their success criteria while the original task frame and conditions for return are lost. Managed switching, in which the grounds for priority and a trace for continuation are retained, is a different mode. Systemic reactivity in ATD concerns disruption of control over interrelated work flows. A transition between these descriptions is warranted when local disruptions propagate along critical dependencies and weaken the contours that maintain the shared task. Such an inference depends on recurrence, propagation, and the state of coordination, while the intensity of an individual episode is treated as a characteristic of its conditions (THM, §27; ATD, §6.15).

The twelfth relationship establishes conditions for assessing the system-level outcome. Local results characterize actions performed and their immediate consequences. Their significance for the system is determined by their position in the dependency network, the criticality of functions, the duration of the effect, reversibility, and the risk of rare severe consequences. An average time gain or increase in output can be accompanied by accumulating vulnerability in a small number of critical handoffs. The overall assessment therefore considers functional performance, the distribution of ownership, human agency, and recoverability together. In ATD, functional stabilization through an external contour and sustained development of human or joint capability are distinguished on precisely these grounds (ATD, §§6.14–6.16).

**Table 3.3. Long-Term and Systemic Effects**

| No. | Comparison | Content of the Relationship | Condition for Interpretation |
| --- | --- | --- | --- |
| 9 | Breadth and depth of mastery; domain flattening | Growth in recognizable content is compared with access to relationships, constraints, and methods of verification | Depth lagging behind breadth is distinguished from loss of previously available depth; the latter requires a baseline for comparison |
| 10 | Independent work, hysteresis, and norm formation | The state of a previously acquired capability and the criterion for sufficient work learned in early practice are assessed separately | For the former, trace the loss and recovery of the same capability. For the latter, compare independent checking with performance when prompted under comparable conditions |
| 11 | Initiative capture by a local cycle; systemic reactivity | Loss of control over individual flows is considered a possible source of disruption in overall coordination | Propagation along critical dependencies and weakening of the contours maintaining the shared task are demonstrated |
| 12 | Local results and the system-level outcome | Episode results are incorporated into an assessment of robustness, ownership, and consequences for the system | Dependencies, criticality, duration, reversibility, and rare severe consequences are considered |

Relationship 9 distinguishes observed profiles of mastery; relationship 10 states a hypothesis about the dependence of recovery on the preceding trajectory; and relationship 11 states a hypothesis about the propagation of control disruptions. Relationship 12 establishes conditions for moving from local observations to assessment of the system-level outcome.

Together, these relationships establish rules for using THM and ATD jointly. The original constructs retain their definitions; incorporating a local test into a system-level assessment requires additional criteria; and a hypothesis about the accumulation or propagation of effects requires observation of the corresponding transition. On this basis, the analysis connects the organization of a work episode to changes in system capability, coordination, and robustness. The next section examines the interaction of these mechanisms and the systemic dynamics arising from their combination.



## 4. Interaction of Mechanisms and Systemic Dynamics

Intermodel relationships acquire explanatory force when their interaction over time is considered. The result of a work episode changes the conditions of subsequent episodes: it leaves an accessible or incomplete trace, frees or ties up resources, supports independent practice or transfers its functions to an external contour. These changes affect subsequent strategies, forms of coordination, and possibilities for recovery. Systemic dynamics arise from the sequence of these transitions and the feedback among them.

An integrated contour is defined here as a connected sequence of mechanisms linking local execution to a change in system state. Feedback arises when the result of this sequence changes the conditions of its next iteration. The six contours summarized in Table 4.1 form a qualitative model of this interaction. Definitions of the original concepts specify the model's components; statements about the direction and persistence of changes have the status of working hypotheses. Empirical confirmation concerns particular transitions, conditions, and time scales at which they occur.

**Table 4.1. Six Integrated Contours**

| Contour | Processes Connected | Result of Considering Them Jointly |
| --- | --- | --- |
| 1. Pressure and available capacity | Execution of episodes, rework, coordination, and adaptation | Distribution of resources between current results and the maintenance of capability |
| 2. Support and the adaptation trajectory | Local gains, independent practice, transfer, and ownership | Direction of change in capability and dependence on support |
| 3. Depth and coordination order | Working through the model, aligning dependencies, and implementing a decision | Conditions for a sustained transition to a higher orchestration order |
| 4. Trace and systematization debt | Retention of grounds, handoff, reconstruction, and recurring costs | Accumulation or reduction of the gap between activity and its accessible model |
| 5. Flow control and reactivity | Competition among local cycles, propagation of disruptions, and overall coordination | Conditions under which disruptions remain localized or become a mode of the entire system |
| 6. Functional and agency-related outcomes | Performance, ownership, human agency, recoverability, and the history of changes | A multidimensional profile of system state that accounts for critical dependencies |

The contours are distinguished by the transitions they explain. The same observations may contribute to several contours; a common accounting procedure is established for them when total costs are assessed. The numbering follows the sequence of the discussion below.

**1. Pressure and available capacity.** In ATD, task work and adaptation draw on a shared resource. Maintaining current execution also requires verification, coordination, context recovery, and learning to work with changes. Growth in output can therefore be accompanied by a redistribution of resources toward maintaining the process. As requirements approach available capacity, the cost of error and the cost of returning to work increase; the threshold region is characterized by a gradual change in robustness (ATD, §§6.1–6.6).

THM clarifies the local component of this transition. A limited execution budget changes the permissible strategy, the actual depth of analysis, and the quality of the trace retained. A partial reduction in depth can be sufficient for a particular task. What becomes dynamically consequential is a recurring combination of reduced analysis, incomplete verification, and subsequent recovery costs. As it propagates across connected processes, this combination increases effective pressure and reduces the share of capacity available for further work. In a numerical assessment, each resource expenditure must have a specified place in the accounts: describing its effects on pressure and capacity reveals two aspects of the mechanism while counting the corresponding loss only once (THM, §8.14; ATD, §§6.4–6.5).

**2. Support and the adaptation trajectory.** An external support changes the cost of current execution and the conditions under which capability is reproduced. The direction of subsequent dynamics depends on the use of freed resources, the preservation of independent practice, transfer, and actual decision ownership. An expansive trajectory develops when support makes model retention and verification easier and the freed resources are used for sustained work with more complex dependencies. Reduced rework creates resources for the next cycle of learning.

An erosive trajectory arises through persistent substitution for independent work accompanied by a reduction in practice, ownership, and the ability to reconstruct a decision. The external contour may maintain current output throughout. Weakening of independent recovery becomes apparent later and increases dependence on that same contour. Figure 4.1 compares these sequences. Functional external ownership by itself leaves the direction of the trajectory open: its assessment depends on changes in human practice, agency, and recoverability (THM, §14.8; ATD, §§6.10–6.12).

**Figure 4.1. Two Conditional Trajectories of Capability Change Under Support**

```mermaid
flowchart TB
    support["Local gain<br/>from external support"]
    subgraph expanding["Expansive trajectory"]
        resource["Resources for analysis,<br/>independent verification,<br/>and maintaining alternatives"]
        transfer["Transfer and coordination,<br/>testing alternatives<br/>when conditions change"]
        saving["Reduced rework<br/>and coordination losses"]
        capacity["Growth in available capacity<br/>with ownership preserved"]
        resource --> transfer --> saving --> capacity
        capacity -->|"resources for the next cycle"| resource
    end
    subgraph erosion["Erosive trajectory"]
        replacement["Persistent substitution<br/>for independent work"]
        practice["Reduced practice, verification,<br/>and availability of alternatives"]
        recovery["Weaker independent<br/>reconstruction and recovery"]
        dependence["Greater dependence<br/>on the external contour"]
        replacement --> practice --> recovery --> dependence
        dependence -->|"entrenchment of substitution"| replacement
    end
    support -->|"when practice and transfer are preserved"| resource
    support -->|"when independent practice is displaced"| replacement
```

The arrows denote hypothesized directions of influence when the stated conditions hold. Trajectories are established through a series of observations of transfer, practice, ownership, and recoverability. They may coexist across different functions of the same system. The magnitude of the effect and the duration of each transition require separate assessment.

Temporal asymmetry sharpens the difference between the trajectories. Gains in current execution become visible before changes in the composition of competence carriers and the expected level of independence. After prolonged substitution, recovery requires the renewal of practice, roles, and verification methods. Hysteresis expresses the hypothesis that the return of capability depends on this preceding history. Maintained output and restored independence are therefore assessed on different grounds (ATD, §6.12).

The reserve of alternatives links the current organization of work to the possibility of subsequent change. It comprises available approaches, partial models, skills, and distinctions whose grounds can be reconstructed and whose verification can be continued. Their value depends on application conditions, the availability of their carriers, and the cost of bringing them into use. Maintaining the reserve also requires resources.

Decision revision is subject to the environment's cost filter. The expected result is compared with the costs of search, verification, learning, coordination, implementation, and subsequent maintenance. A local adjustment may deliver an adequate result at lower cost. Limited scope for local improvement or new information can make revision at a higher level preferable. Its feasibility depends on the available budget, authority, and the ability to preserve critical functions during the transition.

Retained alternatives provide material for such revision. Selection based solely on current returns can therefore reduce the system's future possibilities. The adaptive value of the reserve is expressed in whether it helps restore an adequate result after conditions change, accounting for the full transition cost.

The reserve of alternatives can support the system's robustness and adaptability by enabling it to preserve critical functions and revise decisions when conditions change. Available approaches provide material for restoring an adequate result. Testing and mastering them can also expand the system's subsequent possibilities. Assessment of these effects considers the costs of maintaining the reserve, moving to another decision, and subsequent execution (THM, §§26, 28.6, 31; ATD, §§6.10–6.12).

**3. Depth and coordination order.** Working through a model provides local grounds for understanding dependencies. A transition to a higher orchestration order connects several interdependent decisions within a coordinated model that can be decomposed back into executable actions. Its dynamic effect lies in changing the recurring cost of coordination: when consequential relationships are preserved, contradictions, repeated coordination, and rework decrease.

This creates a connection to the expansive trajectory: sustained transfer frees resources, resources support independent practice, and practice strengthens the ability to retain and verify a coordinated model. Closing this loop requires reproducible transfer and a confirmed reduction in rework. The coherence of the overall representation is assessed together with coverage of dependencies, decomposition quality, predictability of implementation, and independent reconstruction. As the cost of maintaining the model rises, its advantages require renewed comparison with the full cost of coordination (THM, §8.14; ATD, §§6.8–6.11).

**4. Trace and systematization debt.** The trace carries the state of the working model across episodes and participants. If it retains grounds, constraints, open questions, and the next step, subsequent execution begins from an accessible work state. An incomplete trace passes an additional reconstruction task to the next episode. When this mechanism recurs within a persistent class of processes, current activity increasingly diverges from the models that the system can reconstruct, verify, and transfer.

Systematization debt characterizes this accumulated gap, while repeated reconstruction is one of the cost flows associated with servicing it. Distinguishing them makes it possible to trace the feedback: recovery costs reduce resources for analysis and recording, causing subsequent episodes to leave further incomplete grounds. Reducing the debt involves restoring a usable model and continuity across handoffs. The volume of documentation matters through the accessibility and verifiability of the necessary relationships; the effort required to create and maintain it belongs to the same resource balance (THM, §§8.14, 15.4; ATD, §5).

**5. Flow control and reactivity.** Competition among local cycles becomes consequential at the system level through the structure of dependencies. An urgent task can temporarily alter the order of work while preserving the shared frame, grounds for priority, and conditions for return. Initiative capture occurs when the immediate cycle begins to determine the criteria for action and the connection to the original task weakens. If these disruptions spread to coordination, verification, and handoff, overall coordination loses the ability to sustain a longer trajectory (THM, §27; ATD, §6.15).

Reactivity amplifies other contours: locally adequate closure leaves weak grounds, these increase recurring costs, and the increased load again narrows the opportunity for analysis and return. This loop is shown in Figure 4.2. Preserving the control contour makes it possible to localize the disruption: to maintain the shared task, revise priorities, and provide a reconstructable trace. The distinction between fragmental and full reactivity depends on which functions retain this compensatory capability (THM, §39.6; ATD, §§6.15–6.16).

**Figure 4.2. Load Accumulation Loop and Conditions That Limit It**

```mermaid
flowchart TB
    pressure["Increase in effective pressure"]
    budget["Reduced resources<br/>for analysis, verification, and return"]
    capture["Local cycles displace<br/>control of the shared task"]
    trace["Weak grounds for decisions<br/>and incomplete handoffs"]
    debt["Accumulation of systematization debt"]
    rework["Repeated reconstruction,<br/>verification, and coordination"]
    control["Preservation of the task frame,<br/>an adequate trace, and verification"]
    pressure --> budget
    budget -->|"when overall control weakens"| capture
    budget -->|"when supports are insufficient"| trace
    capture -->|"when disruptions propagate"| trace
    trace -->|"with recurrence and a persistent gap"| debt
    debt --> rework --> pressure
    control -.->|"limits capture"| capture
    control -.->|"limits the loss of grounds"| trace
```

Solid arrows indicate hypothesized channels through which load is amplified; dashed arrows indicate functions that limit the development of the loop. Feedback becomes systemic when disruptions recur, propagate along dependencies, and are insufficiently compensated. Maintaining control itself requires resources; its effect is assessed together with its costs.

Amplification of the loop depends on recurrence frequency, the criticality of the affected relationships, and the time required for recovery. The same local loss has different consequences in an isolated episode and at a node on which the continuation of several processes depends. At the organizational or institutional level, the reproduction of practice becomes additionally consequential: persistent handoff and verification practices can become embedded in roles, training, and understandings of an adequate result. A transition to this scale is established through observed spread and consolidation of practices while preserving distinctions among organizations and their operating conditions.

**6. Functional and agency-related outcomes.** The combined operation of the contours produces a state requiring several separate assessments (Table 4.2). Functional performance indicates the adequacy of current execution. Ownership identifies the actual center of control over the decision. Human agency characterizes participation in forming intentions, choosing, and redirecting action. Recoverability and the history of changes indicate which capabilities and forms of organization will persist when conditions change.

The system-level outcome is assessed over time. The first attainment of an adequate result, its sustained maintenance, and recovery after conditions change characterize different aspects of work. For the gap between effective pressure and available capacity, the analysis considers initial closure, the duration of maintained adequacy, reopening, and subsequent recovery. These observations are compared with the distribution of ownership, human agency, the availability of alternatives, and full costs. Development is expressed in an expansion of the system's subsequent possibilities (ATD, §§9.6, 11.1, 12.5–12.6).

**Table 4.2. Dimensions of the System-Level Outcome**

| Outcome Dimension | Object of Assessment | Significance for the System-Level Inference |
| --- | --- | --- |
| Functional performance | Adequacy of the result, timing, full costs, and robustness of execution. Initial attainment of adequacy, its duration, and reopening of the gap are recorded separately. | Indicates whether the current need is met and a resource reserve is preserved |
| Decision ownership | Actual retention of control over framing, the dependency model, choice, and verification | Indicates which participant or contour controls the decision cycle |
| Human agency | Participation in forming intentions, choosing, redirecting action, and accepting consequences. Includes detection of local conditions, independent verification, and influence on revision. | Characterizes people's ability to determine and revise action |
| Recoverability | Continuation of work after loss of support, a change of participants, or a handoff disruption. Available alternatives and the full cost of recovery are considered. | Indicates which functions, capabilities, and roles are reproduced when conditions change |
| History of change | Changes in practice, the composition of carriers, roles, and the norm of independence | Distinguishes identical current results associated with different recovery costs |
| Critical dependencies | Concentration of load and risk, cascading consequences, and reversibility | Keeps vulnerabilities concealed by averages within the overall assessment |

The rows form a profile of separate assessments. Combining them requires considering the dependency structure and the criticality of functions. Classification of a trajectory rests on consistent changes across several dimensions, and the strength of the inference retains the uncertainty of the original observations.

In ATD's classification, sustained functional stabilization through external ownership differs from agency-preserving adaptation. Expanding adaptation additionally entails capability development and growth in the reserve of available resources. These outcomes may be unevenly distributed: acceleration in one part of the system may be accompanied by greater verification or handoff load elsewhere. The system-level resultant therefore accounts for each part's position in the dependency network, effect duration, the possibility of recovery, and the consequences of disruption to a critical function (ATD, §§6.3, 6.14–6.16).

Considering the six contours together explains the origins of effects that become apparent beyond an individual episode. A change in the environment simultaneously affects current costs, the distribution of work, and the conditions for reproducing capability; feedback amplifies, compensates for, or delays these changes. The strength of this explanation depends on testing the transitions between mechanisms. Their temporal sequence, conditions of propagation, and contribution relative to alternative causes are consequential for an empirical inference. The next section examines the grounds and methods for this testing.



## 5. Testing Cross-Scale Explanations

A cross-scale explanation connects the organization of a work episode, changes between episodes, and the state of the system. Testing it concerns the transitions between these levels: what changed, through which process it affected the work, and under what conditions the consequences spread further must be established. A single research finding may support a local mechanism while leaving the systemic trajectory unresolved. Evidential status is therefore specified for each consequential link in the explanation.

**The status of claims and data.** Definitions, working hypotheses, observations, and synthetic constructions serve different functions in THM and ATD. A definition distinguishes objects of study; an observation records an event under particular conditions; and a hypothesis connects events through a proposed mechanism. Heuristic formulas preserve distinctions between quantities and conditions, while their numerical implementation requires separate justification of scales and calculation rules. These roles are summarized for cross-scale analysis in Table 5.1 (THM, Appendix 6, §§6.1, 6.3, 6.5; ATD, “Map of Evidential Status”).

**Table 5.1. Roles of Claims and Data in a Cross-Scale Explanation**

| Role in the Explanation | Content | Basis and Scope of the Inference |
| --- | --- | --- |
| Definition and analytical distinction | Working model, ownership, capacity, transfer, and the relationships among them | Specify the object of analysis and criteria; empirical applicability is established separately |
| Observation | Actions, delays, errors, changes in results, and available traces | Refers to a specified task, sample, and time window; its meaning depends on the event's place in the activity |
| Analytically constructed indicator | An aggregate assessment derived from several observations according to explicit rules | Requires disclosure of its components, scales, missing data, and sensitivity to the calculation method |
| Latent characteristic | A state assessed through a set of signs: available capacity, ownership, or human agency | Receives support through distinct criteria and comparison of explanations |
| Mechanism hypothesis | A proposed transition from a change in conditions to a change in process and outcome | Tested through discriminating observations, temporal sequence, and alternative causes |
| Synthetic scenario | A trajectory obtained under specified assumptions and model rules | Shows a conditional consequence of the implementation; frequencies and probabilities of real outcomes require empirical grounds |

The rows distinguish roles of knowledge within an explanation rather than steps on a single scale of confidence. One construct can have a theoretical definition, an analytical estimate for an observed period, and a synthetic future trajectory. Status is specified for the particular claim and how it was obtained.

Data on an individual mechanism support the part of the explanation to which the conditions under which they were obtained apply. An intermodel inference additionally requires establishing the relationship between the THM and ATD constructs. For example, the depth of verification of an individual decision and a group's ability to coordinate interdependent decisions are assessed separately. Their relationship is studied with reference to the distribution of functions, access to supports, and the possibility of independent reconstruction. This design allows the synthesis's additional explanatory contribution to be tested (Manifesto, §7.5 and Appendix 4).

**Unit of observation and measurement.** The claim being tested specifies the task, participants, supports used, system boundary, and time window. The distinctions that should be observable are then defined. Returning to work may involve searching for information, reconstructing relationships, selecting a check, or waiting for authorization. Each operation has its own function. The frequency of repeated inquiries becomes meaningful after requests for missing grounds are distinguished from substantive mutual verification of an already reconstructed model (Manifesto, §§9.1, 9.5–9.6).

Operationalization preserves distinctions among time, errors, reconstruction quality, workload distribution, and access to critical functions. The execution budget in THM describes a configuration of time, retention, verification, recovery, and acceptable risk. An aggregate indicator is constructed according to explicit rules, with sensitivity to the selected scales and weights checked. Latent characteristics require a set of substantively distinct criteria. The same sign can contribute to several descriptions while retaining the status of a single observation; the degree of independence among criteria must be justified (THM, Appendix 6, §6.3; ATD, “Map of Evidential Status”).

**Temporal sequence and distinguishing causes.** Figure 5.1 sets out the general testing structure. The baseline permits assessment of change, the intermediate process permits testing of the hypothesized mechanism, and observation of connected tasks and delayed performance determines the scope of further inference. Time windows are selected according to the rate of the changes under study: search effects, accumulated rework, and changes in independent capability require different observation horizons.

**Figure 5.1. Testable Sequence of a Cross-Scale Explanation**

```mermaid
flowchart TB
    baseline["Baseline,<br/>task, and system boundary"]
    change["Change in support,<br/>load, or organization"]
    process["Hypothesized<br/>intermediate process"]
    episode["Quality and full<br/>costs of the episode"]
    linked["Consequences<br/>in connected tasks"]
    delayed["Capability at follow-up<br/>and recoverability"]
    alternatives["Alternative explanations<br/>and comparable conditions"]
    detect["Detection of a consequential<br/>change in conditions"]
    revision["Decision revision:<br/>level, alternatives,<br/>full transition cost"]
    recover["Recovery<br/>of an adequate result"]
    durable["Maintenance of the result<br/>and reopening of the gap"]
    baseline --> change --> process --> episode --> linked --> delayed
    change --> detect --> revision --> recover --> durable
    durable --> delayed
    alternatives -.->|"distinguishing mechanisms"| process
    alternatives -.->|"accounting for other changes"| linked
    alternatives -.->|"comparison with the baseline"| delayed
```

Solid arrows specify the sequence proposed by the explanation; dashed arrows denote conditions for interpreting it. Each link requires its own observations. A causal inference rests on the design of the comparison and the ability to distinguish alternatives; the sequence of events itself provides necessary but insufficient grounds.

A local mechanism is tested through a comparison in which competing explanations imply different expectations. If a working trace helps reconstruct consequential relationships, the change should be reflected in the retention of constraints and the selection of an appropriate check. If the effect is primarily due to information availability, the gain will appear mainly in search. Comparing a brief status report with a detailed record assesses the handoff methods as a whole. To assess the contribution of structure itself, structured and free-form representations must be compared with the same content and access. Reproduction of a familiar sequence is additionally compared with performance after a consequential task condition changes (Manifesto, §§9.1–9.2).

Alternative explanations are formulated through specific pathways of influence. Prior experience may facilitate reconstruction; access to materials may reduce search; authority may reduce waiting; and team composition and changes in the incoming task flow may affect rework. Learning to use the tool, participant self-selection, organizational changes, and the completeness of observations are also considered. Where possible, the comparison uses assignment to conditions or phased introduction of the change in comparable groups. In observational research, the strength of the causal inference is determined by which alternatives could be distinguished and which remain compatible with the data (ATD, Evidence and Measurement Appendix, subsections 8 and 10).

**Capability change and recoverability.** Development, compensation, and erosion are distinguished relative to the baseline. Development entails a sustained expansion of available independent capability after a series of episodes. Compensation is expressed in a result made possible by support while the previous level of independent performance is maintained. Erosion requires a confirmed decline in previously available capability, accounting for task complexity, participants' states, and ordinary variation in work. Interpreting difficulties after assistance is restricted requires a comparable baseline observation (Manifesto, §9.4).

The test changes the availability of the support function whose effect is being studied; the means normally used for the given class of activity are specified explicitly. Restricting a tool simultaneously changes execution conditions, so both the loss of its function and the preservation of the working model are assessed. Recoverability of a distributed system is considered separately from an individual participant's learning: critical functions may continue through other roles, source data, backup procedures, and retained traces. Test conditions must be appropriate to the risk; a simulated setting permits failure or handoff to be studied without disrupting the actual process (ATD, Evidence and Measurement Appendix, subsection 6; Manifesto, §9.4).

Testing adaptability includes changing a consequential task condition while preserving the available support. Observations cover detection of the change, revision of the model, choice of the level of adjustment, use of alternatives, and recovery of the result. Changes that do not affect the grounds of the decision allow assessment of the selectivity of the response and the costs of unnecessary revision.

Recoverability when support is restricted, degraded, or replaced is studied separately. Comparing these conditions distinguishes dependence on a means of execution, preservation of the working model, and the ability to adapt a decision to a new task. Baseline independent performance, the supported result, and a delayed test provide grounds for assessing acquisition of capability, stable compensation, and loss of a previously available skill (THM, §§26, 31; ATD, §§6.11–6.12, P11g8.6).

Testing ATD's synthetic trajectories distinguishes reproduction of historical data, forecasting for a subsequent period, sensitivity to assumptions, and the operation of modeled mechanisms. The model version, set of available data, calibration period, and forecast creation date are recorded for each calculation.

Subsequent observations are compared with the preserved trajectory and its corridor using the original parameters and calculation rules. Recalibration creates the next model version, which remains comparable with its predecessor. Parameters for human agency, the reserve of alternatives, and transitions between levels are tested against observations of the corresponding processes and their consequences. The result of a historical-series test retains its own scope of interpretation (ATD, §§9.6, 11.1, 12.5–12.6).

**Aggregation and the distribution of costs.** A system-level inference requires a connected series of episodes and an explicit method of combining observations. Preparation, execution, verification, handoff, reentry, and subsequent corrections are considered. Participants' labor and waiting time remain separately represented: a task can finish earlier with the same or greater total labor. Assessment by role and critical node shows where gains in one part of the process are accompanied by a transfer of load to another (Manifesto, §§9.3, 9.5).

Accumulated systematization debt is distinguished from the costs of servicing it. A particular repeated check may contribute to descriptions of handoff losses, coordination costs, and effective pressure; when total loss is calculated, it is assigned a specific place in the accounts. An overlap map allows a single event to be used in analyzing several mechanisms while counting its cost once. Aggregation also preserves time windows, dependency criticality, and severe cases concealed by averages. Changes in the threshold regime are studied at several levels of load and resources, with the inference's sensitivity to the selected indicators checked (ATD, §§6.4, 6.6; Manifesto, §§9.3, 9.5).

**Disconfirming observations and refinement of the explanation.** Substantive testing specifies in advance the results that would require narrowing a hypothesis, changing the proposed mechanism, or abandoning a particular transition. Table 5.2 illustrates these distinctions for the relationships discussed in preceding sections. It identifies possible grounds for revision rather than reporting experimental results.

**Table 5.2. Observations Requiring Refinement of the Explanation**

| Transition Being Tested | Observation at Odds With the Broader Explanation | Consequence for the Inference |
| --- | --- | --- |
| The trace facilitates recovery of the working model | Search decreases, while reconstruction of grounds and selection of a check remain unchanged | A navigation effect is supported; an explanation through model reconstruction requires additional grounds |
| Trace structure contributes beyond its content | Detailed free-form text and a structured record produce comparable results with the same content | The contribution of content is supported; an additional structural effect remains unconfirmed |
| Better handoff reduces system costs | The recipient saves time, but preparation, verification, or later rework absorbs the gain | The distribution of costs is refined; a system-level gain requires a full balance |
| Reduced verification depth weakens independent coordination | The team retains reliable detection and resolution of discrepancies under comparable dependencies, without transferring verification to another contour | The intermodel hypothesis is weakened for the observed conditions |
| Support develops or erodes independent capability | The gain persists with support, while independent performance after its restriction matches the baseline | The observation is consistent with stable compensation; development and erosion require a different trajectory relative to the baseline |

The inferences in the table assume comparable conditions, reliable measurement, and sufficiently precise observations. A claim that results are similar requires the ability to rule out a predefined, practically meaningful difference. When data are insufficient, uncertainty about the particular transition is retained.

A discrepancy is localized to the link to which the observation applies. If reconstruction quality improves but total costs remain unchanged, the local effect and system-level savings receive different statuses. If coordination is maintained because verification is transferred to another role, the distribution of functions and dependence on that role are refined. If an indicator mixes searching for missing information with useful mutual verification, its operational definition must be revised. Distinguishing measurement, mechanism, and scope of applicability makes model refinement specific (Manifesto, §§9.5–9.6).

The result of testing is formulated as a bounded inference about a particular transition: which data support it, which alternatives have been distinguished, under what conditions it holds, and what remains unresolved. If the baseline is inadequate, task criteria have changed, the composition of missing data is unknown, or subsequent consequences have not been observed, the inference is limited to the available links. Empirical support for a cross-scale explanation develops through the alignment of these tests. Detailed conditions for defining observations and attributing results are presented in A4.1–A4.2; tests of reconstruction and recoverability in A4.3; and differentiation of alternative causes and full cost accounting in A4.4. A4.5 addresses testing the interaction of mechanisms. The conditions for extending the resulting inference to other scales, environments, and domains are considered in the next section.

When moving between levels, identify the distinction that the next explanation preserves and the evidence supporting that transition.



## 6. Conditions for Transferring Cognitive Explanations

Transferring a cognitive explanation means applying a model of a mechanism to a different configuration of activity with justification. The original study establishes a relationship within a particular task, environment, and time window. When these conditions change, it is necessary to determine which relationships are preserved, which parameters take on different values, and which additional processes affect the result. Common features of cognitive organization provide a basis for this comparison; the applicability of a particular explanation is established through the conditions under which the mechanism operates.

**Distinguishing the objects of transfer.** In cross-scale analysis, the word “transfer” refers to three related but distinct objects. THM considers transfer of a solution method and a verifiable working model to a changed task. ATD specifies conditions for valid transfer of the orchestration order of interdependent decisions. CCM additionally considers transfer of an explanation of these processes across conditions and fields of activity (Table 6.1).

**Table 6.1. Objects of Transfer and the Grounds for Distinguishing Them**

| Object of Transfer | Content of the Transition | Basis of the Inference |
| --- | --- | --- |
| Solution method in THM | A participant reconstructs the principle, constraints, and verification method in a structurally changed task | Reconstruction, verification, and application under new conditions, with external supports explicitly considered |
| Orchestration order in ATD | A system coordinates a flow of interdependent decisions at the next order | Coverage of dependencies, coherence, predictability of implementation, decomposition, reduced rework, and independent reconstruction |
| Cognitive explanation in CCM | A hypothesized mechanism is applied to a different configuration of activity | Comparison of conditions, local definition of indicators, and testing of the mechanism in the new domain |

These transitions have different units of analysis. Solution-method transfer can contribute to the justification of orchestration-order transfer; the applicability of an explanation of either transition in another environment requires separate testing.

In THM, a completed result is correctly attributed by establishing which part of the model a participant can reconstruct, verify, and apply under changed conditions. In ATD, independent reconstruction is included within a broader set of requirements for coordinating decisions. Individual mastery of a solution method therefore supports the corresponding link in the systemic explanation; further inference depends on the organization of coordination and fulfillment of the other criteria (THM, §§14.8, 17.9; ATD, §§6.8–6.9).

**Preserved relationships and changing conditions.** Transfer concerns a specific relationship: for example, access to a trace facilitates recovery of the working model when reentering a task. Transferring this relationship requires establishing the trace's function, the content of the model being reconstructed, the place of reentry in the activity, and the conditions of verification. Two actions with the same name may serve different functions; a similar function may be realized through different means. The comparison therefore covers relationships among participants, supports, and the task.

Transfer of an explanation considers access to critical functions, the composition of the reserve of alternatives, authority to revise decisions, and transition cost. The same change in a tool or procedure can have different consequences when these conditions are organized differently. The comparison preserves the baseline capability, system boundary, and time window over which maintenance of the result and recovery are assessed.

A mechanism, an indicator, and a numerical estimate each have their own scope of applicability. Similar mechanisms can differ in the magnitude and even direction of the overall effect: reduced search costs may be accompanied by higher verification or coordination costs. An indicator receives a local operational definition, while a numerical estimate requires comparable scales, observation sets, and load regimes. Figure 6.1 shows the structure of this justification.

**Figure 6.1. Structure of the Justification for Transferring an Explanation**

```mermaid
flowchart TB
    source["Original explanation<br/>and the scope of its support"]
    target["New configuration<br/>of activity"]
    comparison["Preserved relationships<br/>and consequential differences"]
    hypothesis["Mechanism hypothesis<br/>under new conditions"]
    check["Local observations<br/>and differentiation of alternatives"]
    conclusion["Warranted inference<br/>and scope of transfer"]
    source --> comparison
    target --> comparison
    comparison --> hypothesis
    hypothesis --> check
    check --> conclusion
    target -.->|"definition of indicators"| check
    conclusion -.->|"refinement of conditions"| comparison
```

Solid arrows show the sequence of justification; dashed arrows show refinement of measurements and conditions. The diagram connects the original grounds to local testing; the resulting inference retains the limitations of both contexts.

Conditions for transfer are considered along six axes: development, scale, time, environment, intervention, and domain (Table 6.2). These axes specify the distinctions needed to describe a new configuration and preserve the connection between the general model and the particular domain in which it is tested.

**Table 6.2. Six Axes for Transferring a Cognitive Explanation**

| Axis of Transfer | What Changes | What Must Be Established Anew |
| --- | --- | --- |
| Development | Experience, learned ways of working, and available independent capability | The baseline, reconstruction in a changed task, and robustness when support changes |
| Scale | Carriers of the model, roles, dependencies, and centers of decision | The form of coordination, critical nodes, and rules for combining local observations |
| Time | Observation duration and the history of preceding work | Delayed consequences, accumulated costs, and changes in capability, roles, and the norm |
| Environment | Supports, distribution of functions, access to grounds, and control over the next step | Actual ownership, the full cost of use, and recoverability |
| Intervention | Training, work organization, environmental design, or rules of activity | The target mechanism, accompanying changes, outcome criteria, and conditions for stopping the intervention |
| Domain | Task content, quality standards, consequences of errors, and constraints | The meaning of indicators, domain-specific grounds, and the mechanism's contribution relative to alternative causes |

The axes are distinguished analytically. An actual transition often affects several axes simultaneously, so their interaction forms part of the conditions for transfer.

**Development and independently available capability.** Transfer between participants or stages of learning considers prior experience, ways of organizing the task, and available verification functions. Age and length of experience describe the developmental context; independent capability is established through performance. What matters is whether the participant can reconstruct the grounds for a decision, retain critical distinctions, and apply them when the task structure changes.

An external support may serve different functions at different stages of learning. For one participant, it retains a model already understood; for another, it supplies a consequential part of a solution not yet mastered. Comparing results includes the distribution of the participant's own work and external work, while testing internalization concerns the stability of reconstruction as support gradually changes. The adequacy of supported performance and the development of independent capability are assessed separately (THM, §§14.8, 17.9).

**Scale and the organization of dependencies.** Moving from a participant to a group, organization, or institution changes the carrier of the working model and the organization of control over action. At each scale, roles, a shared trace, synchronization costs, the center of decision, and critical dependencies are identified. The effective capacity of a distributed system depends on their organization. The method of combining local observations must preserve distinctions between ordinary parts of the work and nodes on which the continuation of other processes depends (ATD, §§1.2, 6.3).

An organizational or institutional inference additionally includes how practice is reproduced: participant training, handover of roles, verification procedures, and the maintained norm of an adequate result. Explaining the spread of a local loss requires demonstrating the channels through which it recurs and becomes established. An organization-level observation, in turn, concerns a particular distribution of roles and conditions; an inference about an individual participant's capabilities requires data on that person's own contribution. Scaling preserves the units of analysis of each transition.

**Time and dependence on the preceding trajectory.** A work episode permits assessment of current execution, verification, and context recovery. A series of connected episodes reveals rework and the accumulation of costs. Longitudinal observation reveals changes in capability, practice, ownership, dependence, and the norm of independence. Transfer across these horizons requires tracing the process connecting a short-term effect to a subsequent state.

In ATD, hysteresis expresses the dependence of recoverability on the system's history. The same current performance may be sustained by different sets of carriers and different degrees of preservation of independent practice. Comparison of states therefore includes the duration of external substitution, changes in roles, and access to ways of recovering. Reversing an environmental change is assessed as a separate transition: the conditions for capability to return depend on what was preserved while the preceding mode was in operation (ATD, §6.12).

**Environment and the distribution of cognitive functions.** The environmental projection is defined by how work is actually organized. Non-agentic support, assistance, delegated execution, and external ownership differ in where the model is retained, who selects the next step, who verifies the result, and who can reconstruct the decision. The presence of AI characterizes the means used; the mode of cognitive work is established through the distribution of these functions (THM, §§17.9, 21.10).

Transferring a result between environments considers the costs of framing, access to grounds, interaction, verification, exceptions, and handoff. Similar interfaces may serve different ownership arrangements, while a change in technology may preserve the previous distribution of functions. Comparability is established at the level of work organization. Changes in urgency, risk, or a participant's role can alter the actual mode during a task; such a transition forms part of the description of applicability conditions (THM, §21.10).

**Intervention and changes in the conditions under which a mechanism operates.** Training, adaptation of an existing environment, design of a new environment, and regulation act through different combinations of functions. Each intervention specifies a target mechanism, expected change, possible compensatory dependence, outcome criteria, and stopping conditions. This connects the explanation of an observed process to testing a way of changing it.

The outcome of an intervention is assessed together with the changes it introduces into the distribution of work. For example, a mandatory handoff form may reduce uncertainty for the recipient while increasing preparation costs. If training is accompanied by changes in the tool and role allocation, the observed outcome applies to the combined configuration; each component's contribution requires a comparison that can distinguish it. Conditions for transfer include the resources required to maintain the intervention, reversibility, and the ability to continue work after a critical support is restricted (THM, §§14.8, 21.10).

**Domain and local criteria.** The general model provides a language for analyzing retention, reconstruction, verification, coordination, and dependence. The domain specifies task content, standards for an acceptable decision, consequences of error, and constraints on action. In digital intellectual work, this allows the interface, state retention, handoff, and AI contribution to be considered as parts of the overall organization of cognition. Moving to another domain preserves the functional distinctions and requires new justification of domain-specific criteria.

For economic, social, and institutional processes, the contribution of the cognitive mechanism relative to other causes is consequential. In ATD, external shocks, political-economic processes, and resource processes are included in testing alternative explanations. Transfer of a cognitive model receives support when it explains differences in systems' responses while accounting for these conditions. Domain expertise ensures that content and constraints are correctly specified, while the cross-scale model connects them to the organization of cognitive work (ATD, §6.13). The current scope of analysis covers human cognition, its distributed forms, and external mediation.

Warranted transfer records the original inference, preserved relationships, consequential changes in conditions, local indicators, and the results of the new test. If only one link is confirmed, the scope of transfer is limited to that link. This way of extending explanations allows comparable knowledge to accumulate: refinement in a new domain clarifies both its distinctive features and the boundaries of the general model. The domain-specific conditions and application contract are set out in A4.6. The next section considers how these conditions are used in design and implementation.



## 7. Applied Transfer: Design and Implementation

Applied transfer connects an explanation of a cognitive process to changes in the conditions of activity. It includes selecting the function targeted by an intervention, how that function will be changed, and criteria for the suitability of the result. A cognitive mechanism provides grounds for the expected relationship between environmental design and participants' work. A design decision additionally considers goals, available resources, the distribution of responsibility, and consequences for connected tasks. Its basis comprises a general explanation, a local hypothesis, and testing of the particular application.

**Cognitive experience and applied frameworks.** Cognitive Experience (CgX) is a discipline that studies cognitive experience across domains. CCM presents it as an applied projection of cognitive mechanics. Its subject is the cognitive quality of the relationship among the human agent, task, environment, and external support over time. Its unit of analysis is the complete cognitive episode: entering the task, recovering context, constructing a model, choosing and acting, verifying, retaining a trace, and subsequently returning or handing work off. This unit connects the study of a mechanism to the design of the conditions under which it operates (Manifesto, §8.3).

The strategic framework Human-Native First (HNF) establishes the preservation of human agency as a normative orientation. Human-Native Design (HND) translates requirements for cognitive work into the design of products, processes, and environments. Human-Native Adoption (HNA) considers the acceptance and integration of changes into existing activity. Table 7.1 distinguishes the functions of these frameworks and CgX within a shared application cycle.

**Table 7.1. Functions of Applied Projections**

| Projection or Framework | Primary Subject | Contribution to an Applied Decision |
| --- | --- | --- |
| CgX | Cognitive quality of the relationship among the human agent, task, environment, and support over time | Description of the episode, hypothesized mechanism, and observable quality criteria |
| HNF | Preservation of human agency as a strategic goal | Normative orientations and constraints against which a change is assessed |
| HND | Design of products, processes, and environments | Design requirements and solutions with explicit conditions of application |
| HNA | Acceptance and integration of changes into existing activity | Participant preparation, a bounded test, and a decision on further use |

The rows distinguish functions within a shared cycle of research, design, and implementation. The suitability of a particular solution is established through their alignment in a specified task.

A normative goal and an explanation of a mechanism have different grounds. Data allow assessment of how a change affects execution, the distribution of functions, and subsequent capability. Whether these effects are acceptable is determined by the project's goals and constraints. In particular, HNF provides grounds for assessing the preservation of human agency, while cognitive mechanics explains the conditions under which people can understand, verify, and redirect action. Making both grounds explicit allows the design choice to be discussed and tested.

**From an observed difficulty to a design hypothesis.** Design begins by establishing where a loss occurs in the activity and what kind of loss it is. One outward sign can admit several explanations. Repeated questions during a handoff may arise from difficulty finding information, disagreement over readiness criteria, or lack of access to the grounds for a decision. These cases call for different changes: to navigation, to how verification is coordinated, or to the distribution of access and authority. Figure 7.1 shows the correspondence between the explanation of a difficulty and the domain of design action (Manifesto, §§8.3–8.4).

**Figure 7.1. Relationship Between a Disruption Mechanism and a Design Change**

```mermaid
flowchart TB
    observation["Repeated questions<br/>during a work handoff"]
    navigation["Information is hard to find:<br/>change navigation"]
    criterion["Criteria differ:<br/>coordinate verification"]
    access["Grounds are inaccessible:<br/>change access and authority"]
    intervention["Locally justified<br/>change in work"]
    evaluation["Model quality, full costs,<br/>ownership, and consequences"]
    decision["Decision on application<br/>and its scope"]
    observation --> navigation
    observation --> criterion
    observation --> access
    navigation --> intervention
    criterion --> intervention
    access --> intervention
    intervention --> evaluation
    evaluation --> decision
    decision -.->|"refinement of the cause"| observation
```

The branches illustrate different explanations of a similar observed difficulty and the corresponding domains of change. Selecting a branch rests on investigation; several causes may operate together. The dashed arrow denotes a return to the explanation when the result differs from expectations.

A design hypothesis connects three propositions: which condition changes, which operation becomes more accessible or reliable, and how this affects the complete episode. For example, retaining a consequential constraint in the trace should help the recipient account for it when selecting the next check. The observable result is the use of that constraint in the decision. Search time, reconstruction quality, and subsequent corrections retain their separate significance. This formulation allows a discrepancy to be localized to access to the support, understanding of its content, the ability to act, or consideration of consequences.

**The applied-transfer contract.** Grounds for selection and conditions of use are combined in a transfer contract (Table 7.2). Here, a contract means an explicit description of the relationship among a mechanism, design hypothesis, constraints, and testing. Its content preserves enough context for another participant to revise the decision and for results to be compared after conditions change.

Preserving human agency has both normative and functional grounds. HNF establishes its strategic priority. Cognitive mechanics explains the contribution of independent assessment, local knowledge, and the possibility of redirection to the operation of a distributed system. Functional testing assesses the consequences of changing these conditions; the normative decision determines their acceptability relative to the project's goals and constraints.

The application contract establishes who can detect a discrepancy, access the grounds, propose an alternative, and initiate revision. It includes resources for verification, conditions for drawing on retained approaches, and the procedure for moving between decision levels. A full assessment of application considers current execution, maintenance of these possibilities, and recovery after conditions change.

The first instances of a new practice mark the start of the transition. Its spread can be assessed by the share of work that people perform in the new way. Evidence that the practice has taken hold comes from whether people return to it when tasks compete for attention, someone else takes over, or external motivation weakens. While several ways of working coexist, the overall result depends both on the share of work covered and on how long each group has had to learn the new practice (ATD, §§12.2, 12.6).

**Table 7.2. Components of an Applied-Transfer Contract**

| Contract Component | What Is Recorded | Significance for Testing |
| --- | --- | --- |
| Task and scope of application | Participants, task class, connected roles, critical consequences, and time window | Defines the configuration to which the inference applies |
| Grounds and hypothesized mechanism | The observed loss, consequential relationships, and competing explanations | Allows the mechanism to be distinguished from an outward sign of the problem |
| Design hypothesis | The function being changed, the participant's expected action, and the consequence for the complete episode | Connects the solution's design to a testable effect |
| Local assumptions | Experience, data access, authority, load, resources, and maintenance of the support | Makes visible the conditions on which the result depends |
| Suitability criteria | Quality, full costs, ownership, recoverability, and acceptable dependencies. Robustness, adaptability, and recoverability are assessed separately. | Distinguishes an observed effect from a decision about its acceptability |
| Testing and scope of inference | Baseline, comparison, reentry, handoff, and delayed observation | Defines what is confirmed and which broader inference remains open |
| Spread and consolidation of the practice | Share of work covered, length of use in each group, and continued use when external motivation weakens or is withdrawn | Distinguishes first use, coverage, and people’s ability to sustain the practice on their own initiative |
| Change management | The responsible participant, grounds for the decision, and conditions for stopping, revision, and return. Authority to revise the parent-level formulation and the available reserve of alternatives are recorded. | Enables application to be adjusted in response to new data |

The contract specifies the content of the justification. Its form and level of detail are determined by the task, the cost of error, and requirements for subsequent verification.

Local assumptions connect the general model to a particular environment. Access to primary data, time for verification, participant preparation, and the right to revise a decision can determine the suitability of the same support. If these conditions change, the contract identifies which ground requires renewed testing. Criteria and stopping conditions are specified before assessing the result; their refinement preserves the original formulation and the reason for the change.

**Designing the complete cognitive cycle.** A design requirement describes a function within the activity: recovering the task version, distinguishing the verified from the hypothesized, accessing a ground, retaining the next step, or transferring responsibility. The particular form—a card, data view, procedure, training, or automated support—is selected in light of local conditions. Preservation of the function is checked during actual use, reentry, and handoff.

HND's digital projection specifies this approach for applications and interfaces. It considers task state, the connection between actions and their grounds, work with AI, verification, and the possibility of returning to a previous state. Faster action is assessed together with the costs of framing, correction, context recovery, and continuation of work. The distribution of costs across roles shows where a change helps one participant while creating additional load for another. At the organizational scale, dependencies among tasks, incentives, and authority are added to this assessment (Manifesto, §§8.4–8.5, 9.3).

When AI is used, access to original grounds and the actual possibility of revising the proposed model are consequential. What must be verified depends on which operations the external contour performs and which part of the decision remains accessible to the participant. The contract defines responsibility for the decision, the limits of delegation, how exceptions are handled, and how critical functions continue when support is restricted. Development of one's own capability and recoverability of the distributed system are assessed separately (Manifesto, §9.4).

**Implementing and maintaining a change.** Implementation includes preparing participants, coordinating roles, allocating resources, and incorporating a new practice into the existing flow of work. HNA connects these actions to investigation of the problem, selection of a measure, bounded use, and a local decision. Viability also depends on who maintains the support, updates the grounds, handles exceptions, and decides on revision. These functions form part of the cost and conditions of sustained use.

A bounded test specifies the task class, participants, and observation period. The baseline distinguishes the result of the change from differences in experience, workload, and the composition of work. The current episode, reentry or handoff, and observable delayed consequences are assessed. If several components are changed simultaneously, the result applies to their combined configuration; explaining the contribution of an individual component requires an additional comparison. A local result is assigned the scale and time horizon supported by observation (Manifesto, §§9.3–9.5).

The purpose of application determines the necessary distinctions among development, compensation, and erosion. Stable compensation may fit the task if its dependence on support, full cost, and recoverability remain within accepted boundaries. A claim of development requires data on changes in independently available capability; a claim of erosion requires confirmation of a decline from a previously available level. Classification of a local outcome retains the conditions of observation. Generalization to a long-term system trajectory requires separate grounds.

**Deciding on application and retesting.** Applied work culminates in a decision about the future of the change: use within specified boundaries, refinement, further study, or discontinuation. The grounds for the decision connect the observed effect to suitability criteria, remaining uncertainty, and responsibility for consequences. When results differ from expectations, the analysis identifies which component requires revision: the explanation of the mechanism, the design of the support, the conditions of implementation, or the method of assessment.

Extending a solution to other tasks and organizational units brings the transfer conditions in Section 6 back into consideration. Participants, dependencies, error criticality, load, and support availability change. The new application retains the original grounds, identified limitations, and signs that call for revision. Retesting addresses these differences and the functions on which the original result depended.

CCM's applied contribution is to preserve the explanatory connection throughout the path from the mechanism under study to design and organizational decisions. The same analysis considers immediate execution, the distribution of costs, and consequences for capability, ownership, and recoverability. Feedback from application refines the mechanism's operating conditions and the scope of the design hypothesis. On this basis, research, design, and implementation form a single cycle of knowledge accumulation; its explanatory possibilities and open questions are examined in the concluding section.



## 8. Explanatory Possibilities and Open Questions

Cross-Scale Cognitive Mechanics connects the organization of a work episode to the distribution of cognitive functions and changes in the system over time. Its explanatory contribution lies in establishing transitions: how a support changes available actions, how consequences are distributed among participants, and how repetition of these changes affects capability, ownership, and recoverability. Considering THM and ATD jointly allows hypotheses about these transitions to be formulated while preserving distinctions among their concepts and testing conditions.

The common system of understanding is organized around relationships among the individual, the task, other participants, and the means of activity. Individual performance is considered through its contribution to this organization: the grounds used, the part of the model independently retained, the checks performed, and the result handed on. At the group level, what matters is the coordination of these contributions, access to a shared trace, and the possibility of continuing work when the group's composition or environment changes. This formulation connects research scales through specified functions and dependencies.

**The current result and the subsequent trajectory.** Performance characterizes execution of a task relative to its criteria and full costs. Development, compensation, and erosion concern changes in available capability and how execution is supported. Dependence describes the conditions under which a critical function remains available, while recoverability concerns the possibility of continuing or restoring that function when those conditions are disrupted. Table 8.1 shows how similar current results can coexist with different grounds for further inference.

**Table 8.1. Distinguishing Results, Capability, and Robustness of Work**

| Observed Combination | Supported Inference | What Requires Separate Grounds |
| --- | --- | --- |
| With support, the task is performed faster while quality is maintained and full costs are considered | A local improvement in performance | Subsequent changes in capability and system costs |
| The gain persists under support; independent performance remains at the baseline | Compensation under the observed conditions | Persistence of the dependence and consequences of changing the support |
| After a series of episodes, independently available reconstruction and transfer to comparable changed tasks expand | Development of the capability under study | Breadth of transfer and the contribution of support relative to other factors |
| A previously available capability declines under comparable conditions and reliable measurement | Erosion of the capability component under study | The cause of the decline and consequences for the distributed system |
| Restricting a particular support makes a critical function unavailable | Dependence of the function on that support configuration | The origin and acceptability of the dependence and ways to recover |
| When a participant changes or support is restricted, critical functions continue through other roles, data, and procedures | Recoverability of the distributed system under the tested conditions | Independent mastery by each participant and preservation of decision ownership |

The rows concern different dimensions and may occur together. Their interpretation assumes comparable tasks, conditions, and criteria; persistence is established over the stated observation horizon.

Independent performance is assessed with an agreed set of ordinary means: the study concerns the contribution of a particular support while preserving comparability of other conditions. In ATD, functional stabilization, ownership, and human agency are assessed separately. A result sustained by an external contour has a different organization from one in which people retain the ability to revise the model independently or jointly. Assessing this distinction requires attention to participants' actual functions, access to grounds, and the possibility of redirecting action. External support itself permits different trajectories, which are established through observation of practice and capability over time (ATD, §§6.12, 6.14; Manifesto, §9.4).

Recoverability also depends on history. Similar current quality may be sustained by preserved independent practice, distributed backup functions, or concentration of critical knowledge in a single external contour. Changed conditions reveal differences that were difficult to detect during ordinary operation. Figure 8.1 brings together the perspectives required for such an explanation.

**Figure 8.1. Aligning Observations in a Cross-Scale Explanation**

```mermaid
flowchart TB
    episode["Current episode:<br/>result and full costs"]
    series["Series of episodes:<br/>handoffs and rework"]
    trajectory["Longitudinal trajectory:<br/>capability, ownership, and norm"]
    recovery["Changed conditions:<br/>preservation of critical functions"]
    synthesis["Comparison of mechanisms,<br/>function distribution, and history"]
    outcome["Outcome profile<br/>and scope of explanation"]
    episode --> synthesis
    series --> synthesis
    trajectory --> synthesis
    recovery --> synthesis
    synthesis --> outcome
```

The arrows denote the inclusion of different observations in a common explanation. Alignment preserves the units of analysis and uncertainty of each perspective; the way observations are combined is determined by mechanisms and dependencies.

**The cross-scale meaning of the hypothetical example.** In a hypothetical handoff of an unresolved incident, a digital log speeds up recording, while insufficient recording of intermediate grounds increases subsequent reconstruction. The specialist's fatigue, the design of the comment field, time for handoff, and access to verification jointly determine the quality of the model retained. As losses recur, they are distributed among roles and connected tasks. If abbreviated handoffs become embedded in staff training and work requirements, the explanation encompasses a change in the norm and its spread. A sector-level indicator identifies the observed problem; the contribution of this chain is established while accounting for equipment condition, incident complexity, workload, and participant composition.

The specialist taking over the shift finds a solution already recorded in the log. An experienced colleague notices that the equipment is operating in a different mode and asks the team to reconsider whether the solution still applies. The team catches the error in time. The next handoff, with a different shift team, can show which parts of the practice have carried over. If the specialist notices the change and starts the check independently, they are applying the norm on their own initiative. If they can confidently perform the same check after a prompt, they have the skill, while noticing the need for a check and setting it in motion still depend on a colleague.

Supporting the recording of grounds during diagnosis changes several parts of the system simultaneously. It can reduce the amount of reconstruction from memory, change verification costs, and affect the practice of articulating grounds. Explaining its result requires establishing what is retained and used when work continues. Even with identical acceleration of handoffs, subsequent outcomes may differ: accumulation of accessible experience, stable compensation through support, or a decline in previously available capability. The hypothetical example illustrates the object of joint analysis; the status of each transition is determined by the corresponding observations.

**Scope of the explanatory contribution.** THM connects the work that can be performed to the model actually retained, execution conditions, verification, and transfer. ATD considers effective pressure, available capacity, alignment of dependencies, and systemic dynamics. CCM compares the conditions under which these constructs contribute to explaining the same process. The synthesis provides additional explanatory force where their relationship distinguishes outcomes that remain similar when results or load are assessed separately.

Such an inference has a specified evidential structure. A theoretical distinction identifies the object of observation, a working hypothesis states the expected relationship, and empirical data provide support under particular conditions. Persistence of a local effect, propagation across tasks, and changes in the norm require their own grounds. Heuristic relationships guide comparison of quantities and mechanisms; numerical use depends on operational definitions, calibration, and sensitivity testing (THM, Appendix 6, §§6.1, 6.5; ATD, §6.13).

**Open questions.** The central research task is to establish conditions connecting local cognitive work to the dynamics of a distributed system. Table 8.2 identifies questions for which discriminating observations have direct explanatory significance. They bring together analysis of capability, coordination, accumulated losses, and recovery.

Research is needed into the conditions under which participants' independent assessments preserve useful diversity of approaches, this diversity remains accessible, and its use improves the result after the environment changes. Relevant factors include the distribution of functions among participants, the cost of maintaining the reserve, the grounds for selecting a level of revision, and the consequences of selection based on current returns.

**Table 8.2. Open Questions and Discriminating Observations**

| Open Question | Discriminating Observations | Significance for the Explanation |
| --- | --- | --- |
| Under what conditions is verification depth related to coordination order? | Separate changes in verification and independent resolution of discrepancies under comparable dependencies | Refines the intermodel relationship between THM and ATD |
| What determines the transition from support to development or stable compensation? | Changes in reconstruction and transfer relative to the baseline under different forms of participation and verification | Identifies conditions for capability change |
| How does the distribution of verification affect system robustness? | Transfer of functions among roles, concentration of load, and continuation of work when a critical node is restricted | Distinguishes collective robustness from hidden concentration of dependence |
| When does recurrent local loss change the norm of work? | A connected sequence of incomplete handoffs, repeated actions, training of new participants, and consolidation of requirements | Provides grounds for moving to the organizational and institutional scales |
| How does the history of substitution affect recovery? | Comparison of loss and return of functions while accounting for retained carriers, roles, traces, and the norm | Refines hypotheses of hysteresis and the cost of reversing a change |
| Which relationships are preserved across domains? | Comparison of a mechanism under different tasks, criteria, authority, and consequences of error | Identifies the shared part of the explanation and the necessary domain-specific additions |

The questions concern relationships and the conditions under which they operate. Support for, refinement of, or weakening of a particular hypothesis is determined by the content and precision of observations.

For the intermodel relationship, observing verification depth and the ability to coordinate decisions separately is especially consequential. If a team retains its previous reliability in independently resolving discrepancies despite a sustained decline in depth, and verification functions remain in the same contour, the corresponding hypothesis is weakened for these conditions. If consistency is maintained by transferring verification to another role or tool, the distribution of functions and dependence on the new carrier are refined. Given sufficiently precise observations, both results allow substantive revision of the explanation (Manifesto, §§7.5, 9.6).

Another consequential question concerns the transition from a recurring operation to a norm of activity. Accumulation of individual losses and the spread of a way of working may have different time scales and causes. Connecting them requires tracing how the preceding practice enters training, procedures, and participants' expectations, and then affects subsequent episodes. Organizational incentives, authority, external shocks, and resource constraints contribute to this explanation alongside cognitive mechanisms. Comparing their contributions determines the scope of the system-level inference (ATD, §6.13).

**Scope for further generalization.** The current framework concerns human cognition, including its distributed organization and external mediation. Extension across types of human activity requires retaining domain-specific criteria and establishing functional comparability. Comparative study of other forms of life is a separate prospect: for each mechanism, observable behavior, the unit of analysis, and grounds for comparison must be defined. Language, records, and institutional responsibility are included in the description of properties associated with specifically human organization (Manifesto, §§10.1–10.2).

Accumulating knowledge refines the composition of the general model, its concepts, and its boundaries. A recurring relationship acquires more specific conditions of applicability; a persistent discrepancy points to a missing mechanism, an unsuitable indicator, or the need to change the scope of inference. The synthesis's scientific productivity is determined by how consistently it generates distinguishable expectations and permits such refinement.

The research program aims to establish the conditions under which better current execution also supports human capability and the robustness of joint work. This requires understanding who bears the costs, where the grounds for decisions are retained, and which functions remain available after support changes. These distinctions constitute CCM's explanatory and applied value: they connect the observed result to the organization that enables it and to consequences extending beyond an individual episode.



## Appendix 1. Concepts and Notation

This appendix brings together the concepts needed to read the cross-scale analysis and relates the terminology of the Russian source to the notation of the original models. The Think Horizons Model (THM) describes the work episode, the model retained, and external support. Adaptation Threshold Dynamics and Systemic Effects of Distributed Cognition (ATD) describes demand, capacity, coordination, and adaptation dynamics. Cross-Scale Cognitive Mechanics (CCM) compares these descriptions and clarifies the conditions for moving between them.

Identification of a model indicates the source of a term's meaning. References to CCM identify its use in the synthesis and definitions formulated in the main text. A separate map of the functions of the applied frameworks is retained in §7, Table 7.1.

**Units of analysis and the organization of work.** Table A1.1 brings together concepts defining the boundary of the process, the carriers of the model, and temporal continuity. A work episode is distinguished within a distributed organization; an individual's contribution is considered together with the grounds, means, and relationships used.

**Table A1.1. Units of Analysis and the Organization of Cognitive Work**

| Concept | Content | Basis and Use in CCM |
| --- | --- | --- |
| Cognitive organization | Relationships among participants, means, rules, and processes enabling a working model to be constructed, verified, retained, and transformed | CCM synthesis, §2 |
| Work episode | Work by a specified cognitive node on the current task version within a defined time window and position in the overall process | ATD, §1.1; CCM, §2 |
| Cognitive system | The execution contour that actually performs intellectual work, retains the model, and verifies the result | ATD, §1.2; CCM, §2 |
| System of cognition | The support contour: people, roles, procedures, documents, interfaces, environmental memory, and supporting means | ATD, §1.2; CCM, §2 |
| Distributed cognitive system | A carrier of joint work in which partial models and operations are connected through integration, verification, and transfer of grounds | ATD, Appendix A; CCM, §2 |
| Distributed-system configuration | The particular composition of participants, means, and relationships for the period or task under consideration | ATD, Appendix A; CCM, §2 |
| Working model | A temporarily stabilized reconstruction of a situation available for current understanding, choice, action, and verification | THM, §8.4; CCM, §§1–2 |
| Cognition flow | A temporal sequence of cycles in which the task frame, model, priority, verification, trace, and next step are preserved or changed | THM, §24; CCM, §2 |
| Working-model trace | Retained states, relationships, and grounds from which work can be recovered, verified, and continued | THM, §§8.4, 15.4; CCM, §§2, 4 |
| Context handoff | Transfer of a result together with its grounds, constraints, open questions, and conditions for continuation | THM, §15.4; ATD, Appendix A; CCM, §2 |
| External support | A means contributing to retention, processing, verification, or recovery of a model; its contribution is assessed together with the cost of use | THM, §§8.10, 8.15; CCM, §§2–4 |

Execution and support functions can be combined in the same participant or means. The distinction concerns their role in a particular process.

**THM notation.** In Table A1.2, `S` denotes the human cognitive agent or specified carrier of the work under consideration, `T` a unit of intellectual work, `D` the domain, and `t` a moment or period. Whether a property can be attributed to an individual, a group, or another configuration is established by the conditions of the corresponding analysis.

**Table A1.2. Notation for the Work Episode in THM**

| Concept and Notation | Content and Scope of Interpretation | Definition in THM |
| --- | --- | --- |
| Working model — `W(S,T,t)` | The model actually assembled for specified work at a given moment or period | §8.4 |
| Required complexity — `C_req(T)`; required horizon — `H_req(T)` | Task requirements for the composition and organization of the relationships retained; provide grounds for assessing execution | §§8.5, 8.9, 8.15 |
| Retention resource — `U(S,t)` | The available capacity to maintain working coherence under the conditions considered | §§8.6, 8.15 |
| Competence — `Cptn(S,D,t)` | Means of working in a particular domain available to the human cognitive agent | §§8.7, 8.15 |
| Working horizon — `H_work` | The mode of work actually retained and verified; attribution concerns the specified carrier | §8.1; Appendix 1, §1.5 |
| Peak access — `H_peak` | The highest possible mode under favorable conditions; persistence of the working mode is assessed separately | Appendix 6, §6.3 |
| Effective working capacity — `R_eff` | Working sufficiency of the configuration of the human cognitive agent, environment, and supports | Appendix 6, §6.3 |
| Task frame, version, and strategy — `TaskFrame`, `TaskVersion`, `Strategy` | Framing conditions, their current specification, and the selected method of execution and verification | §§8.14–8.15; §24 |
| Execution budget — `M_budget` | Configuration of available time, retention, verification, recovery, and acceptable risk | §8.15; Appendix 6, §6.3 |
| Stress calibration — `M_stress` | Change in the mobilization contour under stress; characterizes calibration of execution | §§6.11, 8.15 |
| Allowed and actual depth — `N_depth_allowed`, `N_depth_actual` | Depth permitted by the budget and the depth of relationships actually retained and developed in the cycle | §§8.14–8.15 |
| Task cost profile — `Cost_profile` | Costs of entry, retention, verification, switching, trace preservation, and transfer under specified requirements | §§8.9, 8.15; Appendix 6, §6.3 |
| Effective support gain — `Support_gain_eff` | The contribution of the support incorporated into the current model and its verification | §8.15; Appendix 6, §6.3 |
| Cost of using a support — `T_use` | Full cost of entry, interaction, verification, recovery, adaptation of form, and the risk of false clarity | §8.15; Appendix 6, §6.3 |
| Net support effect — `Support_net` | Balance of effective gain and cost of use in the episode considered | §8.15; Appendix 6, §6.3 |
| Trace quality — `Trace_quality_required`, `Trace_quality_actual` | Required and actual suitability of the trace for subsequent reconstruction and verification | §§8.14–8.15 |
| Domain breadth | The range of objects, terms, and typical actions available to the human cognitive agent | Appendix 6, §6.3 |
| Domain depth | Access to causal relationships, conditions, constraints, and methods of verification within a domain | Appendix 6, §6.3 |

The notation retains its meaning in THM. Subscripts and arguments specify the carrier, task, domain, and time; attribution of capability requires separate grounds.

THM expresses the net support effect as `Support_net = Support_gain_eff − T_use`. This is a heuristic distinction between gain and the full cost of support. Its numerical implementation requires a common basis for comparing the components. A positive balance characterizes the support's usefulness in the episode; changes in the working horizon and subsequent capability are assessed through model ownership, verification, recovery, and transfer.

**ATD notation.** Table A1.3 preserves the distinction between the total resource, its effective state, and demand indicators. Components of cognitive work describe expenditure of the shared resource. Attributing an observed cost to several mechanisms requires explicit treatment of overlaps when costs are summed.

**Table A1.3. Resource and System Notation in ATD**

| Concept and Notation | Content and Scope of Interpretation | Definition in ATD |
| --- | --- | --- |
| Total cognitive demand — `D_cog` | Aggregate demand from task work, adaptation, coordination, recovery, and debt servicing | §6.1; Appendix A |
| Demand components — `W_task`, `W_adapt`, `W_coord`, `W_recovery`, `W_debt` | Task work, adaptation, coordination, recovery, and debt servicing, respectively; summation requires accounting for overlaps | Appendix A; §§6.4–6.5 |
| Cognitive capacity — `K_cog` | The system's finite capacity to support the aggregate cognition flow within a comparable work window | §6.1; Appendix A |
| Cognitive density — `CDI` | The number of nominal units of cognitive cycles requiring support per unit of time | Appendix A |
| Baseline environmental pressure — `CDI_base` | An operational construction of pressure channels; components and weights are defined by the domain | §6.2; Appendix A, §A.1 |
| Effective pressure — `CDI_effective` | A latent state of effective pressure, assessed through a coordinated observation profile covering demand, debt, losses, verification, dependence, and coordination. | §§1.4, 6.4; Appendix A, §A.1 |
| Effective available capacity — `K_effective` | The state of the actually available share of total capacity, accounting for work organization, support, and losses | §§1.4, 6.5; Appendix A, §A.1 |
| Normalized indicators — `E_CDI_norm`, `K_cog_norm` | Proxies for effective demand and total cognitive capacity expressed on a common analytical scale | §6.6; Appendix A |
| Proximity to the adaptation threshold — `rho_ATD` | Ratio of normalized indicators of demand and total capacity | §6.6; Appendix A |
| Effective gap — `Gap_effective` | Difference between effective pressure and effective available capacity on a shared scenario scale | §6.6; Appendix A, §A.1 |
| Systematization debt — `SysDebt` | The accumulated gap between activity and reconstructable, verifiable, transferable models; includes residues of unfinished or weakly consolidated cycles | §5; Appendix A; CCM, §§3–4 |
| Orchestration order — `N` | The order at which a flow of interdependent decisions of the preceding order is coordinated, with the overall decision decomposable into executable actions | §6.8 |
| External dependence — `external_dependency` | An index of the intensity of nonrecoverable dependence on an external contour; its scale is specified through operationalization | Appendix A, §A.1 |

The resource architecture, proxies, and latent states are distinct. Numerical comparison requires an aligned scale, system boundary, and work window.

The two expressions used for threshold diagnosis have different bases: `rho_ATD = E_CDI_norm / K_cog_norm` and `Gap_effective = CDI_effective − K_effective`. The first relates normalized indicators of demand and total capacity; the second describes the gap at the effective layer. The ratio requires a defined positive denominator; both expressions assume comparable units of analysis and an aligned scale. The sign of the gap characterizes the functional relationship between demand and the means available for execution. Ownership, human agency, and recoverability have their own assessment criteria (ATD, §§6.6, 6.10–6.12).

**Ownership, verification, and transfer.** The concepts in Table A1.4 establish which functions are available to a participant or distributed system. A study of independent reconstruction specifies in advance the set of ordinary means and the particular support whose contribution is being tested. This formulation preserves the connection between observed capability and the conditions of activity.

**Table A1.4. Ownership, Verification, and Transfer**

| Concept and Notation | Content | Model and Basis |
| --- | --- | --- |
| cg-flow ownership | Preservation and recovery of continuity of the task, its current version, trace, next step, and conditions for completion or handoff | THM, §24 |
| Decision ownership — `ownership` | Actual retention of control over framing, the model, alternatives, choice, and the possibility of redirecting a decision | ATD, §6.10; CCM, §2 |
| Cognitive authorship | Ownership of the semantic assembly of a result, with the ability to reconstruct consequential grounds and checks | THM, Appendix 1, §1.5; CCM, §2 |
| Responsibility | The obligation to accept consequences, remain accountable for open risk, stop an action, or initiate revision within one's authority | CCM, §2 |
| Ownership of the next step | A specified obligation to initiate continuation of work from the retained state or to hand that obligation over | THM, §24; CCM, §2 |
| Human agency — `agency` | People's ability to originate intentions, choose, redirect action, and accept consequences | ATD, §6.10 |
| Independent reconstruction | Recovery of critical relationships, constraints, and grounds, with the possibility of verification and correction using an agreed set of ordinary means | THM, Appendix 1, §1.5; CCM, §§6, 8 |
| Verification action — `Verify` | An action, comparison, or transfer through which the model is checked against task constraints and an observed result | THM, §§8.11, 8.15 |
| Traceability — `Traceability` | The possibility of reconstructing the origin of a result, transformations performed, grounds used, and checks completed | THM, §§8.12, 8.15 |
| Transfer — `Transfer` | Application of a model, criterion, or verification method beyond the original situation, accounting for the conditions of the new case | THM, §§8.13, 8.15 |
| Valid order transfer — `ValidTransfer` | A sustained transition to a higher coordination order with coverage of dependencies, consistency, predictable implementation, decomposition, reduced rework, and independent reconstruction | ATD, §6.9 |

The same participants may combine several relationships. Functional control by an external contour and human agency are assessed separately.

**Capability and system state over time.** Table A1.5 connects the current result to the subsequent trajectory. Establishing an outcome requires specifying the carrier of the capability, comparable tasks, and observation duration. Recoverability additionally requires definition of the critical functions and the change in conditions being considered.

**Table A1.5. Changes in Capability and System State**

| Concept | Content and Conditions for Establishing It | Basis and Use in CCM |
| --- | --- | --- |
| Functional performance | Task execution relative to criteria, timing, and full costs within a specified observation boundary | CCM, §§4, 8 |
| Capability development | Expansion of subsequently available solution methods, independent reconstruction, and transfer relative to the baseline on comparable tasks. Established through subsequent possibilities; current gains under support are assessed separately. | CCM, §§2–7; THM, §§26, 28.6, 31; ATD, §§6.10–6.14 |
| Compensation | A supported gain while independent performance remains at the baseline under the observed conditions | CCM, §8 |
| Capability erosion | A decline in previously available capability under comparable conditions and sufficiently precise observation | ATD, §6.11; CCM, §§4, 8 |
| Recoverability | The ability to resume critical functions and restore an adequate result after disruption, accounting for time, costs, and available means. The Russian term “восстанавливаемость” is an accepted variant; functions may return through a different configuration. | CCM, §§2–7; THM, §§26, 28.6, 31; ATD, §§6.10–6.14 |
| Reference norm of independence | The level of independent framing, verification, ownership, and reconstruction expected within the system | ATD, §6.12 |
| Hysteresis | Dependence of recovery on the preceding trajectory of loss of practice, carriers, roles, and the norm; the hypothesized asymmetry requires longitudinal testing | ATD, §6.12; CCM, §§3–4 |
| Integrated contour | A connected sequence of mechanisms linking local execution to a change in system state | CCM synthesis, §4 |
| Feedback | Change in the conditions of the contour's next iteration resulting from its preceding outcome | CCM synthesis, §4 |
| Reactivity | A shift toward short responses to urgent inputs; its systemic significance is determined by propagation along dependencies and preservation of overall coordination | ATD, Appendix A; CCM, §4 |
| Adaptation threshold | A gradient region in which demand approaches capacity or persistently exceeds it, accompanied by changes in the robustness of work | ATD, §6.6; Appendix A |
| System-level resultant | Joint assessment of local changes, accounting for dependencies, criticality, duration, reversibility, and propagation | ATD, §1.3; Appendix A; CCM, §§3–4 |
| Robustness | The system's ability to preserve critical functions and the adequacy of results under disturbances within a specified range of conditions. Concerns preservation of functions; the disturbance, range, and sufficiency criterion are specified. | CCM, §§2–7; THM, §§26, 28.6, 31; ATD, §§6.10–6.14 |
| Adaptability | The ability to change the working model, course of action, or organization of functions when conditions change consequentially, achieving an adequate result while accounting for the full cost of the change. Concerns changing the solution method; adaptation denotes the process, and adaptability the capability. | CCM, §§2–7; THM, §§26, 28.6, 31; ATD, §§6.10–6.14 |
| Stress resistance | The ability to maintain the necessary quality of activity under stressors within specified conditions and a time window. Used when stressors are explicitly specified; does not replace the general concept of system robustness. | CCM, §§2–7; THM, §§26, 28.6, 31; ATD, §§6.10–6.14 |
| Antifragility | A system property of benefiting from variability or disturbances according to an explicit criterion within a specified range of exposures. A specialized term; requires comparison with a regime of lower variability and accounting for losses and costs. Not a synonym for robustness, adaptability, recovery, or learning. | CCM, §§2–7; THM, §§26, 28.6, 31; ATD, §§6.10–6.14 |
| Reserve of alternatives | An available set of distinct approaches, partial models, skills, and distinctions that enables continued search or decision revision when conditions change. Availability entails reconstructable grounds and the possibility of continuing verification; diversity of answers is assessed separately. | CCM, §§2–7; THM, §§26, 28.6, 31; ATD, §§6.10–6.14 |
| Level of decision revision | The level of framing at which changes are made to the grounds defining the space of permissible implementations of lower-level decisions. Distinct from system scale, the time horizon, H_work, and N_depth_actual. | CCM, §§2–7; THM, §§26, 28.6, 31; ATD, §§6.10–6.14 |
| Decision invariants | Relations and requirements treated as conditions to be preserved when selecting implementations at a given decision level. Their grounds can be revised at the parent level. Invariants specify the conditions common to the admissible options at this level. The reserve of alternatives consists of the available ways of solving the problem. | CCM, §§2–7; THM, §§26, 28.6, 31; ATD, §§6.10–6.14 |
| Transition cost | Costs of preparing, verifying, mastering, and implementing a changed decision, accounting for coordination, temporary disruption of work, and subsequent maintenance. Compared with the result over a specified time horizon; maintenance of the reserve is accounted for separately to avoid double counting. | CCM, §§2–7; THM, §§26, 28.6, 31; ATD, §§6.10–6.14 |

The rows concern different dimensions and may occur together. Development, compensation, and erosion are established relative to the baseline and observation conditions.

Assessment of changing conditions distinguishes robustness, adaptability, and recoverability. Considering them jointly describes preservation of functions, changes in the solution method, and restoration of the result. Development is established through expansion of subsequent possibilities; stress resistance applies to explicitly specified stressors. Antifragility is used for the specific proposition that exposures yield a gain under a specified criterion and range.

**Intermodel distinctions.** Table A1.6 brings together comparisons for which preserving the original meaning is especially consequential. A relationship between concepts is grounded through a mechanism and observation conditions; similarity of names does not by itself provide such grounds.

**Table A1.6. Distinctions in the Joint Use of the Models**

| Concepts Compared | Distinction Preserved | Basis |
| --- | --- | --- |
| Horizon of thinking and time horizon | The former characterizes the organization of the retained layers of a model; the latter concerns the duration of observation or the consequences considered | THM, §8.1; CCM, §2 |
| Working horizon `H_work` and effective available capacity `K_effective` | The mode of performing specified work and the available state of system resources have their own assessment criteria | CCM, §§3, 6; ATD, Appendix A, §A.2 |
| Actual depth `N_depth_actual` and orchestration order `N` | Elaboration of a particular decision differs from coordination of a flow of interdependent decisions | ATD, §§6.7–6.9; Appendix A, §A.2 |
| Net support effect `Support_net` and capability development | The balance of the current episode differs from changes in reconstruction, transfer, and practice over time | THM, Appendix 6, §6.3; CCM, §§4, 8 |
| cg-flow ownership, decision ownership, authorship, and responsibility | Task continuity, control over the decision cycle, semantic assembly of the result, and obligations concerning consequences are established separately | THM, §24; ATD, §6.10; CCM, §2 |
| Recoverability of a distributed system and an individual participant's mastery | Continuation of a function through other roles and supports has different grounds from its independent reproduction by that person | CCM, §§3, 8 |
| Debt state `SysDebt` and debt-servicing costs `W_debt` | The accumulated gap differs from the work needed to function with that gap | ATD, §5; Appendix A; CCM, §4 |
| Ratio `rho_ATD` and difference `Gap_effective` | Diagnosis of normalized total resources differs from the dynamics of the effective layer; direct conversion requires a separately specified correspondence between scales and states | ATD, §6.6 |

Comparing definitions establishes the scope of joint use of the models. The content and testing of the intermodel transitions themselves are developed in §§3–6.

Symbolic notation serves a navigational and heuristic function. References to the original works preserve their arguments, subscripts, and domains of definition. The notation connects definitions to the formulas in the source models. The meaning of an indicator is clarified through its unit of analysis, method of observation, comparison conditions, and the evidential status of the corresponding relationship.



## Appendix 2. Complete Map of Intermodel Relationships

This appendix develops the twelve relationships introduced in §3 through their documentary grounds, assumptions, methods of testing, and scope of inference. The Think Horizons Model (THM) describes the construction, retention, verification, and transfer of a working model. Adaptation Threshold Dynamics and Systemic Effects of Distributed Cognition (ATD) connects cognitive demand, capacity, and coordination to adaptation dynamics. Cross-Scale Cognitive Mechanics (CCM) specifies conditions for applying them jointly to a single process.

The completeness of the map refers to its coverage of these twelve relationships. Further development of the models permits new comparisons, which will require their own grounds. Definitions of the original constructs remain with THM and ATD; CCM's contribution is to describe the transitions between them explicitly.

### A2.1. Map Structure and Evidential Status

An intermodel relationship establishes which relation between two descriptions is used in an explanation. **Correspondence between concepts** identifies a shared function and the distinctions retained. **Inclusion of a test** determines the place of a local criterion within a broader assessment. **A transition hypothesis** specifies a proposed mechanism of change, accumulation, or propagation of consequences. These relationships have different evidential force: aligning definitions establishes the object of comparison, while a causal explanation requires observations of the mechanism in operation.

The common object of comparison is specified through the task, carriers of the model, distribution of functions, support mode, and time. THM and ATD both allow individual and distributed organization of work; their different roles in the synthesis are determined by the relationship being explained. Figure A2.1 shows how the connection between original definitions and the scope of subsequent inference is preserved.

**Figure A2.1. Structure of the Justification for an Intermodel Relationship**

```mermaid
flowchart TD
    T["THM: working model,<br/>execution, and verification"] --> C["Common object of comparison:<br/>task, roles, support, and time"]
    A["ATD: capacity, coordination,<br/>and systemic dynamics"] --> C
    C --> D["Correspondence between concepts:<br/>shared function and distinctions"]
    C --> V["Inclusion of a test:<br/>a local criterion<br/>within a broader assessment"]
    C --> H["Transition hypothesis:<br/>mechanism of change,<br/>accumulation, or propagation"]
    D --> R["Inference with a specified<br/>scope of applicability and status"]
    V --> R
    H --> R
```

The arrows denote the sequence of justification. The three kinds of relationship may be combined in one comparison: a definition establishes a distinction, a test clarifies conditions, and a dynamic hypothesis connects observations over time. The diagram does not specify an empirical law of causality.

Tables A2.1–A2.3 retain the numbers and groups of relationships from §3. Documentary references identify the content of the constructs. The testing column specifies observations that can distinguish interpretations; the procedures listed are conditions for testing, not reports of a completed study. Generalization across fields of activity is additionally governed by the conditions in §6.

### A2.2. Work Organization and Attribution of Capability

The first group of relationships defines what is being compared: execution and its support, the retained model and available resources, ownership and human agency, execution depth and coordination of decisions. It prevents similar results from being treated as evidence that the constructs explaining them are identical. For example, preserving decision quality when support changes permits several distributions of functions; distinguishing them requires establishing where critical relationships are retained and verification is performed.

**Table A2.1. Work Organization, Available Capability, and Ownership**

| Relationship and Documentary Grounds | Content of the Comparison | Assumptions and Discriminating Test | Status and Scope of Inference |
| --- | --- | --- | --- |
| **1. Execution and support contours.** THM, §39.6; ATD, §1.2 | THM examines the retention of complex work in relation to the budget and support system. ATD distinguishes the execution contour of the cognitive system from the support contour of the system of cognition. The relationship allows the same activity to be described through actual execution and the conditions for reproducing it. | The process boundary, carriers of the working model, and functions of the means used are established. The analysis checks where construction, verification, retention, and recovery occur; one participant or tool may contribute to both contours. | **Correspondence of functions.** The contours differ in their analytical role. This relationship does not imply a division of THM and ATD into individual and collective models; both allow distributed organization. |
| **2. Working horizon and effective capacity.** THM, §10.4; ATD, §6.5 | The working horizon `H_work` characterizes the task model actually retained and verified. Effective capacity `K_effective` characterizes the available resource state of the system of cognition. Conditions supporting the work connect these quantities while preserving the distinction between their objects. | Specified tasks, time windows, and support modes are compared. The working horizon is established through reconstruction, verification, and transfer, while capacity is assessed within a specified system boundary. Changes in load, participant composition, and function distribution are considered separately. | **Distinction between definitions; hypothesis of contextual dependence.** There is no universal conversion function. Neither successful performance of an individual task nor an estimate of total capacity determines the other quantity by itself. |
| **3. cg-flow ownership, decision ownership, and human agency.** THM, §29; ATD, §6.10 | cg-flow ownership in THM concerns retention of the frame, integration of subcycles, verification, and continuation of work. Full decision ownership in ATD covers coherence of the decision cycle. Human agency additionally includes intention and the possibility of choice and redirection of action. | For specific roles, the analysis establishes who retains grounds, determines the next step, verifies, revises, and hands off the decision. Reconstruction and redirection are tested in action; nominal approval of the result is compared with actual participation. | **Comparison of functional profiles.** Ownership, human agency, authorship, and responsibility are attributed separately. One observed act may contribute to several profiles while retaining the status of one observation. External support is compatible with ownership. Local conditions and independent assessments enter shared verification through access to grounds and authority to revise. |
| **4. Actual depth and orchestration order.** THM, §8.14; ATD, §§6.7–6.8 | `N_depth_actual` describes the actual depth of execution of the selected strategy within an episode. Order `N` characterizes the coordination of interdependent decisions. Preservation of critical relationships and checks is considered one condition for sustained orchestration. | Execution depth and coordination quality are assessed separately. The budget, task version, critical dependencies, and distribution of verification are recorded. Reduced rework is compared with preservation of consistency, and trace quality with the possibility of reconstructing grounds. | **Distinction between constructs; dependence hypothesis.** A sustained reduction in depth can limit available orchestration. A single simplification, a different solution method, or transfer of verification to another role does not automatically constitute a change in order. |

The relationship numbers correspond to §3. Comparing concepts preserves separate units of analysis: function, resources, the retained model, and coordination order have their own definitions and tests.

Attribution of the overall result is especially consequential. If a person retains part of the model, an external support retains another part, and coordination is performed jointly, the assessment must preserve this distribution. The individual contribution is identified within the overall cognitive organization. Removing all means of work would create a different task; testing independence therefore concerns a specified function under an explicitly defined support configuration.

### A2.3. Transfer and the Consequences of Support

The second group connects the quality of current work to the possibility of continuation and the subsequent system state. Transfer distinguishes reproduction of a familiar result from application of a model when conditions change. Recoverability reveals access to critical functions when the usual configuration is disrupted. Systematization debt concerns accumulated discrepancies whose servicing affects subsequent episodes. Each transition requires a temporal connection among observations, rather than only comparison of outcome indicators.

**Table A2.2. Transfer, Support, Recoverability, and Accumulated Losses**

| Relationship and Documentary Grounds | Content of the Comparison | Assumptions and Discriminating Test | Status and Scope of Inference |
| --- | --- | --- | --- |
| **5. Solution transfer and valid order transfer.** THM, §8.13; ATD, §§6.8–6.9 | Transfer in THM entails reconstruction and verification of the model when the task changes. In ATD, reconstruction forms part of the broader requirements for valid order transfer: dependency coverage, internal consistency, predictability of implementation, decomposition quality, and reduced rework. | The test uses a substantively changed task in which retaining the solution method requires distinguishing constraints. Critical dependencies among decisions and the consequences of coordinating them are assessed separately. The permitted means and the part of support being tested are specified explicitly. | **Inclusion of a local test within a system-level criterion.** Successful reconstruction supports the corresponding component of `ValidTransfer`; order transfer as a whole is determined by the set of criteria. An increase in the number of successful decisions does not by itself establish a transition to a higher order. |
| **6. Net support effect and the capability trajectory.** THM, §§8.15, 14.8; ATD, §§6.11–6.12 | `Support_net` relates effective gain to the full cost of using a support in the work under consideration. ATD describes expanding and eroding loops through changes in practice, ownership, rework, and available capacity. The local effect becomes one of the grounds for analyzing the trajectory. | A series of comparable tasks covers supported execution and testing of the capability that persists under an agreed change in support. The distribution of verification, reconstruction practice, ownership, and costs are observed. Sustained improvement in capability is distinguished from stable compensation through support. | **Longitudinal mechanism hypothesis.** A positive net effect in an episode is compatible with different subsequent trajectories. Use of support does not itself indicate erosion; a decline in capability is established relative to a comparable baseline. |
| **7. Reconstruction and system recoverability.** THM, §§14.8, 17.9, 21.10; ATD, §6.12 | A local test establishes the possibility of reconstructing critical grounds and continuing work. System recoverability additionally depends on preservation of carriers, roles, backup functions, and the norm of independent participation. | Under a permissible restriction or degradation of a particular support, reconstruction, handoff to another role, and an available way of continuing are tested. Ordinary means outside the test's scope are retained. Safe stopping conditions, recovery time, and necessary costs are established. | **Extension of the testing scope.** Recovery of output and recovery of system capability are assessed separately. A single failure requires consideration of state, budget, and task complexity; prolonged recovery does not yet establish irreversibility. A change in task conditions with support preserved is distinguished from disruption of access to the support itself. |
| **8. Working-model trace and systematization debt.** THM, §§8.14, 15.4; ATD, §§5, 6.4 | An inadequate trace increases the costs of reentry, verification, and handoff. When losses recur in connected tasks, this mechanism can contribute to accumulation of `SysDebt`—the discrepancy between the maintained model of work and the requirements of reality. | The analysis traces recurring defects of one causal class, their persistence across episodes, and servicing costs within a specified system and time window. The accumulated debt state is separated from individual search, recovery, and rework costs. | **Accumulation hypothesis.** A weak record or an isolated instance of rework does not yet establish systematization debt. The inference requires a recurring mechanism and consideration of how losses are corrected. The same costs retain a single identity across different analytical descriptions. |

Testing altered support concerns a specified function and preserves the agreed ordinary means of work. Criteria for transfer, recovery, and accumulation are applied within the stated system boundary and time window.

Net support effect, the capability trajectory, and recoverability provide different perspectives on the same activity. A support can produce a sustained functional gain without changing independently available capability. Another configuration may maintain output while reconstruction practice declines. Distinguishing these cases rests on observing which functions people continue to perform, which are transferred to the external contour, and what remains available after conditions change.

In analyzing accumulated losses, system state and the costs of a particular episode are considered separately. Repeated reconstruction may result from accumulated debt, while its duration may form part of the current load. This dual description connects mechanism and observation; numerical combination of costs must avoid counting the same event twice. Coefficients relating local losses to system state are determined within a particular research formulation (ATD, §§1.4, 6.4).

### A2.4. Domain Organization and Systemic Dynamics

The third group addresses changes that become distinguishable across a series of episodes, in connected processes, or during recovery of disrupted activity. Flattening concerns the relationship between the breadth and depth of a domain model; hysteresis concerns the dependence of recovery on history; and reactivity concerns the organization of the overall flow. The system-level outcome combines these observations with functional results and preservation of human participation while accounting for the dependency structure.

**Table A2.3. Changes in the Domain Model and Systemic Consequences**

| Relationship and Documentary Grounds | Content of the Comparison | Assumptions and Discriminating Test | Status and Scope of Inference |
| --- | --- | --- | --- |
| **9. Domain network and flattening.** THM, §§10.3, 28.6; ATD, §4 | THM distinguishes recognition of objects from access to relationships, constraints, checks, and transfer. ATD describes growth in domain breadth without corresponding development of depth as flattening. Loss of previously available depth is a separate dynamic case. | Recognition breadth and reconstruction depth are assessed separately on comparable tasks. Exceptions, consequences of change, and transfer are tested. An inference of loss requires a baseline; vocabulary growth and the outward coherence of an answer are treated as separate observations. | **Correspondence between definitions; distinction between trajectories.** Uneven expansion of a domain and decline from an achieved depth require different grounds. Neither sign automatically determines the available horizon `H_avail` or orchestration order `N`. Distinctions among the grounds and applicability conditions of available approaches are preserved; the number of alternatives alone does not establish adaptive value. |
| **10. Working conditions and recovery hysteresis.** THM, §39.6; ATD, §6.12 | THM relates complex work to preservation of the budget and support. ATD adds the history of changes: prolonged substitution can alter practice, the composition of carriers, roles, and the reference norm. Restoring previous external conditions then does not ensure an immediate return of the previous capability. | Both decline and recovery of the same construct are traced across comparable tasks. Duration of substitution, residual practice, availability of carriers, and recovery resources are considered. The norm is established through reproducible requirements and actions, rather than only a formal description of the procedure. | **Trajectory-dependence hypothesis.** Asymmetry between loss and recovery requires longitudinal data. Longer recovery is not equivalent to irreversibility; the size of the time gap and recovery conditions are established for the particular system. |
| **11. Cycle capture and systemic reactivity.** THM, §27; ATD, §§6.15–6.16 | Local capture changes the frame, next step, or completion criterion without a managed transition. Systemic reactivity concerns the mode of a broader flow: framing, choice, coordination, verification, and handoff. The relationship proposes propagation of local disruptions through dependencies. | Managed switching is distinguished from capture. The analysis then establishes recurrence, the criticality of affected parts, transmission of consequences, and preservation of control functions. The possibility of compensation by the rest of the system distinguishes a local reactive fragment from capture of the overall flow. | **Propagation hypothesis.** Decision speed, stress, or a single switch does not determine systemic reactivity. Moving to an overall characterization requires evidence about flow structure and the actual loss of compensatory control. |
| **12. Local results and the system-level outcome.** THM, §§10.4, 29; ATD, §§6.14–6.16 | A verified result and its attribution provide inputs to system-level assessment. ATD distinguishes functional stabilization, ownership, and human agency. CCM connects these assessments to critical dependencies, time, recoverability, and consequences for subsequent episodes. | The method of combining observations accounts for unequal task roles, result duration, reversibility, and the distribution of delayed costs. Functional adequacy is compared with people's access to grounds and possibility of redirecting action. Alternative causes of systemic change are considered separately. | **Methodological condition for aggregation.** Average local success is insufficient to characterize the robustness of the entire system. Sustained output and preservation of human agency remain different dimensions; weights, thresholds, and causal contributions require their own justification. Initial attainment of adequacy, the duration of its maintenance, reopening of the gap, and recovery are observed separately. |

Documentary grounds specify the content of constructs and hypotheses. The empirical status of each intermodel transition is established through a separate study whose limitations are retained.

Distinguishing scale and time limits the strength of systemic interpretation. Recurrence of a local difficulty establishes a regularity at the episode level. A system-level inference additionally requires showing which consequences persist, how they propagate, and how they are compensated. An institutional inference includes the mechanism by which practice is reproduced through participant preparation, handover of roles, and operative work requirements. These transitions are shown in Figure A2.2.

**Figure A2.2. Grounds for Moving From an Episode to a System-Level Inference**

```mermaid
flowchart TD
    E["Episode observations:<br/>model, verification, trace,<br/>costs, and ownership"] --> R["Comparable series:<br/>recurrence and capability<br/>change over time"]
    R --> P["Connected processes:<br/>accumulation, propagation,<br/>and compensation of losses"]
    P --> S["System-level assessment:<br/>result, capability,<br/>human agency, and recoverability"]
    P --> N["For an institutional-effect inference:<br/>reproduction of practice through<br/>roles, training, and requirements"]
    N --> S
    C["Comparison conditions:<br/>tasks, support, load,<br/>system boundary, and time"] -.-> R
    C -.-> P
    A["Alternative causes<br/>and independent tests"] -.-> S
```

Solid arrows show transitions requiring separate grounds; dashed arrows show interpretation conditions. The norm branch is required for an institutional inference. The diagram's direction follows the construction of an explanation; detection of a problem can begin with a system-level indicator.

### A2.5. Aligning Relationships Within a Cross-Scale Explanation

The interaction of mechanisms considered in §4 entails using several relationships jointly. For example, insufficient recording of grounds concerns trace quality; its recurrence and servicing are addressed by relationship 8. Consequences for continuation of work are considered through relationship 7, while propagation to the overall flow is considered through relationship 11. Each adds its own condition: the presence of a trace, accumulation of a discrepancy, preservation of recovery functions, or a change in control. Including all links in one diagram preserves the distinctions among their grounds.

The evidential force of a cross-scale explanation is limited by the justification of the transitions needed for the particular inference. A confirmed local relationship supports the corresponding link; an uncertain transition to accumulation or propagation leaves the systemic part hypothetical. If a disrupted link is compensated by another role or support, the explanation is refined through the actual distribution of functions. A persistent discrepancy between expected and observed results calls for revision of the mechanism, indicator, or scope of applicability.

A macro-level observation can provide the initial research problem, but does not by itself identify a hidden cognitive mechanism. Changes in load, resource constraints, incentives, participant composition, and external conditions receive their own explanations. An intermodel hypothesis gains additional support when it distinguishes systems' responses while accounting for these causes and agrees with observed intermediate transitions (ATD, §6.13). Conditions for operationalization, comparison, and independent testing are considered in §§5–6 and 8.

The map preserves the two-way formulation of cross-scale analysis: environmental organization determines the conditions of an episode, while recurring ways of performing work change available traces, practice, and subsequent working conditions. Its result is a specified explanatory chain with identified carriers of functions, temporal transitions, and scope of inference. This structure makes it possible to consider current performance, the distribution of costs, and changes in the system's ability to continue work jointly.



## Appendix 3. Catalog of Mechanisms and Chains

The catalog decomposes cognitive work into 180 mechanisms and 40 chains. The Think Horizons Model (THM) describes the construction and retention of a working model, verification, external mediation, and flow dynamics. Adaptation Threshold Dynamics and Systemic Effects of Distributed Cognition (ATD) describes pressure, capacity, coordination, and changes in the state of a system. Cross-Scale Cognitive Mechanics (CCM) connects these accounts while preserving their objects and conditions of applicability.

A mechanism here is an identifiable transformation, diagnostic operation, or integrating procedure with a specified function in the system's work. This decomposition serves analysis: it does not assume that each entry corresponds to an isolated mental process or a separate neural module. A chain connects several mechanisms through dependencies, sequence, or feedback. Its composition does not establish a universal order of action.

### A3.1. Organization of the Catalog and Status of Statements

The catalog covers reconstruction, the use of support, social interaction, work with artificial intelligence (AI), distributed coordination, and systemic dynamics. Mechanisms are numbered from 1 to 180 and chains from 1 to 40. The two sequences are distinguished by the object name: “mechanism 18” and “chain 18” refer to different descriptions. Table A3.1 provides thematic navigation through the complete inventory.

**Table A3.1. Thematic Organization of the Catalog**

| Area of description | Mechanisms | Main chains | Distinctions addressed |
| --- | --- | --- | --- |
| Model construction, resources, and external support | 1–30 | 1–5 | Reconstruction, verification, priority, budget, retention, and external recording |
| Social mediation, AI, and capability development | 31–63 | 6–11 | Distribution of contributions, borrowing, internalization, and misattribution |
| Flow, distribution, and authorship | 64–99 | 12–20 | State transitions, reentry, synchronization, handoff, and open risks |
| Pressure, capacity, and orchestration | 100–137 | 21–30 | Load, debt, threshold diagnostics, and coordination of dependencies |
| Ownership, adaptation, disturbances, and recoverability | 138–180 | 31–40 | Human agency, changes in capability, cascades, recovery, and systemic outcomes |

The grouping provides a reading route. Chains use mechanisms from several areas, so thematic boundaries do not imply that the processes are independent.

The status labels in the tables indicate a statement's role in the model:

- **B — basic model statement:** a definition or explanatory distinction on which the decomposition is built.
- **L — linking statement:** a comparison of constructs or a connection between parts of an explanation, with conditions for transfer.
- **O — operational description:** a method of observation, diagnosis, attribution, or organizing a test.
- **H — working hypothesis:** a proposed dynamic transition, feedback relation, or complete contour that requires testing.

The labels distinguish the functions of statements; they do not form a linear scale of evidential support. Inclusion in the model does not give a basic statement universal empirical confirmation. An operational description specifies a procedure whose accuracy and applicability are established through research. A chain's status applies to the whole chain; individual components may be of a different type. Conditions for testing an intermodel transition are developed in Appendix 2, and the general limits of operationalization in §§5–6.

Figure A3.1 shows the relationship between levels of description. For a mechanism, the transformation and its local boundary are central; for a chain, the justification of transitions; for an integrated contour, the joint consequences, compensations, and feedback. Capability development over time is considered through the combination of these processes in the relevant environment, rather than introduced as another universal atomic mechanism.

**Figure A3.1. Mechanism, Chain, and Integrated Contour**

```mermaid
flowchart TD
    C["Task and conditions:<br/>carriers, means,<br/>budget, and time window"] --> M["Mechanism:<br/>input, transformation,<br/>output, and boundary"]
    M --> K["Chain or loop:<br/>coordination of multiple<br/>mechanisms and transitions"]
    K --> I["Integrated contour:<br/>joint consequences<br/>for the system's work"]
    E["Observations, alternatives,<br/>and applicability tests"] -.-> M
    E -.-> K
    E -.-> I
```

Solid arrows show levels of composition in the description; dashed arrows indicate that each level requires testing. Connecting mechanisms in a chain preserves the conditions of applicability and status of each transition.

### A3.2. Complete Catalog of Mechanisms

**Model construction, resources, and external support.** The first group covers reconstruction, selection, verification, and transfer, together with the conditions for retaining a model. External recording and organizational means are considered in terms of the functions they provide and the full cost they add to the work.

**Table A3.2. Model Construction, Resources, and External Support: Mechanisms 1–30**

| No. | Mechanism | Content and boundary | Status |
| --- | --- | --- | --- |
| 1 | Cognitive reconstruction of a working model | **Input:** selected signals, the task version, traces of past experience, domain schemas, expectations, and feedback. **Operation:** connecting features, grounding them in context, filling in missing relations, and assembling a testable configuration. **Output:** a working model sufficient for action, error detection, and subsequent updating.<br/><br/>Reconstruction does not recover a ready-made reality and is not equivalent to recollection. It assembles a model from incomplete material. An assembly qualifies as a working model when critical distinctions are preserved, assumptions are visible, and restructuring in response to feedback is possible. Coherent language without this basis does not establish ownership of the model. | B |
| 2 | Selection of relevant signals | Not all available input enters the working model. The system first selects some signals as relevant to the current task version. A signal's weight depends on the goal, threat, error, novelty, social evaluation, incompleteness, and competition among open cycles.<br/><br/>The mechanism functions when the selection criterion can be reconstructed and revised as the task changes. Its failure creates two symmetrical risks: a causally important weak signal fails to enter the model, or a salient signal captures reconstruction without a sufficient connection to the task. | B |
| 3 | Competence-based tuning of reconstruction | Competence is not added to an already completed reconstruction. It determines in advance which objects and relations the system can perceive, which structures it can compress, and where it detects a gap.<br/><br/>The same input therefore produces different working models. A large store of information or fluency with terminology does not replace the ability to reconstruct the domain's causal and operational relations. | B |
| 4 | Stabilization and compression of the working model | Stabilization makes the assembled model accessible again. The system identifies a stable structure and compresses it into a schema, chunk, frame, or external trace. This reduces the cost of retention and reentry.<br/><br/>Compression remains functional only if it is reversible: the abbreviated form must allow critical dependencies and constraints to be reconstructed. If the surface becomes simpler while the causal structure is lost, the mechanism creates false stability. | B |
| 5 | Prediction and discrepancy detection | The working model organizes expectations: which features should appear, which consequences are likely, and what will count as a mismatch. Feedback becomes cognitively useful when the system compares it with an expectation specified beforehand or at least in a reconstructible form.<br/><br/>An error signal does not prescribe immediate rejection of the entire model. It locates where a model defect, an incorrect criterion, measurement noise, and a change in the task itself need to be distinguished. | B |
| 6 | Updating the working model in response to error | Updating requires retaining the initial model long enough to understand which part failed the test. The system then changes the affected relations and reintegrates them into the working configuration.<br/><br/>Two failures appear opposite but equally undermine learning: ignoring an error preserves the previous model, while a complete reset without localization destroys continuity and forces a fresh start without accumulating a basis. | B |
| 7 | Substantive verification of the working model | Verification differs from rereading a coherent answer. It creates a situation in which a substantial part of the model can be refuted through action, a test, a counterexample, observation, an independent calculation, or qualified review.<br/><br/>Working sufficiency requires both retaining the model and conducting a test capable of changing the decision. Formal agreement or a match with expectations without an independent criterion does not establish this. | B |
| 8 | Transfer of a solution method | Transfer tests whether the structure of a solution survives beyond the initial prompt and familiar surface. The system must recognize invariant relations, reconstruct the model, and adapt the strategy to changed conditions.<br/><br/>Mechanical repetition of a template or solving a nearly identical example does not establish transfer. Transfer also has a boundary: the ability to apply a principle includes the ability to recognize situations in which it no longer applies. | B |
| 9 | Active retention of working coherence | Retention is an active operation that maintains coherence. The system restores access to the elements, relations, criteria, and intermediate conclusions needed for the next step.<br/><br/>Working retention is evident in the preservation of structure after a delay and the ability to continue solving the task without a complete reconstruction. The passive presence of information in memory or an external file does not by itself establish this. | B |
| 10 | Inhibition of competing demands | Inhibition organizes competition for a limited resource. It reduces the weight of alternative signals and tasks enough for the selected contour to retain its working model.<br/><br/>The mechanism remains controllable when deferred demands do not disappear without a trace and can be restored after conditions change. Excessive inhibition creates tunnel vision; insufficient inhibition permits continual initiative capture. | B |
| 11 | Switching and suspension of the working model | Switching changes the configuration of work. Safe suspension requires preserving the task version, decision point, active constraints, and next verification step.<br/><br/>Without this trace, switching turns future reentry into another reconstruction. The more complex the model, the greater the loss from an unrecorded interruption. | B |
| 12 | Context recovery after an interruption | Returning to a task requires recovering the working configuration, rather than merely recalling the topic. The system checks the trace against the current task version, restores criteria and constraints, and relocates the decision point.<br/><br/>Recovery quality depends on preservation of the basis and the model's currency. Rapid return to an outdated or impoverished configuration remains a failure. | B |
| 13 | Formation of actual priority | Priority is expressed in the actual allocation of control. It indicates which task/activity contour is granted the right to determine the next step, rather than which task the human cognitive agent calls important.<br/><br/>Priority formation accounts for significance, entry cost, incompleteness, expected value, and the possibility of action. A declaration without subsequent mobilization remains an external assessment. | B |
| 14 | Mobilization of cognitive resources | Mobilization makes priority operational. The system allocates attention, working memory, and executive control to the selected task and accepts the current cost of effort.<br/><br/>High arousal or anxious fixation can mimic mobilization. Its functional indicator is that the resource supports the model, criteria, and verifiable progress. | B |
| 15 | Sustained maintenance of priority | Sustained priority maintains a task through a series of operations and episodes. It regularly restores orientation to the task and protects the goal from competitors.<br/><br/>Informational dominant describes a mode of resource organization. It may support deep work or fixate an anxious or outdated contour. Model quality is tested by separate mechanisms. | B |
| 16 | Calibration of the M-budget and permissible strategy depth | The M-budget filters strategies by their current feasibility. It accounts for time, retention, verification, switching, risk, and permissible depth.<br/><br/>A constrained budget may force the human cognitive agent to use a shorter strategy while the potential horizon remains intact. A decrease in `N_depth_actual` therefore describes an execution mode and requires a separate test of capability stability. Revising the parent framing also consumes budget: search, verification, learning, coordination, and implementation while preserving critical functions must be included. | B |
| 17 | Formation of a horizon cost profile | Horizon cost is a profile, not a single number. It includes entry, retention, switching, verification, updating, transfer, social coordination, and reentry into work across multiple episodes.<br/><br/>The profile is needed to locate a bottleneck. The same task may be accessible in complexity yet infeasible because of the high cost of reentry, verification, or social coordination. | B |
| 18 | Operational realization of the working horizon `H_work` | The working horizon emerges as an execution configuration. Recognizing it requires retention of relations, substantive verification, reentry after interruption, transfer, and differentiation of external contributions.<br/><br/>`H_work` is not a separate resource and is not permanently assigned to the human cognitive agent. It is recorded for a particular task, state, environment, and support configuration. Peak access and an externally coherent result require separate labeling. | B |
| 19 | Deficit diagnosis and selection of external support | A deficit is described through a specific gap: cost, retention, access to a competence pattern, the M-budget, verification, or transfer. Support selection begins after the gap has been located. An available or popular tool is not yet suitable support.<br/><br/>The mechanism produces a support hypothesis with an expected benefit, full cost of use, an owner of verification, and a condition for removing or replacing the support. | B |
| 20 | Calculation of the net support effect | `Support_net` records the local balance of benefit and cost. Cost includes time spent using the support, adaptation to its pattern, verification, switching, error correction, and possible dependence.<br/><br/>A positive `Support_net` characterizes a net benefit in the given episode under a declared boundary and with full costs included. Working admissibility additionally requires a sufficient budget, substantive verification, conditions for transfer, and correct attribution of ownership. It does not establish expansion of the person's own horizon, growth in `K_effective`, or preservation of decision ownership. | B |
| 21 | Offloaded retention in external memory | A record, document, archive, or digital repository retains material outside active working coherence. This reduces the load on `U` and supports reentry.<br/><br/>Understanding emerges only after relations have been reconstructed and tested. The presence of a stored fragment establishes that material is available, not that a working model of one's own exists. | B |
| 22 | Addressing, access memory, and source anchoring | Access memory stores a route to content; source anchoring adds provenance, context, and currency. The mechanism is particularly important in large external repositories, where retrieval may create an illusion of stable knowledge.<br/><br/>An anchor allows the basis to be checked again. Source status and the truth of a claim are assessed separately. | B |
| 23 | External systematization through a structural artifact | A diagram, map, table, or formula externalizes model relations in an artifact. A functional artifact facilitates composition, decomposition, and recovery while keeping gaps and uncertainty visible.<br/><br/>Excessive formal structure can increase `T_use`, constrain the M-budget, and conceal lost distinctions. The artifact is therefore assessed by model recoverability and net effect, rather than visual orderliness. | B |
| 24 | Offloading deferred intentions and temporal regulation | A timer, calendar trigger, notification, or scheduled reminder externalizes retention of a deferred intention. Functional support restores not only a signal but also the task context, continuation point, and opportunity to reassess priority.<br/><br/>Excessive notifications create competing demands, false urgency, and higher recovery costs. | B |
| 25 | Environmental modulation through interfaces and tools | An interface forms part of the work environment: it makes actions visible or hidden, changes path length, and provides feedback and protective constraints. Automation can reduce an operation's cost while increasing the cost of understanding a hidden state. Assessment covers action, error, feedback, recovery, and the ability to continue working with access to the critical model. | B |
| 26 | External specification of action order | A rule specifies a condition, a protocol a sequence, and a checklist mandatory points. These forms reduce the need to reconstruct the order of action each time and make deviations observable.<br/><br/>A procedure remains an external order. It does not replace the working model and must have a mode of revision when the task version changes. | B |
| 27 | External recording of verification criteria | Verification support stores acceptance criteria, negative conditions, and mandatory tests alongside the result. A failed test must change the model, decision, or plan for the next action.<br/><br/>Formal completion of a checklist without interpreting the result is a procedural failure, not substantive verification. | B |
| 28 | Formalization of a decision checkpoint | A checkpoint makes a transition explicit: it shows options, criteria, constraints, the owner, and permissible outcomes—continue, repeat, stop, or escalate.<br/><br/>A formal checkpoint does not own a decision. Ownership is determined by who retains the critical model, can change the framing, and bears responsibility for the consequences. | B |
| 29 | Preservation of state and context in the workflow | A process trace preserves not only status but also the task version, critical grounds, decisions made, open uncertainties, and the owner of the next step. This provides a basis for reentry and handoff between cognitive nodes.<br/><br/>Handoff success is tested by the recipient's ability to reconstruct the working model and continue verifiable action. | B |
| 30 | Standardization and template compression | A standard or template compresses the recurring part of a structure, freeing resources for domain variability. A functional form explicitly shows where adaptation, verification, and recording of exceptions are required.<br/><br/>If the form substitutes for analysis or hides how the current task differs, local savings create error and systematization debt. | B |

Numbers 1–180 are the continuous mechanism numbers within the appendix. B, L, O, and H indicate the statement types defined at the beginning of the appendix; they are not a scale of empirical support.

**Social mediation, AI, and capability development.** The next group describes the origins of external coherence, the distribution of initiative, and the conditions for making a model one's own. Supported performance, stable compensation, and development of independently accessible capability are distinguished through reconstruction, verification, and transfer across a series of tasks.

**Table A3.3. Social Mediation, AI, and Capability Development: Mechanisms 31–63**

| No. | Mechanism | Content and boundary | Status |
| --- | --- | --- | --- |
| 31 | Coupling with another person's model | Another person can retain their own causal model, notice distinctions, and change strategy. Social support therefore redistributes not only memory or action order but working coherence itself. A functional result requires an explicit map of what the human cognitive agent retained, what the external participant contributed, what the shared artifact stabilized, and what the agent can reconstruct after the interaction. | B |
| 32 | Mentoring calibration of step size and depth | A mentoring intervention should be minimally sufficient. Its function is to preserve the human cognitive agent's cycle and make the next independent move possible. If the mentor regularly supplies the causal core, support remains external execution even when performance is high. | B |
| 33 | Introduction of an expert model with a limited scope | An expert judgment enters the work as an external domain model. Its force depends on competence, a trace of its grounds, and applicability to the current task version. The responsible contour must be able to see its limits and request independent verification or escalation. | B |
| 34 | Decomposition and integration of distributed cognitive labor | Division of labor increases the aggregate coherence available but creates an integration cost. The critical mechanism lies in reconstructing dependencies between parts, rather than in the parallel production of locally correct results. | B |
| 35 | Maintenance of a collective model by a community of practice | Collective memory exists only while its patterns can be reconstructed, tested, and updated. An archive without provenance and a revision mechanism remains a repository rather than an active model of the community. | B |
| 36 | Trust calibration and weighting of external contributions | The weight assigned to an external contribution should vary with its source, claim type, trace quality, and cost of error. Trust reduces the cost of repeated verification but neither removes it nor turns a source into a universal authority. | B |
| 37 | Rank- and status-based modulation of an external model | Rank and status affect the M-contour and verification budget. They may make another person's model effectively mandatory or, conversely, provoke defensive rejection of a useful signal. Status asymmetry must therefore be recorded as a modifier, rather than a property of the content. | B |
| 38 | Social disagreement and resolution of conflicting interpretations | Disagreement becomes useful when it moves from a contest of positions to comparison of task versions, assumptions, and verification criteria. Residual uncertainty must remain in the decision trace if the available test does not resolve the conflict. | B |
| 39 | Activation of a borrowed higher-order model | An external model may enable work requiring greater coherence than the human cognitive agent can retain independently. This is a functional form of support for the system, but the critical model remains borrowed until independent reconstruction, verification, and transfer have been established. | B |
| 40 | Localization of the critical external model and attribution of ownership | Model ownership is diagnosed by locating the critical framing, causal strategy, verification, and next step. Formal responsibility and participation in the final editing do not replace this diagnosis. | B |
| 41 | Controlled cognitive delegation | Delegation functions when boundaries, acceptance criteria, stop conditions, and context return are defined before execution. It may be a rational way to organize labor while the delegated model retains its external status. | B |
| 42 | Generative expansion of candidates by an AI system | AI reduces the cost of a first move and rapidly expands the candidate space. At the same time, it shifts the deficit from generation to selection, reconstruction of provenance, and verification of critical components. | B |
| 43 | External recording of the task frame through an AI prompt | A prompt records an intention in an accessible external form, but AI fills in omissions. The working task version therefore emerges after the initial intention has been compared with the model's interpretation and changes to the framing have been explicitly accepted or rejected. | B |
| 44 | Distribution of initiative in dialogue with AI | In dialogue, cg-flow ownership may pass to AI unnoticed: the human cognitive agent begins merely selecting from proposed branches. The functional boundary is preserved when the agent can retain the criterion, stop the branching, and independently determine the next step. | B |
| 45 | Risk-based allocation of the verification budget for AI output | Verification-flow inversion occurs when inexpensive facts are checked in detail while the complex causal core is accepted because of its fluency. A risk-based `Verify_budget` is directed first to the framing, high-risk conclusions, and hidden transformations. | B |
| 46 | AI-contribution trace and attribution of cognitive authorship | The uniform surface of a final text conceals differences in provenance. The trace must reconstruct who set the frame, who contributed the critical relation, who verified it, and who made the decision; this allows participation, authorship, and responsibility to be attributed separately. | B |
| 47 | Classification of the AI mode: augmentation, delegation, or substitution | The name of a tool or the presence of a human in the loop does not by itself determine the architecture of ownership. Classification rests on the actual distribution of framing, initiative, the critical model, verification, and transfer. Functional external ownership of orchestration implemented by an AI system does not imply expansion of a human horizon or attribute human agency to AI. | B |
| 48 | Distinguishing the operational utility of support from its developmental effect | A positive `Support_net` characterizes a net benefit in the given episode under a declared boundary and with full costs included. Working admissibility additionally requires a sufficient budget, substantive verification, conditions for transfer, and correct attribution of ownership. A developmental effect requires a separate signal: in subsequent tasks, the human cognitive agent reconstructs more of the basis, verifies more deeply, transfers more reliably, and uses a smaller share of the external model. | B |
| 49 | Formation of a trace update from a supported episode | What enters the internal trace is not a ready-made answer but a reconstructible structure of action: distinctions, operators, error criteria, and stop conditions. Recording a result without provenance and verification supports access but does not establish an update to one's own model. | B |
| 50 | Internalization of reconstructible distinctions and operators | Internalization is established by the ability to reconstruct the basis, handle an exception, and change strategy without the previous amount of external coherence. Familiarity with a term or reproduction of a formulation leaves the critical model external. | B |
| 51 | Gradual withdrawal of support and counterfactual testing of dependence | Support withdrawal is diagnostic and formative only when task complexity is preserved and support can be restored. Reducing demands along with support creates a false signal of independence. | B |
| 52 | Confirmation of a forming horizon across a series of tasks | A forming horizon acquires working status only across a series of tasks. Confirmation requires preservation of strategy depth, substantive verification, and transfer as the external model is reduced, with correct attribution of ownership. | B |
| 53 | Distinguishing scaffolding from stable compensatory support | Stable compensation may be an effective and valid working mode. Scaffolding is distinguished by a directed reduction in dependence and growth in independent reconstruction; the size of the current benefit does not determine this classification. | B |
| 54 | Construction of a domain network through varied cases and exceptions | A domain network grows through distinguishable relations and limits of applicability. Identical examples increase familiarity but add little to the model; exceptions and transfer errors create stronger distinctions and relations within the domain model. | B |
| 55 | Diagnosis of a transitional domain horizon | A transitional domain horizon records accessible general operators while domain content remains incomplete. The limitation is localized in the objects, norms, exceptions, and criteria of the new field and is not automatically extended to the general horizon. | B |
| 56 | Calibration of structural distance in near and far transfer | Structural distance is determined by relations, constraints, and criteria, rather than similarity of words or objects. Far transfer requires explicit reconstruction of correspondences and a larger verification budget. | B |
| 57 | Stabilization of a working domain horizon | A working domain horizon is established through independent work on varied tasks. Remaining external expertise is permissible when its boundaries, function, and responsibility are explicitly stated. | B |
| 58 | Detection of local false clarity | False clarity is a local calibration signal, not a diagnosis of a stable horizon. It arises when the experience of coherence outpaces reconstruction of the basis, verification, and transfer. | B |
| 59 | Localization of the origins of coherence under the risk of a false horizon | Diagnosis of a false horizon begins with the origins of coherence. The final artifact may function while the critical frame or strategy remains external; this mode requires correct attribution, rather than devaluation of the result. | B |
| 60 | Substitution of availability, fluency, and an explanatory surface for the model | Fluency reduces the subjective cost of acceptance and may displace verification of the basis. The mechanism existed before AI in diagrams, procedures, authorities, and ready-made explanations; AI increases the scale and speed of the available surface. | B |
| 61 | General-semantic substitution and a non-internalized external fragment | Substitution creates a coherent surface with reduced predictive depth. A non-internalized fragment may appear complex and precise but remains external until the human cognitive agent reconstructs its relations and constraints. | B |
| 62 | Stabilization of a false horizon through reinforcement and defensive closure | A false horizon becomes stable when the system rewards a result or route without checking the model's provenance. The cost of admitting error and status pressure reinforce defensive closure and make reconstruction less likely. | B |
| 63 | Disruption of a false horizon through reconstruction, verification, and transfer | Correction requires changing the architecture of verification and reinforcement. Another correct explanation may strengthen the external route; disruption occurs when the human cognitive agent reconstructs the basis, changes the model in response to an exception, and transfers it with correct attribution. | B |

External participation is described through actual functions. The usefulness of a result, mastery of a model, cognitive authorship, and human agency are assessed separately.

**Flow, distribution, and authorship.** The mechanisms in this group describe changes in the state of work, return from subtasks, synchronization, and handoff. The shared model is preserved through access to critical relations, while individual contributions are identified within the distributed organization.

**Table A3.4. Flow, Distribution, and Authorship: Mechanisms 64–99**

| No. | Mechanism | Content and boundary | Status |
| --- | --- | --- | --- |
| 64 | Actualization of the cognition-flow state | Flow begins neither at a scheduled time nor when a file is opened. The task state, model, unresolved remainder, and next move must be reconstructed. | B |
| 65 | Focalization of the basic cognitive cycle | The basic cycle is bounded by the current move and ends with a change in the accessible state: an update, subtask, trace, stop, completion, or handoff. | B |
| 66 | Control monitoring of the cognitive cycle | The control role is a function of the current configuration. It may move between cycles and requires its own execution budget. | B |
| 67 | Opening a child cognitive cycle | A child cycle receives a local question, but its meaning is preserved only in relation to the parent task version and return criterion. | B |
| 68 | Returning a result to the parent working model | Return is complete when the parent model has changed or explicitly rejected the result. Sending a file or answer does not by itself constitute return. | B |
| 69 | Preserving continuity in a cascade of cycles | A cascade is a temporal structure of execution. It is not equivalent to a domain network, and the number of open branches does not establish a high horizon. | B |
| 70 | Registration and classification of a competing cycle | Task versions and unresolved remainders compete, rather than independent agents. An input must be assigned a mode before it begins determining the next step. | B |
| 71 | Controlled priority reassignment | Managed switching changes the active task without losing continuity. It requires a decision and a sufficient trace, rather than merely a shift of attention. | B |
| 72 | Initiative capture by a competing cycle | Capture is defined by a change in the organizing function, rather than by emotional intensity or the origin of a signal. | B |
| 73 | Formation of a deferred cycle trace | A deferral trace reduces the cost of background monitoring only when it preserves the model, remainder, and return condition, rather than just a task name. | B |
| 74 | Working completion of a cognitive cycle | Working completion releases priority resources only within a locally defined scope. It may leave subsequent tasks and open risks. | B |
| 75 | Adaptive reservation of priority | Reservation may be functional. It differs from leakage through an explicit reason, proportionality to risk, a trigger, and a release condition. | B |
| 76 | Background integration without an immediate-action requirement | Background integration may improve a future model, but its result remains a candidate until it returns to an active cycle and is tested. | B |
| 77 | Background cognitive resource leak | Background leakage is the functional cost of an unspecified demand. It does not imply continuous conscious thought. | B |
| 78 | Active competition and stress calibration of the M-budget | Calibration describes the current feasibility of a strategy. It does not automatically change the available horizon or turn stress mobilization into a stable capability. | B |
| 79 | Stabilization of the temporal regime of cognition flow | A supportive mode creates conditions in which already accessible complexity can be expressed. It does not create a horizon or transfer model ownership to the human cognitive agent. | B |
| 80 | A working stopping point and low-cost reentry | A working stopping point follows the state of the cycle, rather than the calendar. When time is insufficient, a trace must be formed; otherwise, a pause becomes a rupture. | B |
| 81 | Distribution of working-model components across carriers | Distribution supports flow only when critical parts of the model remain reconstructible and connected to the shared task. Merely placing material among people and files does not create a shared model. | B |
| 82 | Distribution of local operations with a return contract | A local operation may be performed separately but remains part of the shared flow only if it returns to the parent model. | B |
| 83 | Distribution of control and verification roles | Distributed control preserves integrity when the verifying contour can change a decision, rather than merely confirm procedural completion. | B |
| 84 | Assembly of a shared working-model state | A shared state does not mean identical content in every participant's memory. Alignment of critical relations, open questions, and the next transition is sufficient. | B |
| 85 | Synchronization of distributed cognition flow | Synchronization is complete when local changes have been assigned a status relative to the shared model. Exchanging messages without updating the flow state remains communication. | B |
| 86 | Detection of synchronization drift and fragmentation | Differences between participants can be productive. Fragmentation begins where local moves cease to return to a single parent model. | B |
| 87 | Calibration of synchronization cost | Distribution expands the available material only while synchronization cost does not begin to consume substantive work. | B |
| 88 | Formation of a context-handoff package | Context handoff preserves not only the result obtained but also the cycle state needed for continuation and a new decision. | B |
| 89 | Verification of handoff-package completeness | Context-handoff quality is determined by the recoverability of the critical model. Delivery of a package and acknowledgment of receipt record only part of the process; sufficiency is established by the ability to continue substantive work. | B |
| 90 | Transfer of ownership of the next step | Ownership of the next step is an operational relation. It does not establish authorship of the previous result or replace access to the working model. | B |
| 91 | Recovery of flow during handoff to another carrier | Handoff ends with recovery of flow by the new carrier or explicit escalation of an inability to continue, rather than with sending the package. | B |
| 92 | Maintaining a center of decision with access to the critical model | A center of decision need not perform local operations, but it must have access to the critical model and open risks. | B |
| 93 | Integration of local results into a decision | Integration changes the shared model. Simply accumulating local results leaves the flow fragmented. | B |
| 94 | Assignment of responsibility for an open risk | An open risk persists after local completion. Responsibility entails a duty to return the risk to the active flow when conditions change. | B |
| 95 | Reactivation of an open risk when conditions change | A risk counts as reactivated when it changes the task state and initiates a review of the decision, rather than merely producing a notification. | B |
| 96 | Recording the provenance of contributions and model ownership | Attribution preserves the different relations surrounding a result. A fragment's source and the performer of an operation do not automatically become owners of the assembly. | B |
| 97 | Construction of a chain of cognitive authorship | An authorship chain includes the carriers of critical levels, rather than every participant and support. It shows how the levels connect in the final assembly. | B |
| 98 | Verification of cognitive authorship of a produced artifact | Cognitive authorship is established by ownership of the semantic assembly. A coherent explanation forms part of the test but does not replace reconstruction, correction, and transfer. | B |
| 99 | Detection of blurred cognitive authorship | Blurred authorship concerns ownership of the produced assembly and differs from legal plagiarism and a false horizon, although it may occur together with them. | B |

Transition, handoff, and completion are established through changes in the accessible working model. The presence of a message, document, or formal status is an observation that requires substantive interpretation.

**Pressure, capacity, and orchestration.** This group identifies the origins of load, the accumulation of debt, diagnostic scales, and criteria for coordinating interdependent decisions. Resources, effective state, working horizon, and orchestration order retain their distinct definitions.

**Table A3.5. Pressure, Capacity, and Orchestration: Mechanisms 100–137**

| No. | Mechanism | Content and boundary | Status |
| --- | --- | --- | --- |
| 100 | Competition between substantive and adaptation work for a shared resource | Substantive work and system restructuring use a shared resource. Stable output may be maintained by continually postponing adaptation, creating a future remainder. | B |
| 101 | Formation of the digital workflow DigitalFlow | `DigitalFlow` describes the origin and volume of the flow. Pressure arises through active interconnection, updating, coordination, verification, and consequences for the work. | O |
| 102 | Transformation of active flow into baseline pressure CDI_base | Baseline pressure is a working composition of active channels. Exact weights and even the channel inventory require a domain adapter. | L |
| 103 | Distinguishing average and high-load contours | The average and the heavy tail are two diagnostic contours of the same system. High load may be concentrated in a small share of nodes. | L |
| 104 | Formation of a remainder of unstructured changes | An unstructured remainder arises from the gap between a change and its stable recording. Change itself is not yet debt. | B |
| 105 | Transformation of handoff, reconstruction, and rework losses into debt | `SysDebt` manifests as repeated payment for the same gap. An observed failure must be linked to missing, outdated, or contradictory structure. | L |
| 106 | Updating the stock of SysDebt | The debt formula specifies a map of flows. It is not a ready-made universal additive metric. | B |
| 107 | Debt reduction through effective systematization | Systematization counts as effective when it reduces future recurring cost, rather than by the volume of documents produced. | L |
| 108 | Amplification of effective pressure through SysDebt | Pressure includes the activated portion of debt encountered by the system in particular work. The full historical stock need not manifest simultaneously. | L |
| 109 | Reduction of effective capacity through SysDebt | Debt acts through two mechanistic channels: it raises the current cost of work and occupies available capacity. Their numerical implementation requires control of overlaps. | L |
| 110 | Formation of the coordination tax | The coordination tax includes the recurring cost of maintaining coherence. Useful integration is retained, while excessive repetition is identified separately. | L |
| 111 | Formation of verification cost | Machine generation may reduce production cost while increasing the cost of selection, verification, correction, and integration. | L |
| 112 | Two-channel effects of external dependence | The external-dependence profile describes its intensity and specific constraints: failure risk, difficulty switching external providers, model unrecoverability, and concentration of critical functions. Effects on work cost and available capacity differ; numerical assessment requires an explicit scale and control of channel overlaps. | L |
| 113 | Orchestration compression of recurring cost | Orchestration compression connects the coordination of decisions with reductions in recurring costs and effective pressure. Conditions for orchestration and valid transfer are developed in mechanisms 123–137. A reduction in recurring cost is established for comparable tasks while accounting for cost transfers between roles. | H |
| 114 | Synthesis of effective pressure CDI_effective | The notation `CDI_effective` refers to latent effective pressure. Observable channels support its estimation under specified scales and comparison conditions; a constructed index remains an operational representation rather than a direct measurement of the construct. | H |
| 115 | Realization of effective capacity `K_effective` | Ownership and human agency exert their effects through preservation of practice, independent reconstruction, redirection, and recoverability. No normative capacity premium is introduced. | H |
| 116 | Assignment of channels and control of double counting | One mechanism may have several consequences. A numerical model must account for their dependence and prevent mechanical multiplication of a single observation. | O |
| 117 | Normalization of demand and capacity on a common diagnostic scale | Normalization creates a comparable diagnostic interface. It neither makes heterogeneous constructs identical nor turns a heuristic scale into a validated universal index. | O |
| 118 | Calculation of relative proximity to the adaptation threshold rho_ATD | `rho_ATD` indicates the relative proximity of demand to total capacity. It belongs to resource diagnostics and does not replace effective difference dynamics. | O |
| 119 | Calculation of the effective gap Gap_effective | `Gap_effective` describes the functional gap in the effective layer. Closing the gap indicates the sufficiency of the current configuration but does not establish the origin of capacity, human agency, or the regime's durability. | O |
| 120 | Classification of the resource position within the threshold gradient | The threshold gradient is a region of changing risk and work cost. A value near one requires temporal and domain-specific interpretation, rather than an automatic declaration of failure. | O |
| 121 | Classification of the effective-gap state | A functionally closed gap may rest on the system's own capacity, valid support, or fragile external compensation. The mechanism does not conflate these architectures. | O |
| 122 | Reconciliation of the two forms of threshold diagnostics | A discrepancy between the diagnostics is a substantive signal. For example, resource strain may coexist with functional closure provided by an external contour; this calls for analysis of dependence, ownership, and recoverability. | O |
| 123 | Delineation of a connected decision episode | Order `N` is assessed within a connected episode. A calendar period, project, or communication channel does not by itself define a unit of orchestration. | O |
| 124 | Identification of a decision flow of order N−1 | Increasing the number of tasks or operations at the current order increases flow volume but does not automatically create the next orchestration order. | O |
| 125 | Construction of a decision-dependency map | A dependency map describes the structure of coordination. Textual coherence and the number of references are not sufficient indicators of systemic dependence. | O |
| 126 | Identification of critical dependencies | Criticality is determined by contribution to integrity and consequences, rather than frequency of mention or a participant's status. | O |
| 127 | Calculation of critical-dependency coverage | Coverage is one criterion of order. High coverage without coherence, decomposition, and reconstruction does not establish the transfer `N → N+1`. | O |
| 128 | Assembly of an orchestration model of order N | A model of order `N` emerges through coordination of dependencies among `N−1` decisions. Simply adding decisions of the current order preserves that order. | O |
| 129 | Verification of the internal coherence of model N | Coherence means compatibility among decisions and constraints within the model. It does not establish the model's truth and requires separate testing of implementation. | O |
| 130 | Recording implementation predictions | Predictability tests the model's operational force. It is expressed through ranges and revision conditions, rather than a promise of error-free implementation. | O |
| 131 | Decomposition of model N into an executable N−1 flow | Decomposition preserves the model in interfaces and return rules. A task list without dependencies and verification criteria does not establish decomposition quality. | O |
| 132 | Tracing local decisions to model N | Traceability makes decomposition testable and allows changes to return to the shared model. A large number of references without dependency semantics does not perform this function. | O |
| 133 | Execution of the decomposed flow and collection of feedback | Executability is a necessary criterion. Continual undocumented assistance from the original owner indicates that the model has not been fully decomposed. | O |
| 134 | Assessment of rework reduction | Rework reduction tests whether the model has reduced coordination cost. Local acceleration that transfers defects to subsequent parts of the work does not establish this effect. | O |
| 135 | Testing transfer to a changed task | Transfer requires a structural change in the task. Repetition of the initial template or a reworded case demonstrates reproduction of form, rather than valid order transfer. | O |
| 136 | Testing independent reconstruction of the model | Independent reconstruction distinguishes mastery of an orchestration model from an externally coherent result. The test concerns the ability to reconstruct grounds and change the model, rather than repeat a conclusion. | O |
| 137 | Classification of valid order transfer | `ValidTransfer` is a criterion-based latent function. No single, spuriously precise `N-score` is introduced: failure on a critical dimension remains visible and requires separate interpretation. | O |

Resource and effective diagnostics retain distinct constructs. Indicators, normalization, and channel inventories require specified scales, time windows, and control of overlaps.

**Ownership, adaptation, disturbances, and recoverability.** The final group connects the distribution of functions with changes in practice, responses to disrupted conditions, and the ability to continue working. Test descriptions specify the scope of inference: functional results, capability recovery, and preservation of human agency are assessed separately.

**Table A3.6. Ownership, Adaptation, Disturbances, and Recoverability: Mechanisms 138–180**

| No. | Mechanism | Content and boundary | Status |
| --- | --- | --- | --- |
| 138 | Mapping the full decision cycle | The full cycle is needed as a unit of attribution. A formal process diagram does not replace the actual trace: a stage is credited to the contour that actually changed the corresponding part of the decision. | O |
| 139 | Attribution of the actual carrier of an operation | A human presence in the cycle does not establish human ownership. Attribution must show who set or changed the content and who merely executed, checked, or confirmed it. | O |
| 140 | Testing the ability to change the model substantively | Ownership is expressed in the ability to change the decision space. Choosing among externally supplied options or possessing a formal veto without an accessible model remains insufficient. | O |
| 141 | Testing independent reconstruction of the basis | Reconstruction distinguishes a mastered basis from an accessible external surface. Repeating a formulation without its dependencies, constraints, and the possibility of changing it does not establish ownership. | O |
| 142 | Assembly of a map of actual ownership of the full cycle | An ownership map need not assign one owner to the entire episode. It shows where ownership is human, shared, external, broken, or undetermined. | O |
| 143 | Classification of the architecture of orchestration ownership | The architecture of ownership is a functional classification. Functional external ownership by an AI system does not attribute human agency, moral agency, or legal personhood to AI. | O |
| 144 | Detection of ownership drift and transfer | Ownership drift may be temporary, reversible, and useful. Risk to human agency arises when external ownership becomes entrenched without transparency, reconstruction, or the possibility of regaining the critical model. | O |
| 145 | Identification of the source of intention and problem formulation | Human agency requires a human source of intention but is not reducible to it. An externally assigned task may be performed with high competence without independent goal formation. | O |
| 146 | Formation and comparison of alternatives against one's own criteria | A large number of externally generated options does not automatically increase human agency. The key indicator is the ability to create, constrain, and compare the decision space on one's own grounds. The reserve includes approaches with accessible grounds and the possibility of continued testing; their significance is established under conditions of use. | O |
| 147 | Preserving the ability to stop and redirect a trajectory | A formal ability to stop is insufficient if the person cannot see the basis of a conflict or construct an alternative move. | O |
| 148 | Taking ownership of consequences and updating one's own model | Accepting consequences includes learning, rather than only formal responsibility. If correction remains in an external contour, human capability may remain unchanged. | O |
| 149 | Assembly of a human-agency preservation profile | Human agency is the multidimensional ability of a human contour to be a source of intention, choice, redirection, and learning. It does not require the absence of external support but does require preservation of critical human functions. The functional profile includes detection of local conditions, independent verification, and authority to change the shared problem formulation. | O |
| 150 | Joint diagnosis of ownership and human agency | Functional ownership asks where the decision cycle is retained. Human agency asks whether the human ability to set direction, choose, redirect, and learn is preserved. | O |
| 151 | Activation of an expanding adaptation loop | An expanding loop begins with sustained transfer, a reduction in recurring cost, and the use of freed capacity for new practice, rather than with a good result. | H |
| 152 | Conversion of reduced rework into available capacity | Releasing resources may increase the effective capacity available to the current contour if transferred costs, new verification, and background load do not absorb the benefit. Sustained capability expansion requires a separate test of the trajectory: investment of resources in practice, transfer, systematization, and recoverability. A local benefit does not establish systemic capacity growth. | H |
| 153 | Consolidation of higher-order practice | The loop strengthens when practice becomes transferable and reduces future cost. It may raise the system's `K_effective` without automatically expanding an individual's `H_work`. | H |
| 154 | Activation of an eroding adaptation loop | An eroding loop is defined by its dynamics: substitution becomes sustained, practice and ownership decline, and dependence raises the cost of return. A single instance of external augmentation is not erosion. | H |
| 155 | Consolidation of external substitution through reduced practice | Reduced practice is an intermediate mechanism, rather than direct evidence of capability loss. A strong conclusion requires subsequent tests of reconstruction, transfer, and recoverability. | H |
| 156 | Reduction of the human contribution to `K_effective` | The human contribution to `K_effective` is a component of systemic capacity. It is not identical to individual `H_work` and cannot be inferred from the frequency of skill use alone. | H |
| 157 | Feedback between external dependence and the effective gap | Dependence may be rational and effective but becomes an amplifier of erosion when the system loses an accessible fallback way to continue, reconstruction, and the ability to redirect work. | H |
| 158 | Reconciliation of local adaptation loops | Expansive and erosive trajectories are compared across different parts of one system: practice, ownership, rework, and available capacity. A mixed profile is retained when local changes have different directions. Shock recoverability and resulting regimes are addressed in mechanisms 159–180. | O |
| 159 | Delineation of a disturbance episode | The temporal boundary of a disturbance and affected functions are identified relative to an explicitly specified initial state. Onset, peak, residual consequences, and completion are distinguished; uncertainty about timing and boundaries is retained. The result is a description of the episode and deviations suitable for subsequent testing. A change, calendar period, or major event does not by itself establish a systemic effect. | O |
| 160 | Distinguishing external impact from internal fragility | External impact and internal sensitivity are assessed separately using data on the preceding state and observed response. Dependencies, debt, verification quality, and reserves are considered, along with alternative causes of harm. Differences in the consequences of similar impacts refine the amplification hypothesis. Descriptive attribution does not replace causal identification; a fragility profile is not a failure probability. | O |
| 161 | Mapping exposure and propagation paths | The impact is compared with the current map of directed dependencies. Directly affected functions, potentially exposed functions, further propagation paths, and containment points are identified. Criticality is defined by consequences for the work, with a traceable distribution of ownership. Connectivity alone does not establish exposure, and exposure does not establish realized harm. | O |
| 162 | Assessment of reserves and fragility before a shock | Before an impact, the stock of available capacity, replaceability of carriers, trace quality, outstanding debt, and switching cost are assessed. Fallback routes, preservation of critical roles, and concentration of irreplaceable functions are tested. The result is a profile of reserves and expected quality degradation. Nominal headcount, duplicated role names, and the number of observed events do not replace these assessments. The reserve includes accessible alternative approaches; the costs of maintaining, testing, and activating them when conditions change are included. | O |
| 163 | Absorption of an impact by available reserves | Available reserves are reallocated toward critical functions; prepared roles and routes are activated, and less essential processes are temporarily restricted. Priorities, exit conditions for the temporary regime, and the decision trace are specified explicitly. Observations cover continuity of functions, reserve consumption, quality degradation, and stabilization time. Preserved output does not establish full capability recovery; additional work beyond the usual load does not by itself establish robustness. | O |
| 164 | Propagation of an impact along dependencies | Proposed transmission of a local disruption is tested against current dependencies: disrupted inputs, delay, loss of the model, and consequences of error. For each path, compensation, containment, or further propagation is recorded, together with its depth and delay. The sequence of failures is compared with shared dependencies and alternative causes. Temporal coincidence and several independent incidents do not constitute evidence of a cascade. | H |
| 165 | Amplification of consequences by debt and external dependence | The test asks whether accumulated debt and dependence on an external carrier of the critical model amplify an impact's consequences. Repeated reconstruction, searches for carriers, external verification, handoff delays, and constraints on redirection are assessed separately. Preexisting debt is distinguished from new harm; overlapping costs are counted once. Tool use is not identical to dependence, nor is all recovery work systematization debt. | H |
| 166 | Recording cascading consequences and updating the state | Consequences are linked to observation times and update the state of affected functions, available capacity, debt, and open risks. The residual gap, rework queue, unresolved dependencies, and conditions for risk reactivation are retained. Accounting excludes repeated inclusion of the same losses. Closing an incident does not establish state recovery; resuming output does not mean debt has been repaid, and a risk list does not replace a causal model. | O |
| 167 | Formation of the observable surface SDI_obs | Observed events and consequences are combined into the diagnostic surface `SDI_obs` using channels, geography, and time declared in advance. Individual contributions, channel discrepancies, and the distinction between observed and reconstructed data are retained. Analysis covers frequency, severity, recovery duration, and the density of unplanned decisions. The indicator is not a universal shock counter, an event probability, or a direct measurement of `Gap_effective` and human agency. | O |
| 168 | Diagnosis of fragmental reactivity | Areas with curtailed problem formulation and verification are identified while higher-order control is preserved. Decision stages, the range of alternatives considered, trace quality, and the possibility of substantive external revision are traced. The result is a map of local reactive areas and compensating functions. Speed alone does not establish reactivity; a local reactive regime does not imply capture of the overall flow or system failure. | O |
| 169 | Spread of reactivity to the overall flow | A series of observations establishes whether the curtailed mode spreads to critical stages of formulation, choice, coordination, verification, and handoff. Assessment covers the disappearance of independent checkpoints, available control, and persistence of the regime after peak strain. The diagnostic result describes the extent of reactivity. High activity or an emergency regime does not by itself determine it; outcome quality is assessed separately. | O |
| 170 | Containment of reactivity by a control loop | An urgent mode is assigned a permissible decision scope, constraints to preserve, a control owner, and conditions for subsequent revision. Open risks receive grounds for returning to active work; actual recovery of the model after the event is tested. This allows containment of reactivity to be assessed. A revision queue does not yet mean debt repayment, nor does formal approval mean that the control function has been performed. | O |
| 171 | Transformation of reactive decisions into weak traces and debt | The relationship between curtailed formulation and verification and subsequent reconstruction, rework, and residual debt is tested. Temporal order, the initial frequency of rework, and rules for excluding overlaps are preserved. Observations include reopened decisions, lost constraints, and deferred procedural updates. A reactive decision is not necessarily wrong; trace weakness is defined by recoverability, rather than the absence of a document. | H |
| 172 | Closure of the shock-feedback loop | A feedback hypothesis is tested: an impact is accompanied by reactive decisions, their consequences increase debt and fragility, and the changed state makes subsequent work more difficult. Pressure, available capacity, recovery cost, and open dependencies are compared; alternative loops are considered. The result is an assessment of whether feedback exists and where it might be interrupted. The loop does not specify obligatory periodicity; association does not determine a causal coefficient, and `SDI_obs` does not determine loop strength. | H |
| 173 | Designing a controlled recoverability test | A controlled change to specific support is defined: restriction, degradation, replacement, or handoff of the work. Before intervention, the initial regime, test task, duration, test owner, permissible quality degradation, and safe-stop conditions are recorded. The protocol makes the recoverability test reproducible. The test is not equivalent to a real incident, a fallback mode to full independence, or degraded support to the absence of all means of work. A separate comparison changes a substantial task condition while preserving support. It distinguishes adaptability from dependence on the means of execution. | O |
| 174 | Measuring preservation of critical functions and safe degradation | After the original support changes, preservation of critical functions, errors, rework, delays, and the possibility of a safe stop are assessed. Comparison accounts for differences in function criticality, initial quality, and cases of unsafe continuation; manual-assistance costs are recorded separately. Output continuity and volume do not replace assessment of recoverability. Controlled quality degradation describes a regime's boundary and does not mean the goal has been fully achieved. | O |
| 175 | Measuring model recovery, handoff, and return time | Under an agreed restriction of the original support, the time to sustained work, quality of reconstruction of the grounds, handoff success, and need for prompts are measured. Repeated tests allow learning and changes in dependence to be observed under comparable conditions. The result retains estimation uncertainty. Recovery time differs from incident-closure time; reconstruction differs from verbatim reproduction, and transfer differs from file delivery. | O |
| 176 | Recovery of independent carriers and roles | Lost functions of formulation, verification, redirection, and handoff are identified. Their recovery is organized through real tasks and tested in several carriers using agreed means of work. Observations cover independent completion of critical stages, handoff between roles, and availability of fallback execution. Increased headcount and formal role assignment do not establish recovery; a single irreplaceable specialist does not ensure systemic recoverability. | O |
| 177 | Recovery of a reference norm of independence | Actual expectations and permissible modes are compared with an explicitly specified reference norm of independent formulation, verification, and reconstruction. Changes in rules are accompanied by observation of recurring practice across several contexts; a historical norm is considered without assuming it was ideal. Establish whether people once learned to check independently and later lost the practice, or whether results were routinely accepted without a check from the time they first learned the work. In the former case, trace the recovery of an established practice. In the latter, trace the formation of a norm of independent checking. Recovery is assessed through operative requirements and reproducible behavior. The text of a regulation, average output, and individual improvement do not replace assessment of the shared norm. | O |
| 178 | Assessment of hysteresis and return cost | Trajectories of loss and recovery, their duration, and their costs are compared for the same capability, role, or norm. Residual dependence is tested at similar functional outcomes; uncertainty and differences in conditions are retained. The profile allows history dependence and limits of reversibility to be assessed. A lengthy return does not establish permanent loss; identical `Gap_effective` does not imply identical system states. | O |
| 179 | Final classification of functional and human-agency outcomes | The outcome is classified by effective-gap stability, ownership, human agency, recoverability, and the direction of adaptation dynamics. Over a specified horizon, insufficiency, temporary stabilization, stabilization through external ownership, adaptation preserving human agency, and capability expansion are distinguished. Mixed and uncertain cases are retained. External ownership does not automatically imply erosion, nor human ownership expansion; an outcome class is not a probability. First gap closure, duration of sufficiency, reopening, and recovery are compared with the accessibility of alternatives and the full cost of transitions. | O |
| 180 | Assembly of the systemic resultant of local outcomes | Local outcomes are combined through function criticality, dependencies, duration, reversibility, and consequence-propagation paths. Comparable units are retained in a distribution that identifies critical adverse areas, areas of capability expansion, and mixed states. Uncertain observations remain uncertain. An average and a predominant class do not describe the entire system, and a weight assigned to a scenario does not become a probability. | O |

An operational description specifies a method of distinction or testing; causal and dynamic statements retain hypothetical status and require their own data.

### A3.3. Complete Catalog of Chains and Contours

Chains preserve the inventory of participating mechanisms and describe the result of considering them jointly. In the tables, the inventory provides navigation to Tables A3.2–A3.6; the direction of action is explained in the content. The recurrence of a mechanism in several chains shows its different functional relationships. It does not imply several independent causes or observations.

**Table A3.7. Working-Model and Cognition-Flow Chains: 1–20**

| No. and chain | Constituent mechanisms | Relationship, result, and boundary | Status |
| --- | --- | --- | --- |
| **1. From external support to independent reconstruction** | 1, 7, 8 | A positive net support effect (`Support_net > 0`) indicates local utility. An expansive trajectory requires an additional result: a growing part of the task version and strategy becomes accessible to independent reconstruction, verification, transfer, and recovery after support withdrawal.<br/><br/>If dependence persists, support may remain stable compensation. Such a mode can sustain a function but cannot automatically be classified as growth in one's own capability. | L |
| **2. The M-contour: from significance to the working horizon** | 2, 13, 14, 15, 10, 9, 16, 17, 18 | The chain shows that entering focus does not yet create a working horizon. Significance must become actual priority, priority must become resource mobilization, and mobilization must become sustained retention of a testable model. The M-budget and cost profile constrain the feasibility of the entire chain. | B |
| **3. Switching and recovery contour** | 11, 12, 17, 9 | The contour makes interruption cost observable. The trace must preserve the task version, decision point, constraints, and next verification step. A weak trace turns every reentry into repeated assembly and reduces the actual accessibility of complex work. | B |
| **4. Cycle of selecting, using, and reassessing external support** | 19, 20, 7, 8, 18 | The cycle prevents an external result from being automatically credited as one's own horizon. Each support receives a local function, cost, owner of verification, and reassessment condition. | B |
| **5. Procedural and verification contour of a decision** | 26, 27, 28, 29, 30, 7 | The contour reduces navigation, verification, and handoff costs while preserving the distinction between procedural compliance and model ownership. Failures must feed back into updates to the procedure, criteria, or template. | B |
| **6. Social co-processing and model-integration contour** | 31, 36, 34, 38, 7, 8, 40 | The contour counts as functional when a collective result is accompanied by reconstructible integration, verification, and separate attribution of individual and distributed contributions. | O |
| **7. Working borrowed-horizon contour** | 19, 39, 40, 41, 20, 7, 8, 18 | A working borrowed horizon allows the system to perform a task while the critical model is retained externally. Developmental effects, stable compensation, and misattribution are distinguished through reconstruction, verification, and transfer, as developed in mechanisms 48–63. | O |
| **8. AI-mediated intellectual-work contour** | 43, 42, 44, 45, 46, 47, 40, 18 | An AI-mediated work contour counts as functional when framing changes are visible, the critical model has been verified, and participants' contributions are traceable. Responsibility and handoff conditions are defined; `H_work` is attributed to the part of the model that the relevant carrier can reconstruct and transfer. | O |
| **9. Contour of developing one's own working capability** | 20, 48, 49, 50, 51, 52, 53, 7, 8, 18 | The contour preserves two independent outcomes: the operational utility of support and change in one's own capability. Development is established only after reconstruction, verification, transfer, and a sustained reduction in external dependence. | O |
| **10. Transitional domain-horizon contour** | 54, 55, 56, 57, 39, 40, 7, 8, 18 | A transitional domain mode may combine sufficient strategy depth with an incomplete domain model. The contour builds out the domain network through cases and exceptions and retains external expertise as an explicit boundary until a series of independently performed tasks is established. | O |
| **11. Contour of the emergence, stabilization, and correction of a false horizon** | 60, 58, 59, 61, 62, 63, 40, 7, 8 | A false horizon is defined by a sustained discrepancy between the presumed model and the model actually accessible across a series of tasks. The contour permits a functional external model as a valid outcome and requires reconstruction only where attribution, verification, or transfer is distorted. | O |
| **12. Basic cognitive-cycle and state-transition contour** | 64, 65, 66, 2, 1, 5, 6, 7, 74, 80 | The basic contour ends with a distinguishable state transition, which need not solve the entire task. It preserves the connection between the local operation, the working model, and the next move. | O |
| **13. Cascade contour: opening, return, and integration of child cycles** | 67, 68, 69, 66, 7, 6 | A cascade is a temporal tree of open moves. Depth and branch count are not an independent horizon scale; preservation of the parent model and return is critical. A move to revision of the parent framing is considered when substantial conditions change or local improvements become limited; accessible alternatives and the full transition cost are included. | O |
| **14. Competition, switching, and initiative capture contour** | 70, 71, 72, 73, 10, 13, 16 | The contour distinguishes a controlled change in priority from initiative capture. A signal's source or intensity does not determine the mode without examining the change in the organizing model. | O |
| **15. Contour of inactive-cycle states and background cost** | 74, 73, 75, 76, 77, 78, 16 | Being “in the background” is not a single state. Diagnosis must identify the function and cost of a particular demand before the strategy or environment is changed. | O |
| **16. Temporal stabilization, safe stopping, and reentry contour** | 79, 80, 73, 12, 24, 29, 18 | A temporal form supports cg-flow ownership when it corresponds to the semantic length of the cycle. A schedule remains external support and does not create a horizon of one's own. | O |
| **17. Distributed cognition-flow preservation contour** | 81, 82, 83, 84, 85, 86, 87, 69 | Supportive distribution preserves the shared model and integration contour. When return and synchronization are lost, it becomes fragmentation. | O |
| **18. Context handoff and recovery of flow by a new carrier** | 88, 89, 90, 91, 73, 80 | Context handoff is completed by recovery of flow by the new carrier. Delivery of a result, file, or summary is only part of the handoff. | O |
| **19. Center-of-decision and open-risk contour** | 92, 93, 94, 95, 66, 7 | The center of decision retains control of changes to the parent model. Responsibility for open risks preserves the possibility of returning to a decision when conditions change. | O |
| **20. Cognitive-authorship provenance and verification contour** | 96, 97, 98, 99, 7, 8, 40 | Authorship concerns ownership of the semantic assembly of a result. It may be individual or distributed and is not determined by the proportion of independently created fragments. | O |

The inventory lists participating mechanisms and preserves their numbers. It does not prescribe a mandatory linear order: sequence, returns, and stop conditions are determined by the task under consideration.

Systemic-dynamics chains combine local observations with assessments of demand, capacity, ownership, and recoverability. Their use requires a system boundary, comparable units, a time window, and alternative explanations. Numerical weights and thresholds are established in the specific formulation; the catalog's inventory does not provide a ready-made universal metric.

**Table A3.8. Systemic-Dynamics and Recovery Chains: 21–40**

| No. and chain | Constituent mechanisms | Relationship, result, and boundary | Status |
| --- | --- | --- | --- |
| **21. From digital flow to effective pressure** | 101, 102, 103, 110, 111, 112, 113, 114, 116 | `DigitalFlow` specifies the origin of the flow. Active channels form `CDI_base`, after which systemic amplifiers and compression form `CDI_effective`. | O |
| **22. Accumulation and repayment of systematization debt** | 104, 105, 106, 107 | `SysDebt` is updated as a stock with distinguishable inflows and repayment. Effective systematization is established by reductions in future losses. | O |
| **23. Two-channel effects of SysDebt** | 106, 108, 109, 116 | Debt may simultaneously increase work cost and occupy capacity. These consequences are mechanistically distinct and numerically connected through an overlap map. | O |
| **24. Realization of actually available capacity** | 100, 109, 112, 113, 115, 116 | `K_effective` describes the actually available part of `K_cog`. The channel preserves the distinction from `H_work` and requires a recoverability test. | O |
| **25. Resource diagnostics of proximity to the adaptation threshold** | 117, 118, 120 | The contour asks how closely total normalized demand approaches total capacity. It does not describe actual compensation in the effective layer. | O |
| **26. The effective gap and reconciliation of the two diagnostics** | 114, 115, 118, 119, 120, 121, 122 | The contour shows how a system may have the same functional gap under different resource positions and support architectures. The joint profile is used for diagnosis, rather than causal inference. | O |
| **27. Delineation of an episode and construction of an order-N model** | 123, 124, 125, 126, 127, 128 | The contour asks whether a next-order model exists that coordinates interdependent decisions, rather than merely a large volume of work at the current order. | O |
| **28. Verification of coherence and reverse decomposition** | 129, 130, 131, 132, 133 | The contour closes the bidirectional relationship `N → N−1 → N`: the model must decompose into implementation, and implementation deviations must return to the model. | O |
| **29. Testing the stability of transfer** | 134, 135, 136 | The contour distinguishes sustained mastery of an orchestration model from local success, template repetition, and an externally supported result. | O |
| **30. Criterion-based classification of ValidTransfer** | 127, 129, 130, 131, 134, 135, 136, 137 | The contour does not create a single `N-score`. It preserves a profile of criteria and prohibits offsetting a zero on a critical dimension with the average of the others. | O |
| **31. Actual-ownership measurement and classification contour** | 138, 139, 140, 141, 142, 143, 144 | The contour distinguishes execution, verification, and confirmation from ownership. Classification rests on actual control of the critical model and the ability to change and reconstruct it. | O |
| **32. Human-agency preservation contour** | 145, 146, 147, 148, 149, 150 | The contour permits external support and shared ownership but requires preservation of human intention, choice, redirection, and learning. Ownership and human agency remain two axes. Preservation of human agency is assessed through detection of conditions, independent verification, and actual influence on revision within the distributed system. | O |
| **33. Expanding local adaptation loop** | 151, 152, 153 | The loop counts as active when freed capacity is actually invested in new practice and reduces future cost. It cannot be inferred from a single successful artifact. | O |
| **34. Eroding local adaptation loop** | 154, 155, 156, 157 | An eroding loop requires sustained feedback. Temporary delegation or rational compensation does not count as erosion without declines in practice, reconstruction, and recoverability. | O |
| **35. Joint-diagnosis contour for local adaptation loops** | 150, 153, 157, 158 | Indicators of expansive and erosive dynamics in local areas are compared while ownership and human agency are assessed separately. Their relationship is retained as a mixed profile when changes have different directions. Shock dynamics, recoverability, and final classification are developed in chains 36–40. | O |
| **36. Impact, exposure, and cascade contour** | 159, 160, 161, 162, 163, 164, 165, 166, 167 | External impact is distinguished from internal fragility; the path from exposure to state change is traced. The result includes a cascade map, observed consequences, and open risks. The episode is bounded when the impact is absorbed or propagation is contained, with explicit accounting for residual consequences. Causal transitions retain the status of a testable hypothesis. | H |
| **37. Reactive-capture and shock-feedback contour** | 168, 169, 170, 171, 172 | Local reactivity, capture of the overall flow, and the proposed return of weak decisions into debt and pressure are compared. The extent of propagation, preservation of control, and state of feedback are established. The chain is interrupted when reactivity is contained, independent control is restored, or the relevant dependency is demonstrably broken. | H |
| **38. Controlled recoverability-testing contour** | 173, 174, 175 | A controlled change in support is linked to assessment of critical functions, reconstruction, handoff, and learning. The result is a profile of recoverability, return time, and fallback-execution quality. The test ends at a safety condition, attainment of the agreed stable regime, or the end of the observation window; a hypothesis that the result transfers beyond that window requires additional grounds. | H |
| **39. Carrier and norm recovery and hysteresis-assessment contour** | 176, 177, 178 | Recovery of functional carriers and the operative norm is compared with the capability-loss trajectory. The result includes role preservation, reproducibility of the norm, and a hysteresis profile. Achievement of the declared criteria or a recovery plateau is recorded; stopping observation does not turn residual dependence into evidence of irreversibility. | H |
| **40. Final-classification and systemic-resultant contour** | 179, 180 | Local functional and human-agency outcomes are compared with critical dependencies and assembled into a systemic profile. Heterogeneity, critical areas, and uncertainty are preserved. The sufficiency of the classification is determined for an explicit system boundary; justification of a causal systemic inference remains a separate condition. First attainment of sufficiency, its maintenance, renewed disruption, and recovery are assessed separately over time, with full costs included. | H |

A chain's status applies to the whole comparison. Operational testing of one link does not automatically establish a dynamic hypothesis or transfer to another scale.

### A3.4. Joint Use and Limits of Decomposition

One process may participate in several explanatory chains. Substantive verification and transfer, for example, concern both mastery of a supported model and attribution of cognitive authorship. Preserving a trace and a working stopping point supports both subsequent reentry by the same participant and handoff to another carrier. Figure A3.2 shows this intersection using the catalog's inventory.

**Figure A3.2. Shared Participation of Mechanisms in Different Chains**

```mermaid
flowchart TD
    M["7. Substantive verification<br/>8. Transfer of a solution method"] --> C["1. From support<br/>to independent reconstruction"]
    M --> A["20. Authorship provenance<br/>and verification"]
    T["73. Deferred cycle trace<br/>80. Working stopping point"] --> H["18. Context handoff<br/>and recovery of flow"]
    T --> R["16. Temporal stabilization,<br/>stopping, and reentry"]
    C --> J["Comparison of functions<br/>within one task<br/>without double-counting observations"]
    A --> J
    H --> J
    R --> J
```

Arrows from mechanisms to chains indicate participation; their subsequent convergence indicates analytical comparison. Numbers in the upper nodes refer to mechanisms and those in the middle nodes to chains. Reuse of a mechanism preserves the identity of the observed event.

A specific analysis distinguishes the event, its function, and the method of observation. One test can clarify several characteristics of a model while remaining one observation. Numerical combinations of costs or effects account for shared causes and overlapping channels. This condition is particularly important for systematization debt, external dependence, and distributed rework.

Catalog completeness means preserving all 180 mechanisms and 40 chains of this decomposition. It neither establishes a complete account of human cognition nor prescribes using every entry in each study. The sufficiency of a selected inventory depends on whether it explains the transformation under consideration, its conditions, alternatives, and substantial consequences. Expanding or refining the catalog requires the same distinctions among the object, grounds, and evidential status.

The catalog supplements the integrated contours in §4 and the intermodel relationship map in Appendix 2. It provides a detailed inventory for reconstructing an explanation while preserving the possibility of separately testing a local mechanism, a transition between mechanisms, and a systemic inference. Detailed measurements, alternative explanations, and conditions for applied transfer are the subject of Appendix 4.


## Appendix 4. Detailed Conditions for Testing and Applied Transfer

This appendix connects the propositions of Cross-Scale Cognitive Mechanics (CCM) with observations that allow a specified mechanism, intermodel transition, and scope of inference to be assessed. The Think Horizons Model (THM) provides the basis for analyzing the working model, external support, verification, and transfer. Adaptation Threshold Dynamics and Systemic Effects of Distributed Cognition (ATD) develops resource, coordination, and adaptation dynamics. Testing them jointly requires alignment of the units of analysis and separate assessment of the links in the explanation.

Sections 5–7 set out the general conditions for evidential and applied inference. Here, those conditions are developed into an inventory of observations, temporal organization of research, methods of distinguishing alternatives, and domain constraints. The tables and diagram specify research designs; the results of their future use depend on data quality and the conditions of the particular work.

### A4.1. The Testable Claim and Unit of Observation

A testable claim specifies a change, a proposed intermediate process, and an expected consequence. For example, preserving critical grounds should facilitate reconstruction of the model by the recipient and reduce a specified class of subsequent corrections. In this formulation, the availability of a record, reconstruction of constraints, and corrections belong to different links. If only faster retrieval is observed, the supported relationship is narrower: that between information availability and access time.

The unit of observation is a work episode with a specified task version. Relevant features include the model's carrier, connected roles, outcome requirements, critical dependencies, available support, and time window. The observation record preserves the initial formulation, actions and tests, handoffs, changes in conditions, and subsequent consequences. An unfinished episode, a decision not to act, and missing data have distinct meanings: excluding such cases may change the assessment of effectiveness.

The basis from ATD can be stated briefly: a latent characteristic gains support through agreement among substantively different observations, temporal sequence, and tests of alternatives. One indicator does not define the entire construct. For CCM, this means separately describing what was observed directly, how the estimate was constructed, and which transition it supports (ATD, §1.4; Evidence and Measurement Appendix, §§1–2).

When a local result admits several system-level explanations, identify an observation that could distinguish them.

### A4.2. Measurement Profile and Attribution of Results

Working horizon, verification depth, available capacity, and coordination order have distinct criteria. Their relationship is studied within a shared task while preserving distinctions among the complexity of the retained model, resource allocation, and coordination of decisions. Table A4.1 specifies observable indicators and limits of inference for CCM's main constructs.

**Table A4.1. Constructs, Observations, and Measurement Limits**

| Object of assessment | Observable indicators | Discriminating test | Scope of inference |
| --- | --- | --- | --- |
| Working horizon and actual depth | Critical relations and constraints that the participant retains, verifies, and uses | Reconstruction of the model and solution of a changed task with agreed support | The quality of the shared artifact does not determine each participant's own contribution |
| Net support effect | Changes in quality and in the costs of formulation, execution, verification, handoff, and reentry | A comparable complete episode with an alternative support configuration | The benefit to current execution is separately compared with subsequent changes in capability |
| Orchestration order and valid transfer | Dependency coverage, consistency of decisions, executable decomposition, predictability, and rework | Testing the shared model, its implementation by another role, a changed task, and independent reconstruction | Agreement across several dimensions supports an inference of transfer; task count and answer length do not provide such grounds |
| Ownership and human agency | Actual participation in formulation, model construction, choice, redirection, and examination of consequences | Substantive revision of the decision and explanation of its grounds; comparison of declared and enacted roles | Formal responsibility and confirmation of a result have their own grounds; external functional ownership does not attribute human agency to AI |
| Effective pressure | Event density, active dependencies, coordination demand, verification of external results, and load on critical nodes | Comparison of load channels under identically defined tasks and time windows | A single communication channel or message count does not measure all demand |
| Effective available capacity | Quality under comparable load, context retention, verification accuracy, transfer, and recovery | A series of tasks with controlled conditions and observation of the stability of critical functions | The set of indicators supports estimation of a latent state; it does not provide a ready-made universal capacity scale |
| Systematization debt | Outdated grounds, contradictory versions, decisions without a specified owner, and recurring handoff losses | Connection of a persistent discrepancy with subsequent reconstruction and corrections | The accumulated debt state is distinguished from the labor of servicing it and from useful repeated verification |
| Independent capability over time | Changes in reconstruction, transfer, and accessible tests relative to the initial level | Comparable tasks before and after a series of episodes, including delayed performance | Development, compensation, and erosion concern the specified function and configuration of ordinary means |
| Recoverability and dependence | Preserved critical functions, return time, quality, required assistance, and the possibility of redirection | Performance with restricted support, less complete support, or handoff to another role | Recovery of output, the model, individual skill, and distributed organization is assessed separately |

The table specifies an observation profile. Its rows retain different units of analysis and do not form a ready-made numerical scale. Their grounds are THM, §§14.8, 17.9, 21.10; ATD, §1.4 and Evidence and Measurement Appendix, §§3–7.

THM's basis for attribution can be stated briefly: a supported result belongs to the distribution of functions that produced it; a participant's own model is established through the reconstruction, verification, and transfer accessible to that participant. A study therefore retains information about external contributions and the portion of the work that the participant can revise substantively (THM, §§14.8, 17.9, 21.10).

For valid transfer of orchestration order, ATD requires agreement among several indicators. Improvement in the overall representation must be accompanied by executable decomposition, coverage of critical dependencies, predictable implementation, reduced rework, and preserved reconstruction on a changed task. Observations are assessed jointly, accounting for precision and dependence among them. A single orchestration-order score requires an additional validated scale; the table provides a testing profile (ATD, §6.9; Evidence and Measurement Appendix, §3).

A research record distinguishes who performed an action, its function, and the quality of its execution. One test may support an inference of ownership while also revealing a model limitation. This is one event with several analytical roles. Agreement among multiple assessments gains additional evidential force only to the extent that their sources of error differ.

### A4.3. Time, Reconstruction, and Recoverability

Testing human agency traces how a locally detected constraint enters shared verification and affects a decision. The distribution of these functions, access to grounds, and participants' authority are taken into account. For the reserve of alternatives, tests address the reconstructibility of grounds, the possibility of continued testing, and the full cost of bringing an approach into use.

Comparison of levels of revision records the grounds for local adjustment and changes to the parent framing, the available budget, and the subsequent result. Selectivity is tested through changes that affect the solution's conditions of applicability and changes that preserve them. These comparisons allow the costs of excessive revision to be included.

The temporal organization of research connects the initial state with immediate and delayed consequences. Baseline observation includes independent capability, support conditions, and task characteristics. Following a change, the proximal process, full costs, and quality of related results are recorded. Delayed tests clarify preservation of the model and the possibility of continuing when support changes. Longitudinal inference additionally requires observations of practice, the composition of carriers, and reproduction of the norm.

**Figure A4.1. Temporal Organization of Testing an Explanation Across Scales**

```mermaid
flowchart TD
    B["Initial state:<br/>task, roles, load,<br/>criteria, and capability"] --> I["Specified change<br/>in support or organization"]
    I --> P["Proximal process:<br/>reconstruction, verification,<br/>dependency coverage"]
    P --> O["Complete episode and related tasks:<br/>quality, costs,<br/>handoff, and corrections"]
    O --> T["Delayed reconstruction<br/>and transfer to a changed task"]
    O --> R["Change in support:<br/>continuation and recovery<br/>of critical functions"]
    T --> L["Longitudinal assessment:<br/>capability, ownership,<br/>carriers of practice, and the norm"]
    R --> L
    C["Comparable conditions,<br/>alternative causes,<br/>and accounting for missing data"] -.-> P
    C -.-> L
```

Solid arrows indicate the temporal organization of the study; dashed arrows indicate conditions for interpretation. The two testing branches have different objects: the accessible model and continuation of functions. A causal interpretation of the arrows requires empirical grounds; the testing procedure is also considered as a possible intervention.

An independent-reconstruction test examines the ability to rebuild the grounds of a decision. Access to specified original support is temporarily restricted—for example, a ready-made solution or the dialogue in which it was obtained. The set of ordinary means retained is described in advance. The participant reconstructs the formulation, critical dependencies, constraints, rejected alternatives, and a possible test, and then applies the model to a substantively changed task. Assessment covers the completeness and accuracy of relations, uncertainties noticed, time, and assistance required. Verbatim reproduction is not the object of this test (ATD, Evidence and Measurement Appendix, §5).

Recoverability has a different object: continuation of critical functions when the customary configuration is disrupted. ATD distinguishes performance without the original support, performance with less complete support, and handoff to another role using the preserved trace. These conditions reveal different dependencies. Each case accounts for quality, return time, additional labor, assistance, and the possibility of redirecting action. Tool failure may deprive the system of a necessary function while understanding of the task remains intact; failed performance requires separate assessment of function loss and model loss (ATD, §6.12; Evidence and Measurement Appendix, §6).

After sufficiency has been achieved, the duration of its maintenance, recurrent disruptions, and the time and full cost of recovery are recorded. Changes in substantial task conditions with support preserved are considered separately from restriction or replacement of the support itself.

At the next comparable episode, record who notices the change in conditions, who initiates a check without prompting, and who carries it out. Then compare performance with and without a prompt, keeping task complexity comparable and the usual tools available. This distinguishes knowing how to perform the check, independently recognizing when it is needed, and making time for it when other tasks compete for attention (ATD, §10.5).

Reproducing a previously observed trajectory tests how well the calculation agrees with the original data. Forecast testing uses parameters, input data, and corridor-construction rules preserved before new observations appeared. Data updates and recalibration are recorded as separate calculation versions. Comparing these versions allows changes in predictive ability to be traced while preserving the original test of each forecast.

Independent capability is defined relative to ordinary means and the specific support being tested. For distributed work, the functions accessible to other roles are additionally established. Individual reconstruction and the robustness of the entire configuration receive separate conclusions. In critical activities, support disruption is studied in a permissible simulation or a bounded part of the activity with specified stop conditions.

Repeated reconstruction itself creates practice and feedback. In a long-term study, its frequency and conditions form part of the intervention description. Comparing different modes in the same participants accounts for order and retained experience; with sustained learning, returning to a previous mode does not automatically restore the initial state. Observation duration is determined by the proposed mechanism: cost accumulation, skill change, and reproduction of a norm require different time windows.

### A4.4. Alternative Explanations and Full Cost Accounting

A discriminating comparison specifies which observations are expected under competing mechanisms. Its basis consists of comparable tasks, fixed criteria, and available data on the intermediate process. ATD considers allocation of conditions among comparable groups, phased introduction of a change, comparison of modes within the same participants, and analysis of an observation series before and after a change. The choice of design depends on which differences and temporal effects it can account for (ATD, Evidence and Measurement Appendix, §§8, 10).

**Table A4.2. Alternative Explanations and Discriminating Comparisons**

| Alternative explanation | Expected manifestation | Discriminating comparison | Interpretive limitation |
| --- | --- | --- | --- |
| Access to information improved | Retrieval becomes faster without changes in reconstruction of relations or verification | Identical content and access under different forms of organization | The effect of availability is distinguished from the additional effect of structure |
| Experience or self-selection differs | The advantage predates the change or is associated with better-prepared participants selecting the mode | Baseline observations and comparable groups; allocation of conditions where possible | The observed association between mode and outcome retains selection uncertainty |
| Task composition changed | Improvement coincides with reduced complexity, fewer dependencies, or a lower cost of error | Comparison within predefined task classes and examination of changes in their composition | A change in task class limits transfer of the previous estimate |
| Novelty, learning, or fatigue had an effect | The effect depends on order, duration of use, or participant state | Repeated observations, comparable time windows, and accounting for prior experience | Repeated testing can itself change practice; condition order forms part of the explanation |
| Costs shifted to another role | Local acceleration is accompanied by additional preparation, verification, or late corrections | The full cycle with separate accounting for roles, delays, and subsequent errors | An inference of systemic savings requires preservation of the overall cost boundary |
| Authority, incentives, or team composition changed simultaneously | Participants obtain decisions or resources faster, independently of model reconstruction | Comparison of configurations with an explicit description of concurrent changes | Without a discriminating comparison, the effect belongs to the combined change |
| Recording practices and observation completeness changed | Introducing a tool reveals previously unrecorded errors, or difficult cases disappear | Alignment of recording rules, analysis of missing data, and preservation of data on unfinished tasks | Changes in observability may explain indicator dynamics |
| An external resource or institutional cause is operating | The result changes along with resources, demand, regulation, or an external shock | Comparison of system responses and intermediate processes while accounting for these changes | A systemic indicator identifies a problem; the cognitive causal chain requires separate observation |

The comparisons distinguish specific explanations. Their suitability depends on the object, allocation of conditions, and observation quality. If several causes remain compatible with the data, the conclusion retains that uncertainty.

Full cost accounting includes preparation, execution, verification, handoff, reentry, and subsequent corrections. Participant labor and elapsed time are described separately. Simultaneous work by two roles constitutes two labor contributions even though it occupies one calendar window. Reduced waiting may also change completion time without a corresponding reduction in labor. The applicability of an inference depends on which of these quantities was assessed.

To prevent double counting, each observed cost is associated with a specified episode, participant, time interval, and operation. Mechanism categories may overlap: one reconstruction may concern both handoff loss and debt servicing. It is counted once in a sum; both relationships are retained in mechanism analysis. Systematization debt is a state of accumulated discrepancy, while the labor of servicing it is a cost flow over a period (ATD, §5; Evidence and Measurement Appendix, §7).

Indicators of effective pressure and capacity are constructed with an explicit channel inventory and a rule for accounting for overlaps. Comparing them presupposes a common scale, system boundary, and working window. Criticality weighting, normalization choices, and handling of missing data are subjected to sensitivity analysis: a robust conclusion must retain its stated scope under permissible variants of these decisions. Averages are accompanied by distributions across roles and high-load nodes. These conditions also matter for the two distinct forms of threshold diagnostics developed in Appendix 1 (ATD, §§6.3–6.6).

Absence of a difference acquires substantive meaning when precision is sufficient to exclude a predefined practically significant effect. Otherwise, uncertainty remains. Changing the criterion after inspecting the result, an incomplete baseline, and an unknown pattern of missing data limit the scope of causal inference. The observed result nevertheless remains a fact under the established conditions.

### A4.5. Testing Interactions Among Mechanisms

An integrated contour combines local mechanisms, their transitions, and feedback. Testing it establishes which links were observed, in what sequence, and which consequences may have been compensated by other functions. The twelve intermodel relationships in Appendix 2 are used in different combinations; the combination is chosen according to the process being explained. Table A4.3 relates the six contours in §4 to the required observations and limits of systemic inference.

**Table A4.3. Testing CCM's Six Integrated Contours**

| Integrated contour | Required observations of the transition | Grounds for limiting the inference | Intermodel relationships in Appendix 2 |
| --- | --- | --- | --- |
| 1. Pressure and available capacity | Changes in load are linked to the execution budget, verification quality, recovery, and subsequent costs; critical nodes are identified | Output growth is due to changes in task composition or resources, while the proposed intermediate link is not observed | 1–2, 8, 12 |
| 2. Support and adaptation trajectory | The current effect is compared with independent practice, transfer, ownership, and delayed recovery relative to baseline | The benefit is observed only with support; independent capability remains unchanged or data on it are insufficient | 3, 5–7, 9–10 |
| 3. Depth and coordination order | Verification depth and coordination of dependencies are assessed separately; the result is implementable, transferable, and accessible to independent reconstruction | External coherence has grown without reducing rework, or coordination is preserved through another verification role | 2, 4–5 |
| 4. Trace and systematization debt | Trace quality, persistence of the gap between episodes, repeated reconstruction, and compensation conditions are traced | Only retrieval becomes faster; the loss is a one-off event; the discrepancy is resolved before subsequent costs arise | 6–8 |
| 5. Flow management and reactivity | Loss of the shared frame, propagation along dependencies, and the state of compensating control are recorded | Switching is controlled, has a return trace, or is confined to an area compensated by the rest of the system | 3, 8, 11 |
| 6. Functional and human-agency outcomes | Result, ownership, human redirection, recoverability, history, and critical dependencies are considered jointly. First gap closure, duration of sufficiency, reopening, and recovery cost are traced separately. | An improved average result conceals a critical failure or a change in the carrier of the decision; delayed consequences have not yet been observed | 3, 6–7, 10, 12 |

Contour numbering corresponds to §4; relationship numbers correspond to §3 and Appendix 2. The table presents a research design. Including all items in a plan does not replace observations, and confirming one transition does not confirm the entire contour.

Testing feedback requires observation of the next passage through the contour. For example, repeated reconstruction may reduce the resources available to prepare the next handoff; recording reconstruction and subsequent load separately is insufficient to establish the loop. Their connection with changes in the next trace must be shown, and compensating mechanisms must be considered. If a verification procedure or another role interrupts this sequence, the limitation of the loop becomes part of the explanation of robustness.

Moving to an institutional scale additionally requires establishing reproduction of practice. A recurring action becomes a norm through training, role handoffs, incentives, and criteria for a sufficient result. Channels of propagation between organizations and changes in the reference comparison require their own observations. A macro-level indicator may be the first to signal a problem; causal explanation connects it with observable intermediate processes and alternative conditions (§§2, 4, 6; ATD, §6.13).

The evidential force of an inference is determined by the supported portion of the chain. If model recovery and a local benefit are established but subsequent handoffs have not been observed, the inference is limited to those links. If a systemic result is explained by a preserved fallback contour, the actual organization of functions is clarified. This separation allows one transition to be revised while retaining statements whose grounds remain applicable.

### A4.6. Domain Conditions and the Application Contract

Transfer specifies the relation to be preserved and the substantial differences in the new configuration. The six axes in §6—development, scale, time, environment, intervention, and domain—are described jointly. Moving between stages of mastery requires a baseline capability profile; between scales, a map of roles and dependencies; between time horizons, observation of the connecting process. Environmental change requires redefining support functions; intervention requires distinguishing its components; and the domain requires its own quality criteria and consequences of error.

**Table A4.4. Domain Conditions for Applied Transfer**

| Application area | Domain-specific distinction | Suitable observation | Transfer boundary |
| --- | --- | --- | --- |
| Learning and mastery of an activity | Supported results, reconstruction, and independently accessible transfer | A changed task after a delay; gradual changes in the support being tested; preservation of constraints and tests | Success on a familiar exercise does not determine the breadth of mastery; age and experience remain contextual characteristics |
| Digital intellectual work | Information retrieval, model reconstruction, verification, and state handoff | Reentry and continuation by another participant with comparable content; full-cycle costs | Interface fluency and action speed require comparison with the quality of the grounds and later costs |
| Organizational coordination | Coordination of interdependent decisions and distribution of load | Implementation of an agreed decision by another role, rework, delays at critical nodes, and recovery when a participant changes | The average benefit in one area does not determine the robustness of the dependency network |
| Work with AI and external execution | The function of support, actual ownership, and preserved human capability | Reconstruction, substantive redirection, source verification, and continuation when specific support changes | The quality of an external result and formal confirmation do not establish a model of the person's own |
| Institutional and sectoral processes | Accumulation of losses, propagation of practice, and reproduction of a norm | Connected data on episodes, training, role handoffs, and actual requirements across organizations | An inference of propagation requires its channels and comparable observations; external shocks and changes in accounting rules are considered separately |

The rows specify the general conditions in §§6–7. They identify areas for testing and do not report empirically established intervention effectiveness. Domain-specific quality criteria and permissible consequences are defined for the relevant activity.

An applied-transfer contract connects the observed problem, mechanism, and local design hypothesis. It specifies the function to be changed, conditions to preserve, expected participant action, and fitness criteria. This includes the costs of maintaining the solution, allocation of responsibility, and conditions for termination and retesting. Grounds concerning a mechanism and a decision on the acceptability of consequences are distinguished: the former is supported by research, while the latter includes the goals and constraints of application (§7).

A study's conclusion is formulated relative to a particular task, carriers of functions, time window, and support mode. It identifies supported transitions, alternatives distinguished, measurement uncertainty, and the scope of permissible application. Accumulating such bounded conclusions jointly allows general cognitive mechanics to be refined: current effectiveness, cost distribution, and reproduction of capability can be compared while preserving the testability of every transition.
