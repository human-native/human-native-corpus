---
version: "2.0"
---

# Human-Native Design (HND)

*A Domain-Independent Engineering and Design Framework within HNF*

## 0. How to Apply HND

Section 0 serves as the entry checkpoint for HND. It determines whether the task calls for engineering and design work, where to direct it, and what minimum information is needed before choosing a solution. This checkpoint applies when creating or changing a digital product, physical object, space, process, information representation, or organizational arrangement if the design decision affects the activity of a person, group, or organization, or the conditions under which they interact. Relevant contexts include development, play, learning, everyday life, entertainment, recovery, work, care, communication, and institutional interaction.

The next question that needs answering determines the route. Work continues in HND when the team needs to define the design problem, system boundary, functions, requirements, solution options, and method of verification. Research is needed when a design decision lacks adequate evidence about causes, mechanisms, affected groups, or whether an observed effect will transfer. Development and implementation take an agreed specification and realize it in a product, process, environment, or organizational arrangement. HNF Program handles questions about coordinating related initiatives, resources, sequencing, dissemination, and scaling.

| Starting Situation | Initial Route | Outcome of the Entry Check |
|---|---|---|
| A new system must be created or an existing system substantially changed. | HND, starting with Section 3. | The design trigger, provisional boundary, and people responsible for framing the problem are recorded. |
| A difficulty, failure, overload, loss of context, or other effect has been observed, and its mechanism and reproducibility remain undetermined. | Research, followed by a return to HND. | The research question is framed and the evidence needed for the design decision is specified. |
| A solution, concept, or technology is available and its applicability remains to be established. | HND, starting with a review of the trigger and the design problem. | The solution is treated as a candidate. Its fit with the activity, constraints, and cost of error must be verified. |
| The requirements and boundaries have been agreed and the task is implementation. | Development and implementation, with an ongoing interface with HND. | A traceable specification, verification criteria, and conditions for reopening design are transferred. |
| A portfolio of initiatives, resources, sequencing, or scaling must be coordinated. | HNF Program, with work broken down into local design tasks. | The program decision is identified along with the tasks that must return to HND, research, or development. |

A complete specification is unnecessary at entry. The minimum package includes:

- a description of the situation and the life context in which the task arises.
- participants, affected roles, and a provisional decision owner.
- the activity or outcome that must be supported, changed, or protected.
- the observed signal, design intent, or ready-made solution that initiates the work.
- known constraints, the cost of error, and operating conditions.
- available data, solutions, and uncertainties.
- an explicit statement of whether artificial intelligence (AI) is used in the system under design or in the design work itself.

This package provides an initial frame and is refined in subsequent sections. Missing data can be recorded as an uncertainty with an owner and a next action while work proceeds. At the same time, the team records who owns the entry decision: who may initiate design work, who is responsible for the completeness of the input, and who decides whether the task should move to another workstream. Responsibility must remain explicit across clients, design teams, experts, developers, and operational owners.

The entry check also determines what to preserve when changing routes. Transfer to research includes the original observation, its context, alternative explanations, and a question whose answer will affect the design decision. Transfer to development includes the agreed boundary, functions, requirements, constraints, verification criteria, and design decision records. Transfer to HNF Program includes the local problem, dependencies on other initiatives, the program decision required, and the boundaries within which the design team retains independent responsibility. A return to HND must bring new material sufficient to refine the problem, the requirements, the solution, or its verification.

Several routes may operate in sequence or in parallel. Research may accompany design, development may clarify whether requirements can be implemented, and the program may coordinate related tasks. HND retains its own remit: the quality of engineering and design problem formulation, traceability from activity and mechanisms to requirements and solutions, and the sufficiency of verification for the next decision. Parallel work still requires owners, checkpoints, and explicit return conditions.

A ready-made solution, interface pattern, technology, organizational measure, or client preference is a candidate. These options remain provisional until the team defines the design problem, target state, and system boundary. A team may record them in the initial material while keeping diagnosis and the full set of alternatives open.

<!-- visual-id: VIS-GLOBAL-DAAA4E4741 -->
```mermaid
flowchart TD
    A["Entry signal or design request"] --> B["Minimum entry package"]
    B --> C{"Which question must be answered first?"}
    C -->|"Functions, requirements, architecture, and verification"| D["Design framework: functions, requirements, and architecture (HND, Section 3)"]
    C -->|"Causes, mechanisms, or transferability"| E["Research"]
    C -->|"Implementation of an agreed specification"| F["Development and implementation"]
    C -->|"Portfolio, resources, and scaling"| G["Program coordination of portfolio, resources, and scaling (HNF Program)"]
    E --> H["New evidence or a refined problem"]
    F --> I["Implementation outcome or need for reconsideration"]
    G --> J["Local tasks from the work breakdown"]
    H --> D
    I --> D
    J --> D
```

When AI is involved, the provisions in Section 15 apply across the project from the outset. This covers an AI component in the system under design and AI use for analysis, generation, modeling, or preparation of design artifacts. Before defining requirements and transferring the result, identify the people who own problem formulation, verification, and acceptance, specify the limits of the AI's authority, record the provenance of its output, and establish how that output can be rejected or reconsidered.

The reading sequence and application route serve different purposes. To learn the framework in sequence, continue with Section 1 for the purpose of HND and the design outcome profile. In practical work, a confirmed local design task goes to Section 3. Research, development, and program work return material to HND when the team has to reframe the design problem, refine requirements, reconsider the solution, or design a verification procedure.

## 1. Purpose and Design Outcome Profile

HND translates the human-native principles of HNF into a traceable engineering and design outcome that supports the next decision. The framework helps the design team identify the required activity and human functions, the mechanisms through which the environment affects them, the requirements that follow, and ways of verifying the solution in real conditions. The work produces a package with explicit links among its evidence, requirements, decisions, verification, and limits on what can be concluded.

The practical question for HND is **what combination of components and architecture in a product, process, interface, space, information representation, or organizational arrangement will support the required activity in its life context while keeping any transfer of cognitive cost, risk, and responsibility within acceptable limits?** The answer must be verifiable. Design intent, the convenience of an individual action, and conformity to a common pattern each provide insufficient evidence on their own that a solution is human-native.

The design team assembles enough material to justify moving to implementation, revising the design, conducting further research, referring the work to the program level, or stopping. This requires distinguishing the useful outcome of the activity, the state of human functions, the properties of the system under design, and the quality of the evidence. A change in one dimension does not by itself establish overall success.

The expected outcome is described as a **multidimensional change profile** relative to the starting state. Its dimensions depend on the task, life stage, operating conditions, duration of exposure, and cost of error. They may include the following:

| Outcome Dimension | Main Design Question |
|---|---|
| Useful outcome of the activity | Can a person or distributed cognitive system achieve the required outcome with acceptable quality and stability? |
| Cognitive work and cost | Has the excess cost of orientation, context reconstruction, coordination, verification, correction, and re-entry decreased? |
| Human agency, control, and responsibility | Can people still understand the rationale and verify, reconsider, or stop the process? Is responsibility assigned explicitly? |
| Continuity and recoverability | Can the activity continue after a pause, error, failure, change of participant, or change in conditions without critical loss of context? |
| Development, learning, and transfer | Does the environment support the acquisition, retention, and transfer of the required way of acting while keeping dependence on external support within justified limits? |
| Collaborative activity | Are participants' roles, states, decision rationales, and ways of transferring results coordinated? |
| Safety and constraints | Are requirements for safety, privacy, information security, reversibility, and domain regulation met? |
| Delayed and distributed consequences | Is cost shifted to other roles, stages, or organizations? Does dependence accumulate? Are important activities displaced, or is recoverability lost? |

In organizational contexts, human and system outcomes contribute to operational resilience. Preserving context reduces repeated reconstruction and rework. Verifiability reduces the cost of errors. Recoverability supports process continuity. Retaining competence reduces dependence on individual participants and external supports. Assigning responsibility explicitly limits operational, legal, and reputational risk. Individual projects or domain projections define the specific economic indicators and calculation methods.

The profile applies across life contexts. For goal-directed intellectual activity, an assessment may cover the full cycle from framing the task and building a working model to verifying and transferring the result. In development, play, learning, everyday life, entertainment, recovery, movement, care, and socialization, the function of the environment determines the relevant outcome dimensions. A reduction in effort is insufficient if it also hinders development of a necessary function, displaces restorative or social activity, or deprives a person of actual control.

For each dimension, specify the required direction in advance: improvement, preservation, prevention of deterioration, or investigation of an uncertain effect. Identify critical properties separately. Greater speed, output, or perceived convenience cannot compensate for an unacceptable deterioration in safety, verifiability, actual control, recoverability, or respect for rights. The domain, operating conditions, and cost of error determine the priorities and acceptable trade-offs.

The HND work product is a traceable package:

1. the system boundary and a description of the life context.
2. a functional profile of participants and the required activity.
3. a map of mechanisms, conditions, and sources of cognitive cost.
4. the expected change profile and critical constraints.
5. functions, requirements, and verification criteria.
6. alternatives considered, architectural decisions, and records of their rationale.
7. a prototype or limited implementation, a verification plan, and verification results.
8. limits on the conclusions that can be drawn, residual risks, and the next action.

<!-- visual-id: VIS-GLOBAL-8C22A37923 -->
```mermaid
flowchart LR
    A["Boundary, context, and activity"] --> P["Traceable design outcome package (HND)"]
    B["Mechanisms and change profile"] --> P
    C["Functions, requirements, and constraints"] --> P
    D["Alternatives and design decisions"] --> P
    E["Verification and residual risks"] --> P
    P --> F["Justified next action"]
```

The package can be refined throughout the design cycle, and each element retains its function. Requirements define what a solution must do. A selected solution requires evidence of its effect. Local verification supports conclusions within the tested conditions. Delayed or transferred risk may still exist in the absence of an observed failure. Traceability allows the team to revisit a particular assumption or decision while preserving the project's overall reasoning.

Specific indicators, measurement methods, and acceptance thresholds are defined in the domain projection, measurement layer, or applicable standard. HND does not prescribe a single score, mandatory key performance indicator (KPI), or domain-independent range of effects. A composite indicator can serve as a local tool when its model and limitations are transparent. Decisions must still be based on the multidimensional profile and substantive assessment of critical properties.

HND fulfills its purpose through a verifiable set of connections among context, activity, mechanisms, requirements, architecture, and outcomes. Applying this model requires establishing the canonical scope of HND and its responsibilities in relation to adjacent frameworks, projections, tools, standards, and program work.

### 1.1. Definition, Scope, and Responsibilities

Human-Native Design (HND) is the domain-independent engineering and design framework of Human-Native First (HNF). It establishes a common process for translating human-native principles into the architecture of products, processes, interfaces, information representations, physical, digital, and hybrid environments, and organizational arrangements. The framework identifies classes of design objects, required questions, and requirements for traceability and verification. The relevant professional disciplines specify the particular methods, standards, and technical solutions.

HNF is the immediate parent framework of HND. It sets strategic principles, societal and organizational goals, and an overall direction for changing the environment. HND develops these at the engineering and design level by linking life context and required activity to mechanisms, functions, requirements, architectural decisions, and verifiable outcomes. HND draws on the corpus's models through established connections and focuses on their implications for engineering and design.

HND and Human-Native Adoption (HNA) are independent, parallel frameworks for putting HNF into practice. HNA applies when human-native changes must be adopted and integrated into existing activity. It covers clarifying the practical problem and conditions of use, preparing participants and the environment, organizing a limited rollout, consolidating new practices, and subsequently verifying their consequences. HND applies when the task is to create a new object or substantially change the architecture of an existing product, process, interface, environment, or organizational arrangement. A common approach allows the two frameworks to coordinate their materials. HND owns the engineering and design work. HNA owns the practical formulation of the problem, conditions of use, and follow-up verification.

When work starts in HNA, the confirmed practical problem, the conditions of use, and the requirements for preparation and rollout are transferred to HND for design. Once the solution has been verified, HND returns the system boundaries, requirements, constraints, verification results, residual risks, and grounds for reconsideration. This material informs preparation of participants and the environment, limited rollout, support during use, and follow-up observation. Any mismatch, emerging risk, or change in conditions can prompt reframing of the problem and a further round of design. The two frameworks can operate in sequence or in parallel, with responsibilities and the rationale for decisions recorded explicitly.

The scope of HND depends on how the system under design affects the activity of a person or distributed cognitive system. The framework covers professional and intellectual work, development, play, learning, everyday life, entertainment, recovery, movement, care, socialization, and institutional interaction. Each case takes into account life stage, functional profile, mode and duration of exposure, conditions of use, cost of error, and the possibility of delayed or transferred consequences.

The main classes of HND objects are:

- products, services, and technical systems.
- processes, activity workflows, and coordination methods.
- interfaces and controls.
- information representations, documents, diagrams, and ways of recording state.
- physical, spatial, industrial, and infrastructure environments.
- digital, automated, and hybrid environments.
- organizational arrangements, roles, rules, and accountability mechanisms.

HND treats the design object as a configuration of interrelated elements that extends beyond the visible point of interaction. An interface change can redistribute work among the user, automated system, and organization. A change to a procedure can create new requirements for information representation, space, or technical infrastructure. The system boundary must therefore include the participants, artifacts, rules, state-transfer channels, time scale, and operating conditions that materially affect the outcome.

Applicability across human development and life contexts is a requirement for every class of object. The design team must distinguish between supporting an established function, developing it, temporarily compensating for it, and effectively replacing it. A solution acceptable for an experienced adult performing a brief professional task cannot automatically be transferred to preschool development, a recovery setting, everyday life, older age, or prolonged use. The relevant projections specify the criteria, which are verified in context.

The breadth of HND calls for different methods across objects. The universal framework supplies a common engineering and design grammar and specifies requirements for setting boundaries, defining functions and constraints, considering alternatives, and verifying outcomes. A domain projection details the domain model, regulatory requirements, professional methods, allowable parameters, indicators, and conditions of use. Designing a workplace, educational environment, clinical process, digital service, or urban infrastructure calls for distinct specialist knowledge even when the same HND logic applies.

HND complements human-centered design (HCD) within a broader engineering process. HCD provides established methods for understanding users, tasks, and contexts, for co-design, and for iterative evaluation. HND requires the design decision to be linked to the cognitive work involved, continuity of activity, recoverability, distribution of responsibility, development and retention of functions, and delayed and distributed consequences. That requirement complements HCD while preserving the distinct role of user research and professional design practice.

Engineering disciplines ensure domain accuracy and safety. Systems engineering, human factors and ergonomics, safety engineering, architecture, industrial design, organizational design, software development, and other disciplines provide the models, methods, and procedures a particular domain requires. HND sets requirements for aligning that work with life context and human functions. Professional qualifications, domain analysis, and the applicable development life cycle retain their roles.

Responsibilities are allocated as follows:

| Object or Workstream | Primary Responsibility | HND's Role |
|---|---|---|
| **HNF** | Strategic principles, overall direction, and institutional framework | HND develops these at the engineering and design level |
| **HNA** | Adopting and integrating changes into existing activities, including preparation, limited rollout, consolidation, and follow-up verification | HND creates or substantially changes the architecture of the system under design and provides the engineering and design rationale |
| **Research** | Examining mechanisms, causality, robustness, and transferability of conclusions | HND frames the research question and uses confirmed results |
| **HND domain projection** | Domain models, specific requirements, methods, and conditions for verification | The universal core specifies required fields and compatibility rules |
| **Engineering or design discipline** | Professional design of a specific class of object | HND coordinates requirements while the discipline provides its specialist methods |
| **Standards and legal regulation** | Mandatory rules, minimum requirements, compliance procedures, and responsibilities | Compliance is a constraint, and human-native design requires further verification |
| **Tooling and measurement layer** | Methods, protocols, templates, models, and measurement tools | HND specifies the function and applicability conditions while leaving the choice of tools open |
| **HNF Program** | Portfolio of initiatives, resources, priorities, dependencies, and scaling | HND transfers a justified design outcome and program management remains with HNF Program |

The universal HND core leaves sector-specific numerical standards, closed pattern catalogs, mandatory tool sets, ready-made indicator systems, and unified certification procedures to domain projections, standards, or independent tools. Compliance with one standard, success in a single user test, and perceived convenience each cover only part of the requirements and constraints for a particular system.

HND completes its responsibilities when it has established traceable requirements, considered alternatives, recorded an architectural decision, carried out verification proportionate to the risks, defined the limits on what can be concluded, and determined the next action. The relevant development team implements the solution. Establishing a causal mechanism requires a research design. Portfolio management and scaling belong to HNF Program. The competent regulatory body confirms legal compliance.

This division allows HND to serve as a common engineering and design framework across areas of life while preserving the depth of domain disciplines and clear ownership of decisions. The next section explains the HND architecture and how its functional workstreams combine into a single design cycle.

## 2. HND Architecture

HND organizes work into interconnected workstreams. A project uses the workstreams and checkpoints that apply to it, and the order can vary. The reading sequence presents the framework from its purpose through the completion of a design decision. In practice, the route depends on the state of the task. Some projects enter through the problem check, some return from research or development, and some requirements apply across workstreams well before their position in the text.

At its highest level, HND has six functional workstreams:

1. **Entry and target outcome** establish whether HND applies, what outcome is required, and where the framework's responsibilities lie.
2. **Architecture** defines a common engineering and design grammar, areas of design activity, universal functions, levels of specification, and rules for transferring results.
3. **Diagnosis** examines the design problem, system boundary, life context, required activity, mechanisms, conditions, and cost of error.
4. **Design** translates diagnostic findings into functions, requirements, and architecture for representation, action, continuity, collaboration, and system integration.
5. **Design cycle and transfer** connect the starting state, alternatives, prototyping, verification, and decisions with research, development, and HNF Program.
6. **Evaluation and completion** establish the limits on what can be concluded, account for immediate and delayed effects, and record the next action.

The workstreams are linked by a common outcome package. One workstream's output becomes verifiable input to the next. Changes to initial assumptions must be traced through the requirements, decisions, and verification. These links let the team revise a part of the project while retaining its accumulated rationale.

<!-- visual-id: VIS-GLOBAL-B751B30321 -->
```mermaid
flowchart LR
    A["Entry and outcome profile"] --> B["Architecture and grammar"]
    B --> C["Problem and diagnosis"]
    C --> D["Functions, requirements, and architectural decisions"]
    D --> E["Cycle, verification, and transfer"]
    E --> F["Evaluation, limits on conclusions, and completion"]
    F -. "Reconsideration" .-> C
    X["Cross-cutting workstreams:<br/>life course, traceability, safety,<br/>information-intellectual systems (IIS) and responsibility"] -.-> B
    X -.-> C
    X -.-> D
    X -.-> E
    X -.-> F
```

These workstreams form a single design cycle, with the sequence varying by project. An existing technology may enter at the design problem and system-boundary check and then return to diagnosis. A limited prototype can open a new research question. A change in operating conditions may require redefining requirements even after implementation has begun. The HND architecture therefore assigns stable owners to functions and allows the team to revisit earlier design decisions.

The **reading route** introduces concepts in sequence so that readers have the context for each term. It proceeds from Sections 0–2 to triggers and diagnosis, then covers design functions and architecture, the design cycle, transfers, cross-cutting constraints, and evaluation. The **application route** begins with the next unresolved question and uses the workstreams needed to justify the next decision. Every route must establish the system boundary, maintain requirements traceability, verify critical properties, and record residual risk.

Cross-cutting functions apply throughout the project. Applicability across human development and life contexts informs problem formulation, diagnosis, choice of functions, verification design, and evaluation of delayed effects. Traceability extends from the evidence to the decision and outcome. Safety, rights, accessibility, recoverability, and allocation of responsibility are addressed at the relevant decision points in the design cycle. A final compliance checklist records only part of this work.

Artificial intelligence follows a specific rule. If AI is part of the system under design or used in design work, the requirements of Section 15 come into effect before requirements are formulated and before the decision to implement. The section presents those rules together. Authority, artifact provenance, independent verification, rejection, and responsibility must be addressed during the project.

The top-level HND architecture is functionally comparable to HNA: both distinguish entry, diagnosis, transformation, verification, transfer, and completion. This similarity makes their materials compatible and supports a two-way crosswalk. HND defines engineering objects, functions, requirements, architectural decisions, and verification methods independently. HNA defines its own categories for adopting and integrating changes into existing environments.

The HND architecture thus combines three properties: a common set of requirements, an adaptable application route, and explicit ownership of every design outcome. The canonical grammar ties the workstreams together in a traceable sequence from the design trigger to decisions, verification, and transfer.

### 2.1. Common Engineering and Design Grammar

The common HND grammar sets out the reasoning required to turn a design situation into a verifiable solution, allowing for different development life cycles and professional methods. It maintains a continuous link among the original problem, human activity, requirements, the architectural decision, and the conclusion about the outcome. It also identifies points where the team must pause to clarify the evidence, consider an alternative, or transfer a question to another workstream.

The Think Horizons Model (THM) informs questions about the cognitive work required, construction and retention of a working model, the full activity cycle, re-entry, verification, and the distribution of cognitive work. The Adaptation Threshold Dynamics model (ATD) informs analysis of adaptation to complexity, the role of external supports, the accumulation of costs from lack of systematization, the consolidation of dependence, and changes in the capacity to act independently. HND translates these foundations into design questions and requirements. Domain verification determines which indicators, specifications, and thresholds are appropriate.

The canonical HND sequence is:

<!-- visual-id: VIS-GLOBAL-08624EE685 -->
```mermaid
flowchart TD
    A["Trigger"] --> B["Problem, target state, and system boundary"]
    B --> C["Life context, functional profile, and required activity"]
    C --> D["Mechanisms and operating conditions"]
    D --> E["Design object and level"]
    E --> F["Required functions"]
    F --> G["Requirements, constraints, and verification criteria"]
    G --> H["Alternatives and design decisions"]
    H --> I["Prototype or limited implementation"]
    I --> J["Verification in activity"]
    J --> K["Outcome, limits on conclusions, and decision"]
    K --> L["Transfer the outcome, repeat the cycle, or complete the work"]
```

The **trigger** starts the work. The team determines the solution later. The trigger may be a new opportunity, an observed problem, a change in conditions, a regulatory requirement, an existing technology, a risk, or an intention to substantially restructure an existing system. The team then checks whether there is a design problem, what state must be achieved or maintained, and which elements belong within the system boundary.

The next step connects the task to its life context and activity. The team identifies the participants, their functional profiles and life stages, their roles, the conditions of use, and the useful outcome that must be secured. For goal-directed work, the team analyzes the full relevant activity cycle. For play, development, everyday life, entertainment, or recovery, it analyzes the functions of the relevant context and the possible cumulative consequences.

A **mechanism** describes how properties of the environment and operating conditions can support or disrupt the required activity. Specifying a mechanism makes the relationship between the observed situation and the required function intelligible. Establishing causality and verifying the relationship require further work. If the mechanism is unknown or the cost of an erroneous conclusion is high, refer the question to research and specify how the proposed explanation may be used while awaiting results.

The team then chooses the design object and level. The object may be a product, process, representation, interface, physical environment, organizational arrangement, or a configuration connecting several of these. The level may be the universal core, a domain projection, a specific project, or the tooling layer. Choosing the wrong level makes requirements too general or prematurely turns a solution to a particular problem into a universal rule.

The remaining elements of the grammar serve distinct functions:

| Element | What It Records | Related Element with a Different Function |
|---|---|---|
| **Required function** | What the system must support, preserve, develop, restore, or prevent | An interface, object, or procedure specifies a particular form |
| **Requirement** | A verifiable outcome property or constraint needed for a function | An architectural decision specifies how to meet it |
| **Verification criterion** | An observable condition for deciding whether the result is sufficient | Indicator choice can vary by domain |
| **Design decision** | The selected way to implement a requirement, with alternatives and trade-offs recorded | Verification provides evidence of the effect |
| **Pattern or tool** | A reusable class of solution or a means of carrying out design work | The universal HND requirements apply across patterns and tools |
| **Domain procedure** | A professional method, regulatory procedure, or measurement approach in a particular field | A common rule applies across classes of objects |

Requirements derive from functions, mechanisms, conditions, and constraints. Familiar solutions and readily available technologies remain possible alternatives. For each significant requirement, record its rationale, owner, criticality, and verification method. Consider alternatives and explain the chosen solution's expected benefit, any transfer of cognitive cost, new dependencies, effects on other roles, delayed effects, and residual risk.

A prototype or limited implementation provides a way to verify assumptions and requirements. It is evaluated in useful activity and under conditions adequate for the decision at hand. A positive local result supports conclusions within the tested conditions. Causal interpretation, long-term effects, and applicability to other groups and domains require appropriate evidence. The outcome record distinguishes the observation, its interpretation, the limits on what can be concluded, and the decision: accept, change, investigate, transfer, repeat the cycle, or stop.

The grammar allows iteration and returns to earlier steps. Verification may change the system boundary, clarify a mechanism, identify a new function, or show that the original design is unacceptable. Revisiting a decision is a valid part of the process when the version of the decision and the reasons for revisiting it are retained. Later sections set out detailed traceability rules. At the grammar level, the following chain is required:

> mechanism or condition → required function → requirement → decision → verification → conclusion supported by the evidence.

This chain makes the design decision verifiable, open to reconsideration, and transferable without asking others to reconstruct unstated reasoning. Establishing that an outcome is human-native also requires evidence about the outcome itself. The same chain defines the applicable directions for change and keeps the HND framework centered on requirements across different solution forms.

### 2.2. Main Directions of Design Activity

HND applies to creating new objects and transforming existing systems. The chosen direction determines the requirements, acceptable trade-offs, and verification approach. The typology remains open and describes the kind of change and expected design outcome. Projects choose methods and solutions that fit their circumstances.

| Direction | Starting Situation | Main Design Outcome | Key Constraint |
|---|---|---|---|
| **Creation** | The required system or function does not yet exist | A new object architecture and a traceable set of requirements | Verify real activity and delayed effects even for a new design |
| **Substantial restructuring** | The existing architecture fails to support the target activity or imposes an unacceptable cost | A change to the system boundary or the allocation of functions, roles, or components | Check whether local improvements transfer risk to other parts of the system |
| **Integration** | Several products, processes, environments, or organizations must be connected | Coordinated interfaces, states, roles, and rules for transferring outcomes | Verify compatibility in activity and responsibility alongside technical compatibility |
| **Compensation for legacy system constraints** | Full restructuring is temporarily infeasible | A limited reduction in harm and support for a critical function | Specify residual risk, conditions of use, and a deadline for review |
| **Restoration** | The system has lost a function, continuity, controllability, or the ability to return safely to operation | Recovery of the required function and conditions for stable operation | Determine whether restoring the earlier state would achieve the intended outcome |
| **Removal of a harmful mechanism** | A function, component, rule, or stimulus creates unacceptable risk or displaces an important activity | Removal, deactivation, restriction, or replacement of the source of the effect | Check that removal avoids hidden dependence or a new disruption to the activity |

Directions can be combined. Integrating systems often requires restructuring roles and adding compensatory measures for the transition. Recovery after a failure may reveal a need to remove the mechanism that originally caused harm. Creating a new component may be one part of a wider restructuring. The direction is therefore defined by the function and system relationship that must change. The external form of the change is secondary.

For recurring design situations, HND uses the concept of a **design pattern**, a functional class of solution. A pattern links the context, problem, mechanism, required function, solution principle, and observed effect. Visual forms, technical components, and organizational methods qualify as a shared pattern when they retain the relevant function and consequences across contexts.

The working layer distinguishes four classes:

- **pattern**: a repeatable solution principle that supports a required function under known conditions and constraints.
- **anti-pattern**: a recurring solution arrangement that creates unacceptable cognitive cost, risk, dependence, or a gap in responsibility.
- **false pattern**: copying an external form without an established relationship to the mechanism, function, and conditions of use.
- **compensatory pattern**: a temporary or limited solution that reduces harm from a legacy system while the original architectural constraint remains in place.

This classification supports analysis and sharing of experience. HND allows the set of applicable patterns to remain open. Specific patterns, examples, quantitative parameters, and verification procedures belong to domain projections, practice catalogs, and tools. Turning a mature solution from one field into a universal requirement would require grounds beyond its local maturity.

When choosing a direction for design activity, specify:

1. the function to be supported, developed, restored, or protected.
2. the part of the system that changes and at what level.
3. the alternatives available, including leaving the system as it is or removing a component.
4. where residual risk, dependence, and transferred costs arise.
5. the criteria for treating the solution as sufficient, temporary, or in need of reconsideration.

Compensation requires particular care. Immediate relief may be justified when resources are limited, infrastructure is incompatible, or rapid restructuring is infeasible. Identify any architectural constraints that remain. Record the scope of the compensatory measure, the groups and contexts in which it reduces load or introduces additional risk, residual constraints, the owner of the next decision, and the trigger for restructuring or removal of the harmful mechanism.

The typology lets HND use a common grammar for new designs, legacy systems, and transitional states. It keeps solutions open while requiring every transformation to be described in terms of function, boundary, alternatives, verification, and conditions for reconsideration. The framework next maps the universal functions that different design directions can support and different domain solutions can realize.

### 2.3. Common Functions

Common HND functions describe **what the system under design should consistently allow a person or distributed cognitive system to do**, regardless of domain or implementation. A function may be provided by an organizational rule, spatial arrangement, information representation, technical component, allocation of roles, or a combination of these. The map applies across interface features, components, and established patterns.

Use the functional map after choosing the direction of design activity and before formulating domain requirements. It helps identify which capabilities and conditions require support, which functions the environment already provides, where a gap exists, and whether the proposed solution shifts costs elsewhere in the system.

| Function | Main Design Question |
|---|---|
| **Orientation** | Can a participant identify the current state, their own position, available directions, and significant changes in the environment? |
| **Comprehension** | Is enough of the situation's logic, causal relationships, constraints, and potential consequences represented? |
| **Action** | Can a participant take the required action with available means and authority and at an acceptable cost? |
| **Feedback** | Does the system show what happened after an action, its current state, and whether further intervention is needed? |
| **Verification** | Can participants compare actual and intended results, detect an error, verify a source, and challenge a conclusion? |
| **Continuity** | Are context, state, and the reasoning behind the work preserved through a pause or a change of participant, device, location, or mode? |
| **Recovery** | Can participants return safely after an error, interruption, failure, overload, or change in conditions? |
| **Learning** | Does the environment let people learn the required way to act and gradually rely less on external support where they need to develop the function? |
| **Transfer** | Can the outcome, context, uncertainty, and responsibility pass to another participant without reconstructing the entire situation? |
| **Coordination** | Are the actions of people, technical components, and AI coordinated over time with rules and organizational roles? |
| **Control** | Can an authorized participant observe, change, suspend, and stop the system's operation? |
| **Responsibility** | Does formal responsibility match actual authority, access to information, and the ability to influence the outcome? |
| **Self-regulation** | Does the environment support control of pace, attention, effort, breaks, switching, and recovery while avoiding hidden dependence on constant stimulation or cues? |

The functions are interdependent. Faster action can impair verification. Stronger automated control can weaken comprehension and the ability to recover work. More detailed representation can increase the cost of orientation. The design task is to combine functions in a way that fits the required activity, life context, criticality, and constraints.

The same function may be provided in different modes. An environment can help people **develop** a function, **support** a way of acting that they have already learned, **temporarily compensate** for a limitation, or effectively **replace** a human function. Each mode has different consequences. Replacement may be justified in a critical or recovery situation and can introduce long-term risks where a person needs to develop, retain, or transfer the capability.

When applying the map to a project, the team records whether each function is present, who or what performs it, its failure conditions, its dependencies, and acceptable modes of support. This reveals functions that are nominally present but depend on undocumented knowledge, constant specialist help, or flawless operation of a single component.

Section 6 covers orientation and comprehension. Section 7 covers action, feedback, and verification. Section 8 covers continuity, recovery, learning, and transfer. Section 9 covers coordination, control, and responsibility. Section 10 covers conflicts between functions and transferred costs. This section provides the shared taxonomy for those distinct areas of architectural work.

The functional map informs the required level of specification. It distinguishes the normative requirements of universal HND from the project package, the domain projection, and independently maintained standards, tools, and specifications.

### 2.4. Normative, Project, and Domain-Projection Levels

HND remains domain-independent by defining the levels at which details are specified and who owns each object. The universal framework sets common functions and requirements. Domain and tool development specifies them in more detail under their own contracts. Work products are distributed across four levels.

| Level | What It Defines | Main Outcome | Scope |
|---|---|---|---|
| **HND normative level** | The common engineering and design grammar, universal functions, required questions, classes of requirements, traceability rules, and limits on conclusions. | A compatible design framework and a contract for specifying details. | Domain standards, numerical values, methods, indicators, and specific solutions are determined at the relevant levels. |
| **Project level** | The system boundary for a particular task, life context, required activity, mechanisms, functions, requirements, alternatives, solutions, and verification method. | A traceable package for a project or a substantial system change. | The work applies to the local solution and draws on domain expertise. |
| **Domain-projection level** | Domain objects, professional and legal constraints, the cost of error, acceptable parameters, specialized methods, and observation methods for a particular field. | An HND domain projection and requirements for projects of that class. | The projection applies universal HND functions in context and keeps domain-specific properties at the domain level. |
| **Specialized implementation level** | Specific standards, engineering methods, tools, catalogs, templates, measurement tools, and software and technical specifications. | Replaceable implementations used in projects and domain projections. | The relevant discipline or tool owns the implementation. Compatibility with HND is independent of whether an implementation is mandatory. |

The normative level specifies the distinctions and relationships to preserve in design. The project level explains how they apply to a particular system and decision. A domain projection clarifies what a requirement means in a specific environment. Specialized implementation specifies the method, standard, software component, architectural decision, or working tool that will meet and verify the requirement.

The type of claim and responsibility for changing it determine its level. A single project document may refer to all four levels, with the status of each reference identified explicitly. Mark a universal requirement as a requirement of the framework, a domain constraint as a condition in that field, a local decision as a project version, and a tool setting as a parameter of an independently owned implementation. When levels conflict, record the applicable standards, the cost of error, and the decision owner and resolve the conflict explicitly.

Moving down through the levels increases specificity and verifiability. Moving up requires proposing a change to the owner of the relevant object. A project team can record a gap, a domain projection can propose a universal function, and a tool can reveal a recurrent operation. These proposals remain inputs for reconsideration until the owner decides whether to change the HND core.

<!-- visual-id: VIS-GLOBAL-EF3A37E826 -->
```mermaid
flowchart TD
    A["Normative core of the design framework:<br/>grammar, functions, and scope (HND)"] --> B["Design package<br/>context, requirements, decisions, and verification"]
    A --> C["Domain projection<br/>domain standards and methods"]
    C --> B
    D["Standards, tools, and specifications<br/>independent owners"] --> B
    D --> C
    B -. "Gap identified in universal requirements" .-> A
```

Feedback can move between levels, with formal consideration before changes propagate. A mature digital, educational, spatial, industrial, or organizational projection may reveal a missing universal requirement. Changing the core requires showing that the function is independent of one domain's particular features, has sufficient grounds, fits current requirements, and passes a separate framework-level check. A popular solution, widespread standard, or mature projection supplies only part of the required grounds.

Functions are allocated among the levels as follows. HND defines the universal engineering and design grammar and the projection contract. A domain projection specifies the domain, professional methods, and local criteria. The cross-cutting ontogenetic projection maintains a working life-course matrix and links it to domains. HNF Program manages the portfolio, resources, sequencing, and scaling. HNA organizes adoption and integration of changes into existing activity. Research investigates an unresolved mechanism or causal question. Development implements an accepted specification.

The range of tools remains open. Early validation methods, conceptual, structural, and process models of domains, activity, and governance, tools for evaluating cognitive experience, checklists, measurement systems, pattern catalogs, and future tools may implement specific HND operations while retaining their own specifications, versions, rationale, and owners. Conformance to HND depends on fulfilling the framework's functions and requirements using tools appropriate to the project. HND defines requirements for tool inputs, outputs, traceability, and verification. Independent documents specify how each tool works.

Standards also apply within specified scopes. A sector standard may impose a mandatory constraint for an object, environment, or jurisdiction and therefore take priority in the project specification. Its requirements retain that scope within HND. The project must record the standard used, the object and version to which it applies, the decisions it entails, and questions that fall outside its scope.

This division lets projects replace methods while retaining the same reasoning. A project can change its tool, technical platform, or verification procedure and retain the link to the function and requirement. Formal compliance with a tool or standard requires additional evidence of the human-native outcome. Levels must exchange evidence, requirements, decisions, and verification results in traceable form.

### 2.5. Transfer of Outcomes and Traceability

Traceability in HND preserves the connection between the original design rationale and the outcome obtained. It makes it possible to determine why a requirement exists, what solution implements it, how the team justified its choice, how it verifies the outcome, and who owns the next action. The minimum documentation is enough when it allows a team to reconstruct how a decision was made, assess the consequences of a change, and keep working without reconstructing the context again.

The canonical trace runs in the following direction:

<!-- visual-id: VIS-GLOBAL-6F3CA8B921 -->
```mermaid
flowchart LR
    A["Evidence, mechanism,<br/>or condition"] --> B["Required function"]
    B --> C["Requirement and constraint"]
    C --> D["Alternatives and<br/>design decision"]
    D --> E["Implementation or prototype"]
    E --> F["Verification in activity"]
    F --> G["Outcome, limits on conclusions,<br/>and next action"]
    G -. "Reconsideration" .-> A
    G -. "Change to the decision" .-> D
```

Each transition must be explainable. Begin with the mechanism or condition and identify which function must be secured or protected. Specify that function as a verifiable requirement with applicability limits and critical constraints. Choose the solution from alternatives and use a design decision record to link it to the requirement. Verification assesses whether the function is performed in the required activity and context.

The minimum traceability record includes:

| Item Recorded | What to Record |
|---|---|
| **Problem and system boundary** | The affected activity, participants, environment, time scale, cost of error, and areas outside scope. |
| **Evidence and assumption** | The source of the observation or requirement, proposed mechanism, degree of support, alternative explanations, and unknown parameters. |
| **Function** | What the system should allow, support, develop, compensate for, or preserve as a human function. |
| **Requirement** | Verifiable wording, context of application, constraints, priority, and sufficiency criterion. |
| **Decision** | Alternatives considered, selected option, reason for choosing it, trade-offs, and residual risks. |
| **Verification** | Method, conditions, participants, data, outcome, departures from expectations, and limits on what can be concluded. |
| **Responsibility and version** | Object owner, person approving the decision, status, version, date, dependent materials, and trigger for reconsideration. |

Give each element of the trace a stable designation or unambiguous reference. A link records its direction and the type of relationship: a requirement derives from a function, a decision implements a requirement, verification assesses a criterion, and an outcome supports, limits, or refutes an assumption. Identify links that depend on assumptions explicitly and distinguish them from supported requirements.

The minimum trace must support four operations. First, trace a decision back to the reason for it. Second, trace a requirement forward to implementation and verification. Third, identify how changing one object affects dependent elements. Fourth, identify who owns an open question. A compact table may suffice for a low-risk local project. A complex or regulated system will need specialized requirements, configuration, and version management. HND requires these operations and leaves software selection to the project.

Changes in the status of each element are managed explicitly: proposed, accepted, implemented, verified, limited, rejected, or superseded. Retain the earlier trace where it is needed to explain the current state, verify it again, or analyze a failure. When teams work in parallel, record which version of the system boundary, requirement, and design decision each party used.

Design decision records are needed when a choice affects several requirements, creates a new dependency, transfers costs, constrains recovery, or reallocates authority. Record the decision, rejected alternatives, material assumptions, and conditions under which the decision ceases to be valid. This is especially important for automated and AI components, where a change in model, data, autonomy mode, or human verification can affect system properties without an obvious change in its outward form.

Maintain traceability across versions. A change to the system boundary, life context, regulatory constraint, mechanism, requirement, or decision triggers impact analysis. It identifies which related elements lose their evidential support, which checks must be repeated, and who receives the decision. Elements outside the scope of the change can be preserved. This approach supports local updates while retaining verified parts of the project and a visible record of each change.

When transferring an outcome, give the receiving party the final specification together with its context and boundaries, functions and requirements, decision records, open uncertainties, standards and tools applied, verification results, residual risks, and conditions for return. Research receives the question and material that could change the design decision. Development receives the accepted specification and verification criteria. HNF Program receives the local outcome, dependencies, and the program-level question. Material returning to HND identifies the element of the trace that it clarifies or prompts the team to reconsider.

Appendix 6 presents these requirements as a traceability matrix. A table, requirements management system, decision log, or other compatible format may implement the matrix. Select a tool suited to the scale, criticality, and team workflow.

A completed trace allows the team to verify the provenance of a decision, check the consistency of its transitions, manage changes, and transfer responsibility for the outcome. Evidence from the activity itself is needed to verify a human-native effect. The next section turns to the events and conditions that initiate a specific HND design cycle.

## 3. Triggers for Starting Design Work

An observable event, a change in conditions, or an accountable decision that calls for examining the architecture of human activity starts the HND design cycle. A **trigger** records why the issue needs attention now and opens an entry checkpoint with an owner for the initial problem formulation. It provides grounds for starting the work. Subsequent checks establish whether there is a design problem, what mechanism accounts for it, and what solution is appropriate.

A project may have several related triggers. Introducing a technology can simultaneously redistribute roles, raise the cost of error, and create a regulatory constraint. Record the combination of conditions affecting the scope and criticality of the work.

| Type of Trigger | Possible Signals | What to Establish at Entry |
|---|---|---|
| **Creation of a new system or environment** | A new product, space, process, service, organizational arrangement, or class of use. | What activity should become possible, for whom and in which context, and who owns the initial decision. |
| **Significant change to an existing system** | A new function, mode of autonomy, data source, scale, participant group, interaction channel, or operating condition. | Which properties and dependencies change, what must be retained, and which checks lose their validity. |
| **Repeated failure or persistent difficulty** | Errors, overload, loss of context, workarounds, delays, abandonment, breakdowns in coordination, or inability to recover. | Where the signal appears, how reproducible it is, who is affected, and whether it reflects a wider system-level cause. |
| **Transfer of cost or risk** | A local speed improvement creates additional verification, load, dependence, training, maintenance, or responsibility elsewhere in the system. | Between which participants, stages, and time horizons the cost moves and who actually bears it. |
| **New regulatory, ethical, or safety constraint** | A change in requirements, an identified conflict of interest, increased criticality, a new oversight duty, or an obligation to protect a vulnerable group. | Which solution becomes unacceptable, what authority and evidence are required, and who determines sufficiency. |
| **Change in life context or functional profile** | A transition between life stages or a change in independence, condition, mediation, care arrangement, learning, recovery, or everyday activity. | Which functions the environment must help develop, support, temporarily compensate for, or preserve as human functions. |
| **Existing solution, technology, or concept that needs verification** | A request to introduce a platform, automation, AI, a type of interface, a spatial arrangement, or an organizational template. | What problem the solution is expected to address, which alternatives were excluded prematurely, and under what conditions the solution could be accepted or rejected. |

Record the trigger in a minimum entry record. Include the source of the signal, affected activity and life context, known participants, urgency, preliminary cost of error, available materials, owner of the next decision, and list of uncertainties. For a recurring signal, specify when it occurs, its frequency, and known exceptions where possible. For a planned change, record the system version, dependent elements, and the point after which previous verification is insufficient.

Record any AI used in the system under design or in the design work at the trigger stage. The cross-cutting AI provisions apply before requirements are formulated. Define AI's role, limits on autonomy, method for human verification, artifact provenance, and conditions for returning control to a human. The presence of AI changes the questions and the evidence needed while the underlying design problem still requires its own formulation.

After recording the trigger, select the next route. By default, proceed to the design problem check in Section 3.1. If there is insufficient evidence to link the signal to the system under design, formulate a research question. If several initiatives need coordination or a program priority must change, refer the question to HNF Program and retain the local design owner. Development may proceed under an accepted, unchanged specification. Any change in scope, criticality, or conditions returns the task to HND.

The entry checkpoint is complete when the trigger is stated separately from any proposed solution, someone owns problem formulation, affected contexts and known constraints are recorded, and the selected route has an explicit rationale. The next step is to establish whether the initial signal represents a design problem and where to draw the boundary of the system to be diagnosed.

### 3.1. Checking the Design Problem, Target State, and System Boundary

The trigger starts the work. The initial request may be a client preference, an observed symptom, a target metric, or a proposed solution. HND requires the team to turn that material into a verifiable description of a mismatch between the **required activity or outcome** and what the current system allows people to do under the stated conditions.

A design problem has five linked elements:

1. the activity or outcome that must be supported, changed, or protected.
2. the participants and life context in which the mismatch occurs.
3. the observable starting state and the consequences of leaving it as it is.
4. the conditions, constraints, and proposed mechanisms still to be checked.
5. the system boundary within which design changes can be considered.

Check whether the initial formulation includes these elements or substitutes a common kind of request for the design problem.

| Initial Request | Why It Is Insufficient | How to Reframe It |
|---|---|---|
| "Make it easier, more modern, or more engaging." | The preference leaves the required activity, affected function, and sufficiency criterion unspecified. | Identify where participants lose orientation, comprehension, ability to act, recoverability, or independent control. |
| "Users make mistakes, leave, or work slowly." | This is a symptom or indicator. The cause may lie in the task, data, roles, environment, training, or an adjacent system. | Describe the specific activity, the conditions under which the issue arises, its variation, consequences, and alternative explanations. |
| "We need a chatbot, dashboard, automation, or a new layout." | A solution has been selected before checking the problem and alternatives. | Record the solution as a candidate and identify the function it should provide. |
| "We need to increase this metric by a given amount." | The number leaves the human or system outcome and the cost of the improvement unclear. | Specify the outcome profile, constraints, unacceptable cost transfers, and method for verifying it in activity. |

Describe the **starting state** as specifically as the available material permits. Record the current configuration of people, rules, technical components, and environment. Include action sequences, known workarounds, the frequency and conditions of the signal, affected groups, and available data with their limits. Keep missing measurements visible. Give an unknown parameter a status, an owner, and a decision: observe, investigate, accept as a temporary assumption, or exclude from the current scope.

Define the **target state** in terms of required system capabilities and activity conditions. Specify what a person or distributed cognitive system must be able to do, which functions must be retained, what must become recoverable, verifiable, or transferable, and which kinds of dependence, replacement, or risk are unacceptable. Record where improvement must preserve properties in another part of the system. For example, evaluate speed gains together with any loss of verifiability, independence, safety, or ability to reconstruct how work proceeded.

The statement of the problem includes parties beyond direct users. The stakeholder map covers participants, those affected by the consequences, operators, support specialists, developers, data owners, people authorized to stop the system, and anyone who takes on maintenance or responsibility. Check that formal responsibility matches actual authority, access to information, and ability to influence the outcome.

The **cost of error** determines the depth of subsequent diagnosis and verification. Consider immediate harm, reversibility, the number of people affected, the duration of consequences, detectability, dependence on intermediaries, and cumulative effects. A rare event can be critical, and a frequent local difficulty does not automatically take priority over a rare irreversible event. HND leaves the choice of scale open but requires an explicit rationale for the level of attention given to each risk.

The system boundary defines the system in focus, its surrounding environment, and the interfaces through which they interact. Cover at least the following dimensions:

| Boundary Dimension | What to Record |
|---|---|
| **Object and activity** | The product, process, space, organizational arrangement, or combination being designed, and the start and end of the activity in scope. |
| **Participants and roles** | People, groups, AI, and other technical components. Include authority, dependencies, intermediaries, and responsibility. |
| **Environmental layers** | The physical, digital, informational, social, organizational, and regulatory layers. |
| **Interfaces** | Exchanges of data, material, decisions, control, and responsibility with adjacent systems. |
| **Life cycle and time** | Creation, adoption, everyday use, maintenance, failure, recovery, and completion. Include short-term and cumulative consequences. |
| **Exclusions and assumptions** | What is deliberately outside scope, why that is acceptable, and what would require expanding the boundary. |

Maintain versions of the system boundary. Reconsider it if a newly identified mechanism, transfer of costs, new participant group, or change in conditions makes the previous boundary inadequate. Record the rationale, affected requirements, and decision owner for each change. Keep the boundary broad enough to identify any load, risk, or degradation shifted to an adjacent part of the system by a local improvement.

An existing solution can remain in the record as a hypothesis. Before selecting it, verify its connection to the required function and compare it with alternatives. Likewise, record the owner and scope of any client requirement, regulation, or standard. The activity and system boundary still require their own description.

Proceed to diagnosis in Section 4 when the minimum formulation package is ready:

- a verifiable description of the problem that keeps the choice of solution open.
- the starting and target states.
- participants, stakeholders, and decision owners.
- the initial system boundary, interfaces, exclusions, and assumptions.
- cost of error, critical constraints, and time horizon.
- known data, alternative explanations, and open questions.
- a record of AI's role and early activation of the applicable cross-cutting provisions.
- a routing decision: HND diagnosis, research, program coordination, or closure of an unfounded problem formulation.

When this package cannot be assembled, pause design detailing and formulate a question whose answer could change the way the problem is framed. Assign someone to obtain the evidence and retain the route back to design. The accepted formulation becomes the input for diagnosing the required cognitive work, mechanisms, and operating conditions. The team can reconsider it after diagnosis before accepting a final specification.

## 4. Diagnosing Required Cognitive Work, Mechanisms, and Operating Conditions

After checking the design problem, HND moves from the general mismatch to the activity the system must support. Diagnosis establishes **who acts, what must be done and under what conditions, through which hypothesized mechanisms the architecture affects the activity, and where cognitive costs arise**. This stage precedes the selection of functions, requirements, and solutions. Merely identifying a technology, interface, space, procedure, or organizational model leaves its expected effect unexplained.

### Unit of Analysis

The unit of analysis may be one person or a distributed cognitive system: a temporary or enduring configuration of people, roles, technical components, documents, rules, and external supports that jointly enable an activity. The boundary of the analysis depends on the observable contribution of each element to the work. An element belongs within that boundary when its state, availability, or design changes how the situation is perceived, information is retained and retrieved, work is coordinated, actions are taken, results are verified, or work is resumed.

The scope of the unit of analysis must fit the problem. For individual action, it may encompass the person and the immediate environment. A care pathway, production operation, educational process, or collaborative design effort requires accounting for the distribution of knowledge, authority, and control among participants. When an outcome depends on who knows where the information is, who can change a decision, and who can spot an error, those relationships are part of the task's complexity.

### Required Activity and the Full Cycle

Diagnosis starts with the required activity, independent of any ready-made solution. Record the expected outcome, sequence and possible branches of actions, decision points, necessary data and external supports, participants, dependencies, signs of completion, and conditions for resuming after a failure. Identify separately which parts a person must perform, which the environment can support or perform, and where joint action is required.

In goal-directed intellectual work, the analysis covers the full cognitive cycle. This can include orientation to the situation, context recovery, building a working model, setting an immediate goal, planning, action, observing the outcome, verification, correction, transferring state, returning after a pause, and updating how one acts. The steps can recur, combine, or take place in parallel. Covering the full cycle extends design beyond the moment when a person enters a command, reads a screen, or completes a single step.

For play, recovery, entertainment, movement, domestic activities, and social activities, map the functions that matter in the respective context. These may include initiating action, open exploration, sensorimotor coordination, joint attention, switching modes, emotional regulation, the ability to stop, replenishing resources, or retaining the ability to choose independently. Across contexts, design asks what activity the environment supports and what consequences its architecture creates. The relevant cognitive operations vary between contexts.

### Mechanism Map

The design architecture can affect activity through several classes of mechanism. Diagnosis records these as testable hypotheses. Evidence for the effect of a particular solution comes from verification.

| Mechanism Class | What to Examine | Typical Diagnostic Question |
|---|---|---|
| **Orientation and attention management** | Visibility of state, ability to distinguish what matters, competing signals, and ability to stay on course | Does the participant understand where they are, what has changed, and what needs attention now? |
| **External memory and working model** | Retention of the goal, rationale, history, dependencies, and intermediate state | What does the participant have to retain or reconstruct without reliable external support? |
| **Constraints and opportunities for action** | Available actions, their consequences, reversibility, and prevention of erroneous steps | Which actions does the environment facilitate, hinder, conceal, or make irreversible? |
| **Feedback and verification** | Visibility of outcomes, signs of error, comparison with expectations, and availability of independent verification | Can a person determine whether the action was performed correctly and on what grounds? |
| **Coordination and distribution of knowledge** | Roles, authority, transfer of state, and beliefs about one another's competence | Who knows, who decides, who verifies, and how does the system preserve this distribution? |
| **Continuity and recovery** | Pauses, interruptions, failures, changes of participant, and re-entry | Can activity continue without fully reconstructing the context? |
| **Learning and change in ways of acting** | Refinement of the working model, skill development, and transfer to new conditions | Does the environment enable greater independence, or does it reinforce dependence on cues? |

<!-- visual-id: VIS-GLOBAL-8D6ED15DD8 -->
```mermaid
flowchart LR
    A[Required activity] --> B[Operating conditions]
    B --> C[Mechanism hypotheses]
    C --> D[Points of support and disruption]
    D --> E[Cognitive cost profile]
    E --> F[Functions and requirements for the next stage]
    D -. New data .-> C
    E -. Boundary change .-> A
```

### Verifiability of Diagnostic Conclusions

A diagnostic record distinguishes an observation, an interpretation, and a hypothesis about the mechanism. An observation records what happened under specific conditions: a participant missed a signal, searched again for information, handed off a task without its context, or could not recover its state. An interpretation connects the fact to a possible cause, such as competing signals, insufficient external records, or unclear allocation of authority. A hypothesis about the mechanism offers a testable explanation of how an architectural property affects the activity. This distinction prevents a single complaint or expert impression from becoming a requirement without further inquiry. For each significant hypothesis, record the alternative explanations, available data, conditions that could refute it, and whether observation, research, or a design experiment is needed.

### Operating Conditions

Assess a mechanism in the conditions in which activity takes place. The diagnostic map covers the physical, digital, informational, social, and organizational environment. It includes available devices and materials, role allocation, time constraints, interruption frequency, variation in data and rules, availability of assistance, mode of autonomy, and consequences of delay and error. In remote, hybrid, and distributed processes, record which information and authority pass between channels and participants and which are lost.

Describe operating conditions as a range of situations. Alongside routine operation, examine startup, high throughput, time pressure, changes of participant, partial unavailability of components, recovery after error, and completion. Differences in competence, state, frequency of use, reversibility, and cost of error receive separate profiles in Section 4.1. Here they are recorded as factors that may change how a proposed mechanism operates.

### Cognitive Cost Profile

Cognitive cost has multiple components. They may include orientation and entry into activity, context reconstruction, retention of dependencies, information search and comparison, and switching. They may also include coordination, verification, correction, state transfer, recovery after a pause, learning a new way to act, and later reworking the result. Reducing one component can increase another. A local speed gain may shift load to verification, maintenance, another participant, or a later stage.

HND treats the components as a profile with task-specific priorities. For each task, establish which costs are critical, who bears them, when they emerge, and how they relate to the target state. Some of the effort observed may be necessary for understanding, skill development, responsible decision-making, physical activity, or independent control. A cost becomes a design problem if it serves no required function, results from a gap in the architecture, or is shifted disproportionately onto a person or another participant.

### Diagnostic Outcome

This stage produces a diagnostic package:

- a defined unit of analysis and rationale for its boundary.
- a map of the required activity, participants, decisions, data, and external supports.
- a description of operating conditions and exceptional modes.
- a map of proposed mechanisms with supporting data and uncertainties indicated.
- a profile of the points of support and disruption and of the components of cognitive cost.
- a list of questions that could change the problem formulation and the owners responsible for obtaining evidence.
- a trace back to the initial problem and target state.

Diagnosis is sufficient to proceed when the requirements are still open and the team can explain **which activity must be supported, which mechanisms in the existing architecture hinder or support it, and which differences in conditions could alter the conclusion**. The next step is to profile use, complexity, variability, and criticality. This identifies which configurations of people and conditions call for different requirements and which differences have no bearing on design.

### 4.1. Profiles of Use, Complexity, Variability, and Criticality

The same architecture can be acceptable for an infrequent, reversible action and unacceptable for prolonged, critical, or dependent activity. HND therefore develops a **use profile**, a description of the combination of person or distributed cognitive system, required activity, conditions, timing, and cost of error. The profile is used to differentiate functions, requirements, and verification methods. It describes circumstances without assigning people to fixed types.

#### Functional Variability

Functional variability arises from the interaction of human capabilities, the nature of the activity, and environmental factors. Age in years, diagnosis, job title, or formal category alone provides insufficient information to select appropriate design support. Two participants in the same demographic group may differ in competence, familiarity with the system, sensory and motor capabilities, language, current state, access to help, and authority. The same person may also act differently in familiar and unfamiliar processes, in a calm or overloaded state, and independently or through an intermediary.

The profile therefore records observed or reasonably assumed conditions of activity. When data are insufficient, develop alternative scenarios and check whether the solution holds up across a range of conditions.

| Profile Dimension | What to Describe | How It May Change the Design Requirement |
|---|---|---|
| **Competence and familiarity** | Domain knowledge, system experience, understanding of consequences, and ability to verify results independently | Amount of orientation support, presentation density, access to explanations, and availability of a faster expert mode |
| **Accessibility and functional capabilities** | Sensory, motor, speech, cognitive, and communication conditions and available assistive tools | Alternative channels, acceptable pace, element sizes and placement, and methods for input, confirmation, and obtaining help |
| **Current state** | Fatigue, stress, pain, time pressure, arousal, distraction, or recovery from exertion | Less competition among signals, additional confirmation, the ability to pause or resume safely, or transfer to another participant |
| **Frequency and duration** | One-time, occasional, regular, or continuous use, session duration, and the overall life cycle | Balance of learning and cues, entry cost, resistance to accumulated load, and ways of retaining skills |
| **Complexity and variability** | Number of dependencies and participants, variation in routes, pace of change in data and rules, and uncertainty | Extent of external state records, navigation structure, version management, and need for joint verification |
| **Reversibility and cost of error** | Ability to detect, undo, and correct actions and the consequences for the person, other participants, and the system | Confirmation, separation of authority, logging, a fallback route, and required verification rigor |
| **Dependence on intermediaries** | Need for an adult, specialist, interpreter, operator, caregiver, or automated agent to take part | Allocation of visibility and authority, support for joint decisions, and protection against concealed substitution of the primary participant's choices |
| **Access context** | Physical environment, device, communication channel, noise, lighting, movement, privacy, and availability of support | Presentation method, acceptable volume of information, offline operation, and ability to withstand interruptions and channel changes |

#### Criticality and Mode of Support

Criticality depends on the consequences of an error, its detectability, reversibility, time available for correction, and number of affected participants. An everyday process can be critical for a person who depends on it, while a professional operation can remain low-risk when fully reversible and subject to independent verification. At minimum, the profile must distinguish routine action, a difficult or rare scenario, error, component failure, and recovery.

Match support to competence and conditions. A novice may need explanation, safe practice, and step-by-step orientation. An experienced participant may need denser presentation, a shorter route, and access to the rationale. When the cost of error is high, support should strengthen verifiability and recoverability, including where confirmation prompts would add time without much protection. When cues or automation remove a function a person needs to retain, define when the support appears, how it is withdrawn, and how it can be bypassed.

#### Limits of Personalization

Adaptation is acceptable when its basis is transparent, the participant can change the mode, and the system makes significant limitations visible. Continuous profiling is optional in HND. Inferring sensitive characteristics from indirect data requires separate legal and ethical grounds. For critical decisions, prefer explicit modes, verifiable settings, and designs that accommodate a range of conditions.

Record dependence on an intermediary separately. Mediation can provide necessary support, and the architecture must show whose interests and authority are represented, who sees the consequences, and whether the primary participant can express a preference, stop an action, or access an alternative channel. For children, people with limited independence, and care contexts, include this question in the check of applicability across human development and life contexts.

#### Profiling Outcome

Profiling produces a set of profiles that captures relevant differences across scenarios. For each, record:

- important parameters of competence, current state, and accessibility.
- mode, frequency, duration, and context of use.
- complexity, variability, and dependence on other participants.
- cost of error, detectability, and reversibility.
- required degree of independence and acceptable mediation.
- uncertainties and conditions that call for revisiting the profile.

A profile is ready when its distinctions are linked to specific functions and future verification. If the design concerns development of a function, a transition between life stages, prolonged replacement of human activity, free play, recovery, dependence on adults, or a cumulative environmental effect, it must be checked for applicability across human development and life contexts. In other cases use the profiles to select the design object, relevant functions, and requirements.

### 4.2. Ontogenetic Applicability and Applicability across Life Contexts

Ontogenetic applicability requires checking the design solution against the human life course. It applies to all HND objects: products, processes, interfaces, physical and digital environments, organizational arrangements, and institutional procedures. It covers development, learning, and work, as well as play, entertainment, recovery, everyday life, movement, socialization, care, and participation in public life.

This check applies throughout the life course and concerns the full design environment. It establishes how the environment helps develop, maintain, compensate for, or replace human functions, and what happens with repeated exposure. The requirement covers early preschool years, adolescence, adulthood, temporary dependence, functional limitations, and later stages of life.

#### Minimum Unit of Analysis

Chronological age helps establish the range of applicability. People of the same age differ in language and symbolic development, ability to regulate attention and behavior, sensory and motor capabilities, independence, experience, state, and access to support. Design requirements therefore depend on a unit of analysis that combines:

```text
developmental or life-course stage
× current functional profile
× life context
× layer of the environment under design
× mode and duration of exposure
× social mediation
× time horizon of the outcome
```

The life-course stage determines the questions relevant to a period of development or change in functions. The functional profile indicates what the person can do independently, what is still developing, what is temporarily difficult, and what support is available. Life context determines the meaning of an action: the same operation may serve a learning, play, recovery, everyday, or social function. The environmental layer shows where the design affects the person: in physical space, sensory organization, information representation, interaction sequence, allocation of social roles, timing, algorithmic control, the organization, or the economic model. The mode of exposure describes frequency, duration, intensity, repetition, and ability to stop. Mediation records the involvement of family and others close to the person, educators, specialists, colleagues, and institutions. The time horizon connects the immediate outcome to transfer, cumulative effects, and possible loss of independence.

<!-- visual-id: VIS-GLOBAL-A2D33022D3 -->
```mermaid
flowchart LR
    A["Life stage and functional profile"] --> B["Life context"]
    B --> C["Function: development / maintenance / compensation / replacement"]
    C --> D["Environmental layer and mode of exposure"]
    D --> E["Mediation and allocation of responsibility"]
    E --> F["Immediate and cumulative outcomes"]
    F --> G["Requirements, constraints, and verification"]
```

#### How the Environment Relates to a Human Function

HND distinguishes four modes. **Development** means that the function is emerging and the person needs practice performing it independently. **Maintenance** concerns an established function whose expression the environment enables under particular conditions. **Compensation** reduces the effects of a temporary or lasting limitation and broadens participation. **Replacement** transfers performance of the function to another person, an organization, or a technical system.

Safety, accessibility, or inability to perform the action independently can justify replacement. Whether it is acceptable depends on its purpose, reversibility, and cost of error. Particular care is required when the environment performs an operation a person still needs to learn, or when compensation unnecessarily takes away their remaining ability to participate in an action or decision. For each significant function, record the required mode, limits of support, conditions for reducing or disabling it, a manual or alternative route, and a way to check independent transfer.

Success within a supporting system establishes performance under that support. To verify that a person has developed the skill, assess whether they can reproduce it with fewer cues, in a different context, or after a break. When support needs to remain in place, record that it is deliberate compensation, with an owner, maintenance conditions, and a safe course of action if the support fails.

#### Life Contexts

The ontogenetic check examines actual use contexts in addition to the product category.

| Context | Main Design Question |
|---|---|
| Care, safety, and emotional support | Does the environment allow people to notice a person's state, obtain responsive help, and preserve predictability while maintaining necessary human interaction? |
| Free play, exploration, and creativity | Can a person choose the goal, rules, pace, and outcome, change the scenario, and experience unstructured time? |
| Learning and acquiring ways to act | What operation must the person perform, which support is temporary, and how will independent transfer beyond the learning setting be checked? |
| Entertainment and media consumption | How are attention retention, rewards, personalization, and ending the interaction designed? What does regular use displace? |
| Rest, relief, and recovery | Does the environment restore the ability to self-regulate and act? Could a new stream of stimuli merely distract from signs of overload? |
| Everyday life and self-care | Does the environment help people learn sequence, causes, and consequences? Can they act without continuous cues and recover after an error? |
| Movement, embodiment, and sensory experience | Are opportunities for movement, exploration of space, material interaction, and accessible alternative ways to act retained? |
| Socialization, belonging, and communication | Does the environment support reciprocity, negotiation, shared rules, and the ability to challenge a role, status, or automated decision? |
| Work, creation, and contribution | Can the person see the connection between intent, action, and result? Are authorship and growth in competence retained, and is authority proportionate to responsibility? |
| Transitions and rhythms | Does the design allow preparation for starting and stopping, pauses, context retention, and alignment with sleep, study, work, and recovery? |
| Health, treatment, and support for limitations | Can the person understand what is happening, take part in the decision, express consent or refusal, and safely change the mode of support? |
| Consumption, choice, and economic behavior | Can people distinguish their own intentions from suggestions made by the environment? Can they compare options and decline, and are they protected against exploitation of limited ability to assess consequences? |
| Civic and institutional interaction | Are the grounds for the decision, rights, obligations, and appeal route understandable? Is participation available to people with different functional profiles? |

Contexts overlap. An entertainment product may affect sleep, communication, movement, and family coordination at the same time. An educational setting may also be a place for play, social comparison, care, and institutional assessment. A project therefore records the primary context, accompanying contexts, and transitions among them.

#### Preschool and Dependent Contexts

Beginning in early preschool years, people can interact consistently with voice, pictographic, and other pre-literate interfaces before they learn to read and write. The ability to perform an action in such an interface provides limited evidence of understanding its structure, judging the system's influence, or independently transferring the way of acting. Preschool environments require particular attention to joint attention, speech, sensorimotor experience, free play, imagination, emerging initiative, waiting, experiencing failure, and the change from shared to independent regulation.

For children and others who depend on support, outcomes extend beyond the direct user. The unit of analysis includes the person, people close to them or specialists, the technical environment, and the institution. The project must show who sets the mode, notices adverse effects, explains decisions, bears the cost of coordination, can stop the interaction, and is responsible for reconsideration. An improvement in a child's or patient's metric is insufficient if it shifts ongoing load to a parent, educator, or specialist without making that transfer visible, or if it deprives the primary participant of the ability to express preferences and gradually become more independent.

Preschool play and creativity should retain open outcomes. The environment can provide materials, conditions, and temporary support while leaving room for the child to set the goal and choose the next step. For initial learning, errors must remain visible and safe to retry. In everyday tasks, prompts must be designed so they can be withdrawn. For entertainment and calming activities, provide a clear ending, a low-stimulation alternative, and the option to move, talk, play freely, or sleep without the system artificially prolonging the stream.

#### Mode of Exposure, Cumulative Effects, and Displacement

Assess the ease of an individual action alongside the pattern of use. For an environment used regularly, record the age at first sustained contact, frequency of use, duration of each episode and of the overall period of use, intensity of stimuli, degree of personalization, predictability of rewards, ability to stop, availability of alternatives, and social support. Record which activities might be displaced: sleep, movement, free play, in-person communication, independent activity, learning, or recovery.

Perceived relief, high engagement, or prolonged use provide insufficient grounds on their own for treating relief or entertainment as recovery. A restorative outcome reduces excessive stimulation, restores the ability to regulate one's state, and allows the interaction to end. A stream that distracts a person from overload while sustaining arousal constitutes a distinct type of exposure and requires its own verification.

When an economic or algorithmic model optimizes for attention retention, record that objective in the exposure profile and refer it to the cross-cutting workstreams covering algorithmic influence, roles, and constraints. Return frequency, time spent, and intensity of response can reflect the environment owner's objective. Separately verify benefit, voluntariness, and alignment with the person's interests. The exposure profile must show which indicators are optimized, who benefits from continued interaction, and which questions need a separate normative decision and verification.

#### Outcome of the Ontogenetic Check

The check produces an applicability profile used to define functions, requirements, acceptance criteria, and design options. For each significant group and context, record:

- life-course stage and current functional profile.
- primary activity and accompanying life contexts.
- functions in development, maintenance, compensation, and replacement modes.
- affected environmental layers and exposure profile.
- involvement of people close to the participant, specialists, technical components, and institutions.
- required independence, acceptable mediation, and an alternative route.
- expected immediate outcome, cumulative risks, and displaced activities.
- conditions for reducing support, verifying transfer, and reconsidering the design.
- excluded groups and limits on the applicability of conclusions.

Appendix 7 contains the complete multilevel matrices. The related ontogenetic projection details life stages, domain scenarios, and methods for longitudinal verification. The universal workstream sets the required questions and minimum outcome. Age thresholds, screen time limits, prescribed tools, and sector procedures are determined where they apply. Once the profile is recorded, translate the identified mechanisms and constraints into functions, requirements, acceptance criteria, and design options that can be compared.

## 5. Selecting the Design Object, System Boundaries, Functions, and Requirements

Diagnosis provides the basis for design while the choice of what to change remains open. The same mechanism can involve physical conditions, information representation, sequence of actions, role allocation, timing, or an algorithmic component. The path to a solution therefore starts by identifying the **system of interest**, its boundaries, affected objects, and the required functions. Until then, any particular component, interface, procedure, or technology remains a candidate.

### System of Interest and Its Boundary

The system of interest is the smallest cohesive system in which the design problem, mechanism, human activity, proposed change, and verifiable outcome can be linked. It may include a product, workstation, room, pathway, service, organizational process, set of roles, digital or physical component, or a combination of these. Draw the boundary along the actual relationships through which outcomes, load, and risk arise. Administrative ownership and the team's convenience provide supplementary organizational information.

For each boundary, record:

- the participants and roles whose activity is in scope.
- physical, digital, informational, temporal, and organizational components.
- interfaces with external systems, institutions, and people.
- inputs, outputs, states, and significant transitions.
- decisions and consequences that stay within the boundary or pass outside it.
- dependencies that the team must account for even though it does not control them.
- groups and contexts for which the boundary may work differently.

If a change makes action easier within one component while shifting coordination, verification, waiting, or risk to another role, widen the boundary to encompass that transfer. If the boundary covers the entire domain and prevents requirements from being linked to an identifiable object and owner, it is too broad. A multilevel model can place a local design object within a wider operating system and record the interfaces between the levels separately.

### Object and Level of Design Intervention

A design object has properties that can be changed deliberately and verified. HND can address several connected layers:

| Layer | Examples of Design Objects | Typical Focus of Change |
|---|---|---|
| Physical and spatial | A workstation, room, pathway, or equipment | Accessibility, location, visibility, sensory and motor arrangement |
| Information and how it is represented | A document, diagram, card, signal, or state model | Context, structure, provenance, constraints, and forms of representation |
| Interaction and process | An action sequence, transition, scenario, or procedure | Initiation, choice, feedback, error, recovery, and completion |
| Social and organizational | Roles, authority, coordination, or transfer of outcomes | Shared state, responsibility, escalation, and allocation of load |
| Temporal | Rhythm, queue, pause, decision window, or use pattern | Pace, duration, interruption, return, and cumulative exposure |
| Algorithmic | An automated rule, model, recommendation system, or control system | Authority, data, explainability of outcomes, verification, reversal, and control |

Use the table to select where to intervene. A complex project may change several layers. Each needs its own functions, requirements, owner, and verification method. One layer can compensate for a shortcoming in another if the transferred cost and residual risk are made explicit.

### From Mechanism to Required Function

A mechanism explains why specific conditions give rise to a difficulty, support, or risk. A **required function** specifies what the system under design must provide to change that interaction in an acceptable direction. Express it independently of the implementation or the form of an interface or component.

<!-- visual-id: VIS-GLOBAL-1229360482 -->
```mermaid
flowchart LR
    A["Mechanism or condition"] --> B["Required human activity"]
    B --> C["Function of the system under design"]
    C --> D["Requirement and constraint"]
    D --> E["Verification criterion"]
    E --> F["Alternative solutions"]
    F --> G["Design decision after verification"]
```

For example, loss of context after an interruption may call for a state recovery function. The requirement would be to retain enough context to continue and present it in an accessible form. Alternatives could involve different records, displays, or organizational processes for transferring information. The risk of an erroneous automated decision may call for substantive verification and rerouting. The way to implement those functions depends on the domain, cost of error, and participants' authority.

Check the transition from mechanism to function with three questions:

1. Does the function serve the required activity, beyond making a component easier to use?
2. Can it be implemented in several ways?
3. Can it be verified independently of assuming the selected solution is already correct?

A negative answer to the second question suggests the wording already specifies a solution. If a function cannot be verified, identify the observable outcome and conditions of use more precisely. General values such as simplicity, intuitiveness, or efficiency provide insufficient detail.

### Requirement, Constraint, and Acceptance Criterion

A **requirement** defines a necessary system property, behavior, or capability under specified conditions. A **constraint** sets a limit on admissible solutions in terms of risk, legal or ethical conditions, accessibility, resources, compatibility, reversibility, time horizon, or unacceptable cost transfer. An **acceptance criterion** identifies the observation, test, analysis, or attestation that will establish whether a requirement has been met under the stated conditions.

Every significant requirement must include at least:

- the object and function to which it applies.
- the group, role, or configuration of the distributed cognitive system.
- operating conditions and exceptions.
- the expected result or acceptable limit.
- verification method and observation horizon.
- owners of the requirement and acceptance decision.
- rationale, version, and links to design decisions.
- residual uncertainty and conditions for reconsideration.

Numerical thresholds are warranted when supported by a domain standard, an observed risk, comparison with the starting state, or a particular decision. A requirement without a numerical threshold is verifiable when it specifies the conditions, observable behavior, and decision to take based on the verification outcome.

Keep the following distinct:

- **function**: what the system must provide.
- **requirement**: a verifiable property necessary under particular conditions.
- **solution**: how the requirement is implemented.
- **pattern or tool**: a reusable implementation or way of working.
- **metric**: a method for collecting data.
- **criterion**: a rule for interpreting data to make a design decision.

Blurring these distinctions can silently lock in a solution, hinder comparison of alternatives, and reduce verification to a formality.

### Defining Requirements and Working with Alternatives

Derive requirements from the actual project profile. They can cover representation and comprehension, action and feedback, recovery, learning and transfer, collaborative activity, safety, privacy, accessibility, roles, life stage, and cumulative exposure. In universal HND, these families identify the questions to ask and the connections to trace. Domain projections and applicable standards specify particular norms and procedures.

Record alternatives before selecting an implementation. A critical decision requires enough options to reveal whether the original idea was accepted without comparison. A low-risk local change may need only a brief record of the alternatives and reasons for selecting one. If there is no viable alternative, state the reason, such as compatibility, a mandatory standard, or constraints imposed by a legacy system. Verify residual risk and any compensatory measures in these cases as well.

The result is a traceable package:

```text
system of interest
→ boundary and interfaces
→ object and level of intervention
→ required functions
→ requirements and constraints
→ verification criteria
→ alternatives and open questions
```

Use this package to design representation, action, feedback, continuity, collaboration, integration, and cross-cutting constraints. It provides a common contract that links each decision to a mechanism, function, requirement, and verification method while leaving the architectural choice open.

## 6. Architecture of Representation, Orientation, and Comprehension

A person interacts with a system through the representations available to them of its state, structure, capabilities, and constraints. The representation may take the form of a digital interface, spatial arrangement, document, equipment signal, specialist explanation, control panel, or a shared view of the workflow. Its purpose is to help people build a **sufficiently accurate working model** for their current role and decision without requiring full knowledge of the system's inner workings.

The architecture of representation is an engineering layer. It determines what context people can access, which relationships they can see, how they distinguish facts, assessments, and assumptions, where they can spot changes and limitations, and how well they can judge their own understanding before taking significant action.

### Layers of the Working Model

Representation needs to answer several distinct questions. A single indicator, screen, or instruction is insufficient.

| Layer | User Question | Design Function |
|---|---|---|
| Context and position | Where am I, and what task, role, and stage does this state refer to? | Orientation within the boundary and current process |
| Structure | What elements make up the object, and how are they connected? | Building a coherent model at an appropriate level of detail |
| Dynamics | What has changed, what is happening now, and what is expected next? | Understanding temporal relationships and transitions |
| Causal grounds | Which factors determined the outcome or the recommendation offered? | Checking the explanation and alternative interpretations |
| Provenance and status | Where did the data come from, who changed them and when, and which version applies? | Assessing reliability, currency, and responsibility |
| Constraints and uncertainty | What does the system lack information about, where does the conclusion cease to apply, and what needs verification? | Metacognitive calibration and prevention of false confidence |
| Available possibilities | What actions are permitted, and what conditions and consequences are associated with them? | Moving to the architecture of action while retaining ownership of the decision |

The depth needed in each layer depends on the person's role and the cost of error. A critical system operator, a child in a play environment, a visitor to a public space, and a specialist verifying an AI artifact need different amounts of information. A concise representation must still include what people need to make a considered choice, verify a result, or decline to act.

<!-- visual-id: VIS-GLOBAL-391F9B2809 -->
```mermaid
flowchart TB
    A["Context and position"] --> B["Structure and relationships"]
    B --> C["Dynamics and changes"]
    C --> D["Provenance and grounds"]
    D --> E["Constraints and uncertainty"]
    E --> F["Available possibilities and consequences"]
    F --> G["Calibrated working model"]
```

### Simplification without Concealing Complexity

Human-native architecture reduces the excess cost of orientation and reconstruction while keeping the complexity of the system visible where it matters. Distinguish **reducing unnecessary complexity in the representation** from **concealing real complexity in the decision**.

Acceptable simplification:

- removes repetitive or irrelevant detail.
- groups elements by meaning and task.
- provides access to the rationale and constraints.
- shows exceptions and the way to a more detailed level.
- preserves meaning and uncertainty.

Complexity is concealed when smooth interaction masks the cost of error, an external dependency, a disputed basis, irreversibility, or the need for qualified verification. Speed, perceived ease, and the absence of questions each offer limited evidence of understanding. The design should enable people to judge when their working model is sufficient and when to stop, obtain more context, or refer the decision to another role.

Progressive disclosure is appropriate when critical constraints remain visible even if a person never opens the next layer. Information about high costs of error, irreversibility, conflicts of interest, automated provenance, or incomplete data must appear where it affects a decision. Reference material can provide further detail.

### Provenance, Versions, and Applicability Limits

When a representation affects a significant action, enough information must be available to verify its status. The necessary detail depends on role, risk, and ability to verify the result independently.

Minimum information may include:

- the source of the data or outcome.
- when it was obtained and how current it is.
- the version of the model, rule, document, or configuration.
- the author, owner, or accountable party.
- transformations applied and significant assumptions.
- known constraints and excluded cases.
- how to clarify, challenge, or correct it.

For a representation generated by AI or transformed automatically, provenance requires distinguishing between source data, machine output, human edits, and the decision adopted. Section 15 specifies the full requirements for AI components. The representation must keep these statuses distinguishable in the working model.

### Multiple Forms of Representation

Different functional profiles and contexts require different ways to access the same content. Text, diagrams, spatial cues, sound, tactile signals, examples, step-by-step explanations, or interactive representations can support different operations. Multiple forms are useful when they preserve equivalent meanings, support switching between levels, and reduce the burden of the information presented.

During design, check:

- how well the form supports the required activity.
- whether people can distinguish primary information, secondary information, and exceptions.
- accessibility across sensory, motor, language, and cognitive profiles.
- context retention when switching forms or devices.
- compatibility among representations used by different roles.
- the risk that visually persuasive presentation will be taken as evidence.
- whether people can use the representation without external prompting where independent action is required.

For children and people developing a function, assess the form of representation together with its role. It may support joint attention and learning the structure or routinely perform orientation for the person. Scaffolding must have conditions for withdrawal. The provisions on continuity, learning, and ontogenetic applicability give detailed requirements for reducing support and transferring skills.

### Self-Regulation and Metacognitive Calibration

Representation supports self-regulation when it lets a person understand the current state, notice changes in load, plan the next step, align confidence with available evidence, and change how they act in time. This may require visible stage boundaries, indications of unfinished work, an understandable estimate of scope, a distinction between required and optional material, and signs of obsolescence or contradiction.

The architecture must preserve self-regulation when it supplies external guidance. Assess signals, recommendations, and cues by whether they help people build and maintain a working model or foster dependence on continuous guidance. An absence of errors within the system is insufficient when people cannot understand the state, explain a decision, or recover how they were working without it.

### Verifying the Architecture of Representation

Verification of comprehension depends on the functions involved and their risk. It may include observing orientation, reconstructing structure and causes, distinguishing statuses and versions, spotting constraints, explaining the next action, working after a change in context, and identifying gaps in one's knowledge.

The result is a set of requirements for representation:

```text
context and position
+ structure and dynamics
+ provenance and status
+ constraints and uncertainty
+ accessible forms
+ conditions for calibrated comprehension
→ verifiable working model
```

The working model provides the basis for considered action. A representation is sufficient when a person or distributed cognitive system can use it to act, detect errors, verify, and change a decision.

## 7. Architecture of Action, Feedback, and Verification

A working model has design value when a person can connect an intention to an available action, observe the actual system response, verify the outcome, and change the course of work when necessary. The architecture of action includes controls, authority, time windows, physical accessibility, organizational procedures, automatic transitions, escalation routes, and ways to stop or recover a process.

Design action, feedback, and verification as a closed loop:

<!-- visual-id: VIS-GLOBAL-A6EA0125C7 -->
```mermaid
flowchart LR
    A["Intent and rationale"] --> B["Available action"]
    B --> C["System execution"]
    C --> D["Observable feedback"]
    D --> E["Verify outcome and consequences"]
    E --> F{"Is the outcome acceptable?"}
    F -- "Yes" --> G["Continue or complete"]
    F -- "No" --> H["Correct, cancel, roll back, or escalate"]
    H --> B
```

The cycle can take seconds, days, or several organizational stages. Its elements must remain connected even when an automated component executes the action and the consequences emerge later or elsewhere in the system.

### Linking Intent to Action

An available action must clearly show its purpose, conditions, and the object it affects. A person must be able to distinguish preparation, preview, confirmation, actual execution, and completion. In critical situations, controls that look alike must still let people distinguish a reversible local change from a decision with long-term consequences.

For each significant action, record:

- who may initiate, confirm, modify, and cancel it.
- the object and state it will affect.
- the prerequisites that must be met.
- the automatic actions that will follow.
- when the outcome will become observable.
- which consequences are reversible and for how long.
- where responsibility passes after execution.
- the alternative route if a component fails or a participant disagrees.

A button, command, or formal approval provides only part of the ability to act. Authority must be accompanied by access to necessary context, time to decide, competence, and a practical alternative route.

### Feedback as Information about State

Feedback must show that a command was received and convey actual state, outcome, and significant consequences. Acknowledgment of submission establishes receipt. An activity indicator communicates that work is underway. Completion, correctness, and safety need their own evidence.

The design distinguishes:

- **operational feedback**: the system recognizes the action and is executing it.
- **state feedback**: the object or process has entered a new state.
- **outcome feedback**: the required function was achieved under the stated conditions.
- **diagnostic feedback**: a deviation was detected and information for correction is available.
- **delayed feedback**: consequences that could not be assessed at the time of action have emerged.

The form and delay of feedback must fit the timing of the process. If consequences emerge later, the system preserves their link to the original action, owner, and rationale. If the outcome affects another role, confirm the transfer and shared state in the provisions for collaborative activity, roles, and responsibility.

### Error Detection and Local Verification

Errors are inevitable. Alongside prevention, the architecture must help people detect and locate discrepancies among intent, execution, and outcome, understand the available actions, and recover an acceptable state.

Verification within the action loop must answer at least these questions:

1. Was the selected action actually performed?
2. Did the intended object change, and were any other objects affected?
3. Was the required functional outcome achieved?
4. Are constraints, rights, and safety conditions still met?
5. Can the error be corrected before it becomes irreversible?

For low-risk action, a light local check is sufficient. Greater criticality requires more independent confirmation, more complete logs, stricter prerequisites, additional checkpoints, and stronger recovery. The verification process depends on the domain, cost of error, reversibility, and detectability of consequences.

Convenience, speed, and reported satisfaction each capture only part of whether an action was meaningful. Verification must address the function and actual outcome, including errors the user missed.

### Cancellation, Rollback, Stopping, and Recovery

Reversibility has several levels:

- declining before execution.
- canceling an action in progress.
- undoing the most recent change.
- rolling back an object or system to a verified state.
- safely stopping a process.
- switching to a manual or alternative route.
- recovering after a failure or erroneous decision.

In domains where full rollback is infeasible, identify the point of irreversibility, warn people before the action, and provide measures to limit the consequences. An undo control is effective only if it can restore the relevant state or responsibility.

Continuing after an interruption involves context recovery and skill transfer. The local architecture of action must let people stop, correct, or redirect action within the current decision.

### Actual Control and Critical Decisions

Actual control exists when a participant:

- can see the state and essential grounds.
- understands the available actions and consequences.
- has authority and time to intervene.
- can verify an automated outcome or another person's result.
- can reject, redirect, or stop an action.
- knows the recovery procedure and who is responsible for it;
- retains the competence needed to make a substantive decision.

A human role is meaningful only if it meets these conditions. Control remains nominal when a system produces outcomes faster than a person can verify them, hides the rationale, leaves only the option of confirming a ready-made choice, or makes refusal practically infeasible.

Section 15 applies to AI in the system or in the design work. Before accepting an action, establish the authority of automation, outcome provenance, and the means to verify independently, redirect, cancel, and recover. The subsections on AI as a system component and as a design tool specify the rules for data, roles, and the provisional status of AI artifacts.

A critical decision requires a separate profile: cost of error, affected people, reversibility, speed at which consequences develop, availability of independent verification, and conditions for a safe failure. Stronger controls should be proportionate to the risk and preserve participants' ability to notice consequential deviations.

The architecture must let participants report a condition missing from the accepted model, offer an alternative explanation, and initiate a review of the problem formulation. For a significant submission, define the recipient, available evidence, authority, and approach to consideration. Verification establishes whether such a submission can change the course of the decision.

### Outcome of the Architecture of Action

Design produces a traceable contract for action:

```text
intent and authority
→ available action and prerequisites
→ execution and observable state
→ feedback and verification of function
→ correction, cancellation, rollback, or escalation
→ recorded outcome and residual risk
```

The contract is ready when significant actions have an identified object, owner, before and after states, form of feedback, verification method, limit of reversibility, and route in the event of a deviation. Continuity over time requires preserving state through interruption and supporting return to the activity, withdrawal of temporary support, skill development, and verification of independent transfer.

## 8. Architecture of Continuity, Recovery, Learning, and Transfer

The architecture of continuity examines activity over time: before an interruption, at the point of stopping, on return, after a failure, when a participant changes, and when external support gives way to independent action. Its purpose is to preserve enough state for a person or distributed cognitive system to tell where the work stands, what has been established, what has been decided, what remains uncertain, and what action is permissible next. Continuity is essential in intellectual work, learning, everyday activities, recovery, care, play, the operation of physical objects, and other contexts in which the outcome depends on connections among episodes.

### Interruption and Return

An interruption becomes a design problem when continuing requires reconstructing the goal, structure, rationale, object state, or allocation of obligations. The cost of return can include rework, resuming incorrectly, losing the original intent, overlooking a constraint, abandoning the action, or relying on another participant to reconstruct context. The system under design must therefore distinguish at least current state, finished and unfinished actions, decisions already made, open questions, significant changes, and the next permissible step.

The form of the retained record depends on the activity and cost of error. One situation may require a visible state and a short note about the next action. Another may require a decision rationale, version of the source material, change history, accountable person, and residual risk. The universal framework requires defining a minimal package appropriate to the activity that allows work to resume without dangerous guesses or full reconstruction of the preceding process. The project selects a suitable log, interface, or recording format.

Returning must include renewed orientation. A person needs to distinguish the previous and current states, see what changed during the absence, check retained assumptions, and leave the previous route if necessary. Automatically restoring work while concealing changes can create false continuity: the work appears to continue even though the working model of the situation is out of date.

### Recoverability and Safe Continuation

Recoverability covers return after an error, failure, overload, loss of connection, wrong action, or unavailability of a key component. It includes restarting a service and restoring human orientation, authority, working state, and the ability to continue or stop safely. Depending on risk, the design may provide rollback to a known state, partial retention of an outcome, an alternative route, transfer to another participant, or explicit completion without further action.

Verification must distinguish ordinary return after a pause from recovery after a disruption. In the first case, examine the cost of re-entry. In the second, examine state integrity, detection of damage, whether it is safe to continue, and residual risk. After a successful technical restart, check separately whether the person understands the current state and can safely resume.

Continuity can be maintained by making disruptions visible. At times it is safer to show explicitly that context was lost, data are incomplete, or a decision needs verification again. The architecture must allow people to indicate the limits of their confidence and identify when recovery requires returning to source material, further investigation, or specialist help.

### State Transfer over Time

A handoff preserves continuity between episodes. It may occur between one person's actions, work shifts, devices, locations, stages, or participants operating at different times. Role and responsibility requirements identify who takes part in the transfer. Continuity requirements specify the state to transfer. The minimum package includes the object of the work, state reached, decisions and essential rationale, unfinished actions, known constraints, changes since the last verification, and conditions for continuing.

Delivery starts the transfer. It must also be possible to establish that the recipient received the current version, understands the state, and accepted or declined continued ownership. High-risk situations need stronger confirmation of acceptance. A lighter process can suffice for low-risk situations. The domain projection specifies the procedure.

### Learning and Scaffolding

The environment under design can help people learn how to act, refine a working model, self-regulate, and transfer a skill later. This requirement arises when sustained results depend on competence, independence, or the ability to act with less external help. Its applicability depends on the outcome the system must support.

Scaffolding is an external structure that makes action accessible while a way of acting is still being learned or remains unstable. It can support orientation, sequencing, verification, goal retention, feedback, or joint performance. The support must have a stated function, intended recipient, conditions of use, and indicators of capability development and independent performance outside the supporting environment.

Specify limits and conditions for reducing support. Support may decline as independent performance becomes stable, shift from direct prompting to a resource available on request, or remain in place as compensation if independent performance is infeasible or ethically unwarranted. Adjust withdrawal to demonstrated ability and conditions. Removing support too early can cause failure and overload. Retaining unnecessary help indefinitely can undermine initiative, calibration of effort, and ownership of the way of acting.

### Independent Transfer

Success in one supporting configuration establishes performance within that configuration. Verify transfer by assessing whether the person can apply the way of acting after a change in materials, form of representation, sequence, time, place, other participants, or availability of cues. The appropriate degree of change depends on the goal. Some tasks call for reliable repetition in a similar situation. Others call for choosing a principle independently and adapting it to a new context.

Verification of transfer can include returning after a delay, reducing cues, explaining the rationale for an action, spotting an error, choosing an alternative, or recovering after a deviation. Distinguish remembering a sequence from understanding the structure, and restrict conclusions about transfer across domains to what the evidence supports. State the conditions in which independence was established and where it remains hypothetical.

### Recovery, Rest, and Stimulating Consumption

Perceived relief, high engagement, and long use each offer insufficient evidence of recovery on their own. Distinguish removal of excess load, a change of activity, unstructured rest, sleep, movement, low-stimulation recovery, entertainment, and stimulating consumption. A single activity can serve different functions depending on timing, content, the person's state, social context, and which other activities it displaces.

For environments used regularly, assess mood after an episode along with the ability to stop, switch to another activity, and retain sleep, movement, communication, free play, and independent initiative. Medical standards and time thresholds are determined at the appropriate level. Universal HND requires defining the proposed recovery function, observation horizon, alternative explanations for the effect, and signs that the environment increases dependence on stimulation or shifts the cost to a subsequent state.

### Outcome of the Architecture of Continuity

The result is a continuity contract containing:

- the states to retain between episodes.
- indicators of currency, change, and limits of confidence.
- conditions for return, safe stopping, rollback, or use of an alternative route.
- the minimum package for state transfer.
- the function of temporary support and the conditions for withdrawal or ongoing provision.
- a method for verifying independent performance and transfer.
- a distinction among recovery, entertainment, and stimulating consumption.
- time horizon and signs that other significant activities are being displaced.

The contract is ready when continuation depends on an accessible shared state, recovery covers human orientation and technical operation, the chosen mode of support is justified, and transfer is verified outside the original supporting configuration. The contract informs allocation of participants, roles, authority, and shared state for collaborative activity.

## 9. Architecture of Collaborative Activity, Roles, and Responsibility

Collaborative activity is designed as the work of a distributed cognitive system in which outcomes arise through interaction among people, roles, artifacts, technical components, rules, and organizational conditions. Effective collaboration requires more than several people taking part. Establish who maintains each part of the state, who may act, who verifies the outcome, how unfinished obligations are transferred, and where responsibility for decisions remains.

### Shared State across Different Working Models

Collaborative work requires enough shared state to coordinate action. The amount of information and working model may vary by role. For each role, specify which goals, constraints, changes, dependencies, and risks must be visible so the participant can act in coordination with others.

Shared state must show the current version of the object, progress of the work, decisions made, open questions, responsible parties, and events that changed the conditions. Divergent local views can be particularly dangerous in a distributed system. Each participant can act consistently with their own version while the combined outcome becomes inconsistent. The architecture therefore specifies where information is stored, how currency is indicated, and how versions are updated, confirmed, and reconciled.

Some domains require a common operational view, while others need several coordinated representations for different roles. A central screen, document, or database is one possible arrangement. The criterion is whether participants can detect an important change, understand its consequences for their own work, and coordinate action at the boundary between roles.

Shared state distinguishes the accepted decision, unresolved disagreements, and alternative approaches. Version consistency lets current actions work together. Keeping distinct approaches available supports later reconsideration when their rationale, applicability conditions, and verification methods can be retrieved.

### Roles, Authority, and Responsibility

A role describes a function in collaborative activity and may be independent of job title or individual. For significant actions, identify at least the initiator, person carrying out the action, decision owner, verifier, and participant authorized to stop, reject, or return the result. One person can combine functions in a simple situation. A domain projection may require them to be separated when the cost of error is high.

Authority must match responsibility. A participant needs access to relevant state and the ability to change a decision, stop the process, or request further verification to take responsibility for it. Authority without explicit responsibility also creates risk: it obscures where the decision came from and how to correct it.

Human participation provides substantive control only when the participant has time, competence, context, and a practical opportunity to challenge the proposed action. This also applies to interaction with automated and AI components. Section 15 provides detailed requirements for those components.

### Coordination and Role Boundaries

Coordination is needed when one participant's action changes another's working conditions. For each significant role boundary, specify the input, expected output, conditions for readiness, acceptable deviations, notification method, and route for resolving a mismatch. Dependence on an unspoken agreement, personal memory, or continuous availability of a particular person is an architectural risk.

Design includes official operations and less visible coordination work: finding the current state, providing reminders, reconciling versions, translating between professional vocabularies, giving emotional support, monitoring exceptions, and recovering from other people's errors. Making work easier for one role may increase the load on family members, operators, educators, support specialists, or later stages. Make transferred costs visible at the role level and include them in system integration.

### Context Handoff and Acceptance of Ownership

A context handoff connects two areas of responsibility. It includes the materials, state of the task, goal, essential rationale, constraints, unfinished actions, known risks, changes, and expected next decision. The continuity package records the state being transferred. The collaborative activity contract identifies the sender, recipient, authority, and acknowledgment of ownership.

The handoff is complete when the recipient can establish that the material is current, ask questions, record disagreement, and accept responsibility for the next stage. Sending a message, posting a file, or assigning a task automatically establishes delivery or assignment. Verify that the recipient has understood and accepted the state separately. High criticality requires explicit confirmation and a way to return the work. A lighter mechanism can suffice at low criticality.

When ownership is shared, identify who decides in a disagreement, who maintains the integrity of the shared state, and who performs verification again after a significant change. Shared ownership still requires identifiable accountable participants.

### Transactive Memory and Access to Expertise

Transactive memory is distributed knowledge about who has the information or expertise needed and how to access it. It reduces the need for everyone to hold the same knowledge and creates dependence on the availability of people, roles, and communication channels. The design architecture should help participants locate the owner of knowledge, transfer critical context, and recover work when membership changes.

A list of experts or formal roles provides only part of the required support. Check whether participants recognize the limits of their competence, know whom to ask, receive a response in time, and retain access to necessary knowledge when someone moves to another role. For critical functions, determine acceptable redundancy, documentation, or shared ownership. The domain determines the organizational form.

### Children and People Who Depend on Support

In child-related, clinical, social, and other contexts of dependence, the unit of analysis is a distributed system comprising the direct user, people close to them, educators or specialists, the technical environment, and the institution. An intermediary may explain, configure, authorize action, monitor risk, support recovery, and represent a person's interests. Make the intermediary's role visible and include their workload in the design outcome.

The environment should allow family members and specialists to provide support without imposing an ongoing obligation to compensate for an unclear, inaccessible, or unsafe design. Removing intermediaries to achieve formal independence can also deprive people of necessary help. For each situation, define acceptable autonomy, the direct user's right to express a view, conditions for consent, the limits of the intermediary's control, and protections in the event of a conflict of interest.

Assess a child or supported person's participation directly alongside any measures for the adult intermediary. Verification must account for their understanding, ability to express a preference, decline, and seek help, and ability to resume participation after an error. The domain projection specifies legal and professional requirements.

### Outcome of the Architecture of Collaborative Activity

The result is a collaborative activity contract that includes:

- the composition of the distributed cognitive system and its analytical boundary.
- roles, functions, authority, and responsibility.
- the minimum shared state required and rules for keeping it current.
- coordination boundaries and conditions for transfer between roles.
- the content of the transferred outcome and how recipients accept ownership.
- a map of distributed expertise and dependencies on key participants.
- informal coordination work and how it is distributed.
- rules for mediation, autonomy, and protection for children and others who depend on support.
- routes for stopping, escalation, and conflict resolution.

The contract is ready when significant actions have owners, authority matches responsibility, shared state is sufficient for coordination, a handoff confirms acceptance of ownership, and the cost of collaboration is visible, including informal work carried out by individuals. The next section integrates the architectural workstreams and examines cost transfer, system trade-offs, cross-cutting constraints, and conflicts of interest.

## 10. Integration and Cross-Cutting Constraints

Section 10 connects two required workstreams that apply together and have distinct normative functions. The first checks whether physical, digital, informational, and organizational components form a coherent system and tracks where cognitive cost, risk, and responsibility move after a local improvement. The second maintains constraints that apply throughout the design cycle: safety, privacy, ethical acceptability, reversibility, limits to personalization, and disclosure of conflicts of interest.

<!-- visual-id: VIS-GLOBAL-0A0734B84B -->
```mermaid
flowchart LR
    A[Components and roles] --> B[Integration relationships]
    B --> C[Transfer of cost and risk]
    C --> D[Trade-offs and compensatory measures]
    D --> E[Cross-cutting constraints]
    E --> F[Domain verification and decision]
    F -->|Significant change| A
```

The section applies to the entire configuration, including temporary workarounds, manual operations, and external services on which the outcome depends. A component outside the organizational or contractual boundary remains within the analysis if its failure, delay, or change in terms affects human activity. For each such component, record the relationship owner, assumptions, and response route.

Both workstreams apply before the architectural decision is recorded. A technically coherent system may still be unsafe or manipulative. A component may satisfy constraints in isolation while shifting load to other roles, stages, or organizations. Assess each significant decision as a change to the whole system within the established boundary.

Verification is iterative. Determine the configuration and dependencies, assess transfers of cost and the system trade-offs, then refine constraints, risk ownership, and methods for domain verification. If AI is part of the environment or used in design work, apply the cross-cutting provisions of Section 15 as well. This section produces an agreed configuration, a list of residual risks and constraints, owners of follow-up action, and conditions for reconsideration sufficient to proceed with the engineering and design cycle.

### 10.1. Component Integration, Cost Transfer, and System Trade-Offs

In HND, integration aligns components and their relationships with the work a person needs to do. A system may contain physical space, equipment, digital services, documents, rules, roles, organizational procedures, and AI components. Each element changes what state is accessible, the sequence of actions, the allocation of authority, and the cost of coordination. Assess the quality of each component together with its effects on the entire configuration.

#### Integration Boundary and Relationships

Integration analysis uses the system boundary established during the design problem check and refined when choosing the design object. Record the components, roles, and main flows of information, decisions, actions, material, responsibility, and recovery. For each important relationship, define:

- what is transferred and in what state.
- who creates, modifies, verifies, and accepts the result.
- the assumptions that must hold for the relationship to work.
- how failures of the relationship become visible.
- where stopping, returning, and recovering remain possible.

A relationship is sound when the recipient, whether a component or participant, receives enough state for the next action and an error or ambiguity can be detected before irreversible consequences occur. A technical interface, API, procedure, or transfer form still requires verification of these outcomes.

#### Transfer of Cognitive Cost and Risk

Making one part of the work easier often shifts the cost elsewhere. Autofill can help the direct user work faster while increasing the amount of verification a specialist must perform. A simpler customer journey can shift exceptions to support staff. Keeping state in one place can shorten the search for information while creating dependence on one owner or channel. The design assessment therefore traces the consequences in at least four directions:

1. **between components**: where new dependencies, transformations, and failure points arise.
2. **between roles**: who takes on more verification, coordination, explanation, or emotional load.
3. **between stages**: whether a speed gain now creates later correction, retraining, or recovery work.
4. **between organizations and institutions**: whether cost moves to a family, contractor, support service, education system, or public institution.

The analysis can use multiple measures of monetary and cognitive costs. Make changes in load, critical dependencies, owners, and the time horizon visible. Treat a local gain as an outcome with limited scope until the later stages have been checked.

#### Checking Transitions and Failures

Check integration under normal operation and transitions between modes, delays, incomplete data, version mismatches, component failure, changes of role, and temporary operation without normal infrastructure. For each disruption, establish who can detect it first, which state other participants will see, and whether the effect can be contained before it propagates.

Hidden chains of recovery deserve particular attention. If a component returns to operation after a failure and participants still have to reconstruct context manually, reconcile versions, and reconfirm decisions, count that work as an integration cost. Evaluate a fallback mode for whether people can actually access it, understand the transition, and return safely to the main workflow.

Verification also covers changes of scale. A solution that holds up for a small team or rare scenario can create coordination overload as the number of participants, frequency of exceptions, or volume of data grows. Record scale assumptions together with triggers for renewed analysis.

#### System Trade-Offs

HND functions can come into tension. More detail increases both verifiability and orientation cost. Automation speeds up action and may reduce understanding of current state. Extra confirmation steps can improve safety and slow a low-risk operation. Record each trade-off explicitly with its context, protected function, concession, affected roles, residual risk, and observation method.

Different roles may require different representations, routes, and levels of support. Those variations are acceptable when they preserve the consistency of shared state and avoid hidden inequalities of authority. Where the cost of error is high, the domain projection and applicable standards determine priorities and the depth of verification.

#### Compensation for Legacy Systems

Legal, infrastructure, time, or resource constraints can make full restructuring infeasible. A compensatory solution may then be permissible. Additional support, an intermediate control, a role change, an organizational procedure, or a protective layer can reduce current harm. Record the limited status of a compensatory measure separately from any correction of the underlying cause.

Record:

- the underlying constraint that cannot yet be removed.
- the function and group receiving support.
- new load and potential harm for other participants.
- residual risk and acceptable scope of use.
- the owner of the measure and resources needed to maintain it.
- the event, deadline, or change in conditions that triggers reconsideration.

Ending or replacing compensation, or adopting it as a permanent domain measure, requires an explicit decision. Verify that a measure that works under stable conditions remains sound as scale grows, membership changes, or a supporting component fails.

#### Outcome of Integration Analysis

Integration analysis yields a map of components and relationships, a profile of transferred costs and risks, a list of trade-offs, the status of compensatory measures, and conditions for reconsidering them. The cross-cutting constraints workstream then checks the configuration against acceptability requirements. The final decision retains its link to the system boundary and distinguishes measured local improvements from effects on the whole environment.

### 10.2. Cross-Cutting Constraints and Conflicts of Interest

Cross-cutting constraints define acceptable solutions throughout design work. Introduce them when framing the problem and refine them together with the system boundary, requirements, alternatives, and verification method. Introducing constraints late generally leaves the architecture of dependencies in place and allows only partial compensation for risks already built into the design.

Universal HND identifies classes of constraints and questions that need answers. The domain projection, applicable standards, and authorized specialists determine specific legal requirements, thresholds, safety procedures, threat models, and technical measures.

#### Safety and Cost of Error

Assess safety through possible harm, critical tasks, vulnerable states, the likelihood of detecting an error, and the possibility of recovery. For significant decisions, record hazardous scenarios, affected participants, authority to stop, residual risk, and the decision owner. The depth of verification follows the cost of error and the uncertainty in the case. Team convenience and component maturity are insufficient grounds for reducing it.

A failure can be infrequent and still pose a system risk when its consequences are hard to reverse or its detection is delayed. Education, media environments, medical devices, and industrial objects call for different safety procedures. The domain projection determines the applicable standard of evidence.

#### Reversibility, Stopping, and Recovery

Where the object allows it, determine in advance how a significant action can be canceled, rolled back, safely stopped, or brought to a controlled state. Reversibility requires technical capabilities and a clear route for people to detect the change, assess consequences, choose an action, and restore sufficient state.

Where full reversal is infeasible, provide for prevention, confirmation of critical intent, limits to the scope of consequences, fallback operation, and a clear warning about irreversibility. A visible undo button is insufficient if it fails to restore the original state, leaves responsibility unclear, or cannot reverse external consequences already set in motion.

#### Data, Privacy, and Observability

Link collection and use of data to a specific function and decision scope. For each class of data, establish necessity, source, retention period, access, transformations, how to correct it, and consequences of disclosure or erroneous inference. Data minimization goes hand in hand with minimizing observation. The fact that information is technically available provides insufficient grounds for using it in design.

Transparency should serve a function. Give participants the information they need to understand a significant impact, manage consent, correct data, and challenge a decision. The relevant technical details vary by situation. The provenance of a critical outcome, its limits of applicability, and the route for raising concerns must remain verifiable.

#### Personalization and Adaptation

Personalization is acceptable when its aim aligns with the environment's function, the data used are proportionate, the person can recognize the adaptation, and they can change or disable it. The team checks who owns the optimization objective, which options become more or less accessible, and whether support could turn into covert control of behavior.

Adaptation is manipulative if it hides significant alternatives, exploits vulnerability or dependence, makes refusal harder, encourages an action contrary to a person's stated interest, or substitutes the system owner's goal for the person's intent. For children and others who depend on support, also consider the intermediary's role, the person's best interests, development of functions, and distribution of load among family, specialists, and the institution.

#### Attention and Conflicts of Interest

Treat economic or algorithmic optimization of attention retention as a distinct conflict of interest. Engagement, time spent, and frequency of return are insufficient to establish benefit, voluntary use, or recovery. Design verification identifies:

- whose objective is being optimized and by which indicator.
- which mechanisms start, prolong, or make it difficult to end an interaction.
- which activities in the person's life may be displaced.
- whether the person can see and change the mode of exposure.
- who benefits and who bears immediate or cumulative cost.

Regularly used environments require particular attention because they can accompany a person for a long time and affect sleep, movement, play, communication, independent activity, or recovery. The subsection on delayed effects addresses cumulative assessment in detail. Identify the conflict during architecture work and include it in the verification plan.

#### Ethical Acceptability and Distribution of Consequences

Ethical constraints connect the decision to human agency, dignity, fair distribution of benefits and harms, the right to participate, and the ability to challenge a decision. For significant decisions, a statement of values must be backed by an account of affected groups, differences in access and authority, people who may be excluded, dependent parties, and a mechanism for reviewing conflicts.

Consent is one consideration in ethical assessment, particularly where information is asymmetric, a person depends on others, opportunities to refuse are limited, or the environment substantially shapes preferences. Review the role of intermediaries as well. A representative must serve the person's interests, including when those interests diverge from institutional or product-owner convenience.

#### Resolving Conflicting Objectives

Assign an owner and a resolution route to an identified conflict of interest. Record competing objectives, the party authorized to decide, participants whose interests may be underrepresented, available alternatives, and the rationale for the chosen trade-off. When the owner of an economic objective also judges whether its effects are acceptable, provide independent verification or another way to separate authority in proportion to the risk.

An exception is a decision of limited scope. Record where it applies, how long it lasts, the residual risk, the compensatory measure, and the trigger for reconsideration. Review the exception explicitly when the context changes.

#### Applicability of AI Provisions and Domain-Specific Requirements

If AI is used in the system under design or in design work, apply Section 15 before recording requirements. Classify the AI component's authority, consequences of error, data used, verification route, reversal, and incident response. The subsections on AI as a system component and as a design tool give detailed requirements. This section ensures those provisions apply early enough.

Connect every cross-cutting constraint in the design package to an object, risk, affected roles, owner, required decision, and method of domain verification. The measures vary by context and must cover the risks and requirements of the specific system. This workstream produces an agreed registry of constraints and conflicts of interest, incorporated into the requirements, sufficient to start the engineering and design cycle in Section 11.

## 11. Engineering and Design Cycle

The HND engineering and design cycle takes a confirmed design problem to a solution that can be accepted, transferred, reconsidered, or stopped for explicit reasons. It defines the decisions and materials required and lets teams adapt their work to the domain, scale, criticality, and available evidence. Teams can combine stages, perform them in parallel, or return to earlier decisions. Each transition must leave a record sufficient for verification.

The cycle starts with the starting state: the required activity, system boundary, participants, operating conditions, constraints, and observed problem. This description identifies what needs to change and which properties of the current environment must be preserved. An existing idea, technology, or stakeholder preference can inform the process alongside the description of the starting state. The solution remains a hypothesis until the problem, target state, and boundary have been established.

The next step defines the requirements. They connect the human function, design risk, and expected system state to a verifiable condition. Include functional requirements, constraints, and requirements for safety, reversibility, accessibility, recovery, responsibility, and applicability across life contexts. If AI is used in the system or in design work, determine its authority, data, verification methods, output provenance, and human responsibility before choosing the solution architecture.

Consider alternatives for significant decisions. Alternatives may involve a different intervention target, allocation of functions, process organization, interface, physical environment, human role, or combination of components. The comparison checks whether early commitment to available technology is driving the choice. If legal, technical, or resource constraints leave no viable alternative, record the constraint and its consequences.

The concept describes how the future solution will work and how its components relate. It shows how the architecture will implement requirements, which roles and transitions will change, where human control stays, and what the system will do in the event of an error or incomplete data. The concept needs enough detail to reveal contradictions. Technical parameters can be developed as needed.

A prototype or limited implementation gives the solution an observable form so the team can verify key assumptions. Depending on the domain, it may be a mock-up, scenario, change to a procedure, spatial model, software module, simulation, experimental procedure, or a combination of forms. The question under examination and the cost of error determine the extent of implementation. Irreversible or expensive rollout before checking critical assumptions is itself a design risk.

Verification establishes whether the solution performs the specified functions under relevant conditions and what limitations persist. Match verification to criticality, uncertainty, and possible consequences. One project may need expert review and limited observation. Another may require trials in actual activity, failure analysis, independent assessment, or longitudinal observation. Self-reported convenience, correct technical operation, and performance on a single indicator each cover only part of the evidence needed about activity, control, recovery, and residual risk.

The cycle produces a recorded decision with the accepted alternative, rationale for the choice, verification results, residual constraints, decision owner, and conditions for reconsideration. The team can repeat the cycle after refining the problem, stop work on the solution, formulate a research question, or transfer the specification to development. When further action requires coordinating several objects, organizations, or initiatives, the fifth option is to transfer the outcome to the program.

<!-- visual-id: VIS-GLOBAL-3EEC6ED33F -->
```mermaid
flowchart LR
    A["Starting state"] --> B["Requirements and constraints"]
    B --> C["Alternatives"]
    C --> D["Concept"]
    D --> E["Prototype or limited implementation"]
    E --> F["Verification including changes in material conditions"]
    F --> G{"Decision"}
    G -->|Reconsider| Q["Level of change, full cost, resources, and authority"]
    R["Available reserve of approaches"] --> C
    R --> Q
    Q -->|Problem formulation| A
    Q -->|Requirements| B
    Q -->|Approach or implementation| C
    G -->|Investigate| H["Research task"]
    G -->|Implement| I["Development"]
    G -->|Coordinate| J["Program workstream"]
    G -->|Stop| K["Close the decision"]
```

The duration, team composition, and tools vary by project. The cycle requires retaining links among the problem, requirements, alternatives, decision, and verification. An adapted process must still preserve decision ownership, limits of applicability, and the ability to reconstruct the reasoning. A higher cost of error and greater difficulty reversing consequences call for earlier, more independent verification, documentation of constraints, and explicit decisions about continuing.

### Decision Checkpoints and Process Adaptation

The cycle uses checkpoints at which the team makes decisions. Before proceeding to the concept, verify that the problem and requirements have been formulated independently of a ready-made solution. Before prototyping, record testable assumptions and critical constraints. Before rollout, confirm that verification conditions are relevant, the system can be stopped, and responsibility for consequences is clear. Before transferring the outcome, ensure the other party has enough material to accept ownership.

The set of checkpoints depends on risk. A local, reversible adjustment can use a shorter cycle while preserving the starting state, requirement, verification result, and accountable decision. A change affecting safety, child development, critical infrastructure, significant rights, or prolonged dependence requires fuller justification, independent verification, and explicit analysis of delayed consequences. Shorten the process only with a rationale for why the omitted activities would introduce no unacceptable uncertainty.

The cycle can involve parallel work. Requirements can be refined while alternatives are investigated. Prototyping may reveal a need to change the system boundary. Verification of an organizational process can proceed separately from testing a technical component. Parallel work requires coordinated versions, decision owners, and a point at which results come together. Evidence from one successful workstream is insufficient on its own to establish that the whole system is ready.

Throughout the cycle maintain traceability among the initial problem, functions, requirements, decisions, evidence, and verification. Traceability reveals gaps, unjustified changes, and lost constraints. Verification is still needed to establish design quality. When a requirement changes, assess related decisions and checks. When a component changes, assess consequences for activity, roles, recovery, and residual risk.

### 11.1. Starting State, Requirements, Concept, Prototype, Verification, and Decision

Using the cycle in practice requires a minimum package of materials and decisions that makes the transition from the starting state to acceptance or reconsideration traceable. A local low-risk change may need a compact package, while a complex sociotechnical system may require more detail. Completeness depends on whether another competent party can understand the problem formulation, verify evidence, reproduce the solution, and continue without reconstructing the context from scratch.

#### Starting State

The starting state describes the activity and environment before the design change. Record the system boundary, participants and roles, life contexts, operating conditions, existing components, constraints, failure points, available data, and observed cognitive cost. For a legacy system, also record workarounds, manual compensatory measures, and external services on which the outcome depends.

Record observations separately from interpretations. Keep observable facts, proposed mechanisms, and design hypotheses distinct. This reduces the risk that a familiar explanation will be accepted as an established cause. If initial data are insufficient to select an intervention target or requirement, refer the question for focused research or proceed with explicit uncertainty and a reversible decision.

#### Requirements and Constraints

Derive the requirements from the required human functions, mechanisms, risks, and target state. For each requirement, identify the object, conditions under which it must be met, verification method, and accountable party. Constraints specify limits for safety, privacy, accessibility, ethical acceptability, reversibility, allocation of responsibility, compatibility, and permissible personalization.

State requirements at a level at which they can be verified without prematurely tying them to a particular solution. If an applicable rule or a compatibility constraint prescribes a specific technology, treat it as an external constraint. Otherwise, the technology is one possible way to meet the requirement. Numerical thresholds and sector-specific procedures come from the applicable standards and domain projections. The general HND framework does not set them.

#### Alternatives and Design Decision Records

For key requirements, consider distinct ways to achieve the outcome. Alternatives may change the architecture of representation, action sequence, allocation of roles, physical space, degree of automation, organizational procedure, or the intervention target itself. Compare expected effects, cost transfers, new dependencies, recoverability, required competence, and consequences for different groups.

Record the choice in a design decision record. Include options considered, the rationale for selection, options rejected, material assumptions, residual risks, and conditions for reconsideration. A brief record can suffice if it preserves the reasoning. When an alternative is rejected because of a temporary constraint, retain the limited scope of that rationale.

For alternatives kept in reserve, specify their rationale, degree of verification, available people with the necessary competence, and conditions for renewed consideration. Determine what it costs to maintain those alternatives and check their availability periodically. A decision to maintain or discontinue one considers how it differs from other approaches, possible applicability, and transition cost.

#### Concept and Prototype

The concept connects requirements to the proposed architecture. It shows components, roles, flows of information and actions, critical transitions, failure modes, and ways to recover. For a distributed cognitive system, it also shows where shared state is held, who owns the decision, and how the recipient accepts a transferred result.

Choose a prototype for the assumption being checked. A representation model may suffice to verify comprehension. Checking action requires an interactive or procedural form. A physical environment may need a mock-up, simulation, or limited restructuring. An organizational design may call for a pilot procedure and observation of actual coordination. Make missing components, data, and constraints visible so that a prototype is evaluated within its actual scope.

AI-generated diagrams, text, code, options, and analytical materials are candidate design artifacts. Record their provenance, version, context used, and verifier. Acceptance requires substantive verification by a person with adequate authority and competence. Coherent wording, a passed automated test, or a formal human acknowledgment each provide limited evidence.

#### Verification Proportionate to Risk

Form a verification plan before irreversible rollout and link it to requirements. Define what to verify, under which conditions, with which groups, over what period, and which results will guide the decision. A higher cost of error calls for more realistic conditions, more independent verification, and more complete failure analysis.

Verification can include expert analysis, scenario walkthroughs, modeling, prototype tests, observation of useful activity, checking recovery after an error, analyzing transfer between roles, and limited rollout. For decisions affecting development of functions, dependence, displacement of activity, or delayed consequences, a brief session addresses only part of the question. Record limits on current conclusions and a program for subsequent observation.

Separate verification data, interpretation, and decision. A positive local result applies within the tested context. Extending it to another age, setting, organization, or scale requires evidence. An adverse result can prompt reconsideration of the mechanism, requirements, architecture, or conditions of use, including changes beyond the interface.

#### Acceptance and Residual Risk

Acceptance confirms that the significant requirements have been met for the stated scope of use, known limitations are disclosed, and residual risk has an owner. Record the version of the object, scope, excluded cases, unresolved questions, incident response, and conditions for reconsideration. Scaling requires a decision beyond accepting a limited prototype.

Describe residual risk concretely. Specify what event could occur, who might experience the consequences, how it would be detected, and what measures are in place. A record accepting risk must include an owner, rationale, and time for reconsideration. For temporary compensation, state why it is acceptable, what load it shifts to people, and when it should be replaced or reassessed.

#### Decision and Repeating the Cycle

Completing a local cycle entails one of these decisions:

| Decision | Condition | Required Outcome |
|---|---|---|
| Continue development | Requirements are sufficiently defined and key risks have been checked | Specification, decisions, verification criteria, and open questions |
| Repeat the cycle | The evidence, requirements, or verification results have changed | Updated starting state and list of decisions to reconsider |
| Refer to research | Evidence is missing for an important claim or a choice that depends on causality | A focused research question and limits on permissible interim action |
| Refer to the program | The outcome depends on portfolio choices, resources, or several institutions | Local outcome package and boundaries of responsibility |
| Stop | Risk, cost, or lack of effect makes continuation unjustified | Decision record, retained materials, and conditions for a possible return |

When a cycle repeats, return to the element that changed: the system boundary, mechanism, requirement, alternative, prototype, or verification approach. For each significant change, update the linked records and reassess cross-cutting constraints. This keeps the process adaptable and preserves access to the origins and consequences of decisions.

When revising a decision, choose the level of decision revision: implementation, way of acting, requirements, or initial problem formulation. Justify the choice in terms of the observed discrepancy, expected outcome, full cost, and available resources. Revision must stay within the necessary authority. If current authority is insufficient, refer the decision to the appropriate organizational level.

#### Minimum Package

Keep a minimum connected set of materials at every project scale:

- a description of the starting state and system boundary.
- a list of functions, requirements, and constraints.
- significant alternatives and the decision record.
- a concept and prototype form suited to the question being verified.
- the verification plan and results.
- the decision to proceed, transfer, reconsider, or stop.
- residual risk, owner, and conditions for reconsideration.
- the version of the materials and links to any changed grounds.

The form can vary. A shared document and a few tables can suffice for a small team. A regulated or distributed system may need formal specifications, decision logs, test records, and evidence of acceptance. Documentation must make the design context recoverable. The project can choose a format appropriate to the work.

#### Change Management

A change is significant when it affects the system boundary, a required function, a critical constraint, the allocation of authority, the verification conditions, or the stated scope of use. Link it to its reason, initiator, and the materials that require checking again. A cosmetic edit that affects neither meaning nor behavior can use a simpler record.

Give particular attention to changes made after verification. A replacement component, model, vendor, data source, procedure, or user group can make earlier results inapplicable. Determine which conclusions still hold, what needs further testing, and whether operations can continue in the interim. If the evidence is insufficient, narrow the scope of use or suspend the decision.

#### Sufficiency of the Evidence for a Decision

A complete package may contain open questions. A decision can proceed under uncertainty when the uncertainty is disclosed, the consequences are bounded, the action is reversible, and an owner is responsible for a plan of observation. Uncertainty that could change the architecture or create unacceptable risk requires returning to diagnosis or referring the question to research.

Distinguish strength of evidence from the importance of the decision. A low-risk local change may rely on limited verification. A critical decision requires stronger, more independent evidence even when the team is highly confident. Verify applicability to the specific activity, group, and environment even when the source is authoritative, the technology mature, or the practice widespread.

## 12. Referring a Question to Research

The design cycle refers a question to research when a significant decision depends on uncertainty that cannot be resolved by comparing designs, making a prototype, or verifying under available conditions. Referral keeps work moving by defining a focused question, the strength of evidence needed, and the actions permitted before a result is available. The rest of the project may continue where the uncertainty does not affect whether a decision is acceptable.

The grounds for referral are the consequences of the uncertainty for a particular decision. Cases include an unknown mechanism behind an observed effect, competing causal explanations, unreliable input data, insufficient grounds for a significant claim, unknown transferability to another group or setting, and discrepancies in observations that change the choice of requirement or architecture. A referral must identify the decision that lacks adequate grounds and the consequences of choosing prematurely.

| Grounds for Referral | What to Establish | Design Consequence |
|---|---|---|
| The mechanism is unknown | Which relationship explains the observed effect | Refine the intervention target and requirements |
| Competing causal explanations remain | Which explanation holds up to testing | Limit the strength of the design conclusion |
| A claim lacks sufficient grounds | Which data support a claim of appropriate scope | Keep the claim provisional |
| Transferability is unknown | For which groups, contexts, and conditions the result applies | Limit the scale of use |
| Data conflict | Which difference in conditions or methods explains the discrepancy | Reconsider verification or the system boundary |

Frame the research question in terms of the decision it must support. Specify the object, proposed mechanism, conditions to compare, observable outcome, and limits of applicability. A broad request to study the impact of a technology is insufficient. A practical question links the proposed effect to a particular activity, user group, context, and decision. For example, it may ask whether people can independently transfer a way of acting after external support is reduced, and under what conditions the effect disappears.

The referral package includes seven required elements:

1. the observed situation and available data, with provenance.
2. the facts, interpretation, and mechanism hypothesis stated separately.
3. the design decision that depends on the answer.
4. a focused research question.
5. the role the evidence must serve and the strength needed for the decision.
6. permitted actions and constraints pending the result.
7. the question owner, review deadline or trigger, and route for returning the result to the project.

The strength of evidence needed depends on the cost of error, reversibility, and proposed scale of use. Limited observation or a mechanism check can suffice for a local, reversible decision. A decision affecting safety, child development, significant rights, prolonged dependence, or a wide institutional scope requires stronger and more independent grounds. Record the conclusions that can be drawn from the research design and the questions it leaves open.

Apply temporary limits on use pending the result. The solution may be used on a limited scale, in a reversible mode, with additional oversight, or as a prototype hypothesis only. When the cost of error is high, suspend the affected work. These limits prevent deployment from turning an unresolved hypothesis into an established practice.

Before referral, classify the uncertainty and choose the appropriate route. A gap in scientific or institutional grounds calls for finding and evaluating evidence and collecting new data where needed. Uncertainty in a design decision may be addressed through comparison or a prototype. A technical implementation question goes to development with the specification. Research addresses questions that require producing knowledge or evaluating it through specialized methods.

Give the research task a completion criterion. It may be an established limit of applicability, comparative evaluation of alternative mechanisms, confirmation that something can be measured, or sufficient grounds for a limited claim. An inconclusive answer is also a result when the alternatives checked, data quality, and acceptable degree of uncertainty are documented. The project then makes a correspondingly limited decision or defers it.

The referral is accepted when the research team confirms that it understands the question, can access the necessary data, has an appropriate method, and agrees on the expected form of the result. The material returned includes data, method, limitations, supported conclusion, and implications for the original design decision. It may support the hypothesis, narrow its scope, require a change to the system boundary, or show that the decision still lacks sufficient grounds. In each case the design cycle resumes with an updated decision record. The research team remains responsible for the methodology.

## 13. Transferring the Specification to Development and Implementation

Transfer the specification when the design outcome is sufficiently defined for another competent party to continue the work. The recipient must be able to recover the problem formulation, understand the decision's scope, implement accepted requirements, and prepare verification without redesigning the original context. The completeness required depends on risk, complexity of relationships, and cost of misinterpretation.

Readiness for transfer depends on several conditions. The system boundary has been established. The required functions and constraints are linked to verifiable requirements. Significant alternatives have been considered. The architectural decision and critical assumptions have been recorded. Open questions have owners and a process for handling them. Verification criteria can distinguish an acceptable result from a technically complete implementation that fails to perform the required functions. Under high uncertainty, transfer a limited prototyping or technical investigation task and identify its provisional status.

The minimum handoff package includes:

| Component | Content and Purpose |
|---|---|
| System boundary | The object being changed, external dependencies, participants, operating conditions, and exclusions |
| Requirements and constraints | Functions, verifiable conditions, priorities, safety, accessibility, reversibility, privacy, and applicability across life contexts |
| Design decisions | Selected architecture, alternatives considered, rationale, critical assumptions, and conditions for reconsideration |
| Structure of components and roles | Physical, digital, and organizational elements, information flows, authority, transitions, and failure modes |
| Verification criteria | Scenarios, conditions, expected outcomes, acceptable deviations, residual risk, and responsible parties |
| Versions and provenance | Current revision of requirements, decisions, source data, prototypes, and external normative grounds |
| Open questions | Uncertainties, temporary assumptions, compensatory measures, and implementation constraints |
| Change management | Conditions for returning to design, approval process for significant changes, and list of dependent decisions |

The package distinguishes mandatory requirements, selected decisions, and possible implementations. This preserves scope for engineering and keeps the design objective explicit as technical choices are made. A developer may propose another implementation if it meets the requirements and constraints. Changes to the function, system boundary, allocation of responsibility, or acceptance criterion return to the design cycle.

The transfer includes confirmation of ownership. The receiving party checks completeness, asks questions, records the current version, and confirms which parts it accepts for implementation. Resolve any ambiguity affecting safety, a key function, or verifiability before irreversible implementation. Minor clarifications can be resolved in ongoing work if the changes remain traceable.

Pay particular attention to transitions between components and organizations. A locally correct specification may be incomplete when integrated with a legacy system, external service, physical space, or procedure. Include external dependencies, owners of interfaces between components, fallback modes, recovery requirements, and consequences of a connected element becoming unavailable. Identify a compensatory measure as temporary and specify an owner and condition for reconsideration.

If the system under design uses AI, specify its authority, data, output provenance, method of verification, means of redirection, stopping, cancellation and recovery, and human responsibility for significant decisions. If development uses AI, generated materials remain candidates pending competent verification. The package must establish the provenance of the artifact, model or tool version, edits performed by people, and decision on acceptance.

Transfer verification criteria with the specification, and begin preparing verification before implementation is complete. This can reveal unobservable requirements, contradictions among functions, and limitations of the test environment early. For critical decisions, provide independent verification proportionate to risk. Correct technical operation confirms only part of the outcome. Final acceptance depends on activity, control, recoverability, and acceptable residual risk.

Adapt the form of transfer to the implementation. In an organizational change, central items include roles, authority, procedure, participant preparation, and observation conditions. For a physical space, include plans, flows, range of users, operating conditions, and accessibility requirements. For a digital component, include states, data, interfaces, access rights, logging, failure modes, and integration dependencies. In every case retain the common minimum: boundary, functions, requirements, decisions, constraints, verification, versions, and responsibility.

Acceptance of the package and acceptance of the implementation are separate decisions. The first establishes that development has enough context to begin. The second establishes that the implemented result satisfies requirements under the stated conditions. The completed implementation must go through the planned verification of actual activity and residual risk.

Transfer external normative and technical grounds with their scope, version, and person responsible for interpretation. When a project depends on a professional standard, legal requirement, or sector procedure, identify the HND requirement that it specifies and where domain expertise is required. A reference must be accompanied by its role, the relevant design requirement, and the verification method.

The package remains under change control after implementation begins. Record the rationale, owner, new version, and effects on related requirements, decisions, and verification for each significant change. Development refers a question back to design when implementation requires a change to the target state, creates a new system risk, shifts cost to another role, or makes an acceptance criterion unattainable. This feedback maintains coherence between design and engineering while keeping responsibilities explicit.

## 14. Transferring an Outcome to the Program and Boundaries of Responsibility

Transfer a local HND outcome to the program when implementation requires coordinated changes among several objects, owners, organizations, or institutions. Work may also need program coordination if it has a long time horizon, depends on a portfolio of initiatives, requires shared infrastructure, needs resources or regulatory decisions, or involves phased deployment across domains. A sound local design remains essential, and putting it into practice depends on wider coordination.

Consider the indicators of a program transfer together:

| Indicator | Why Program Coordination Is Required |
|---|---|
| Several interdependent objects | A local change affects the overall architecture and sequence of work |
| Several owners or organizations | Authority, obligations, and acceptance of outcomes must be coordinated |
| A long course of change | Staging, state maintenance, and reassessment are necessary |
| Dependence on shared resources | The solution competes for funding, skills, data, or infrastructure |
| Institutional and regulatory changes | The local project has insufficient authority to change the environment's rules |
| Scaling across contexts | Variability, domain projections, and cumulative effects must be managed |

The transfer package contains the local design problem, system boundary, outcome profile, requirements and constraints, chosen solutions, verification results, residual risk, open uncertainties, and conditions for reconsideration. It also records dependencies among objects, proposed sequencing of changes, stakeholders, shared resource requirements, limits of domain applicability, and scaling risks. For questions involving human development, prolonged dependence, displacement of activity, or a change in allocation of responsibility, define a time horizon and conditions for reassessment.

HND remains responsible for the quality of the local design outcome, including problem formulation, links between functions and requirements, decision traceability, sufficiency of verification, and explicit limits. HNF Program takes responsibility for program coordination: prioritizing initiatives, managing the portfolio, allocating resources, sequencing rollout, handling shared dependencies, scaling, and coordinating institutions. The program also checks the quality of the material it receives under this division of responsibility.

<!-- visual-id: VIS-GLOBAL-ABC4D95C3F -->
```mermaid
flowchart LR
    A["Local design outcome (HND)"] --> B{Is the change at program scale?}
    B -->|No| C[Continue the local cycle]
    B -->|Yes| D[Program transfer package]
    D --> E[Check completeness and dependencies]
    E --> F[Accept program ownership]
    F --> G[Prioritize, allocate resources, and sequence work]
    G --> H[Implement through local projects]
    H --> I[Return outcomes and reassess]
```

Record acceptance of program ownership. The responsible party confirms the scope received, decision boundaries, unresolved questions, and obligations for further coordination. The program requests specific clarifications when the package is incomplete. If portfolio constraints conflict with a local outcome, preserve the original function and record the constraint requiring reconsideration. Any change to the target state requires a separate decision.

The program decision record identifies the accepted route, coordination owner, dependent initiatives, resource assumptions, mandatory checks, and scope of the effect the program commits to. It connects the local design rationale to program action and makes visible any point where a change in priority, schedule, or scale altered the solution's configuration.

Program transfer can follow several routes. An outcome may join an existing initiative, become the basis for a new program, split into related local projects, return for more verification, pass to research, or be temporarily suspended pending resources or institutional readiness. Each route has an owner, rationale, resumption conditions, and a date or event for reconsideration.

Before scaling, the program distinguishes shared and local components. Shared components can include infrastructure, data policy, specialist training, compatibility requirements, basic forms of verification, and incident management. Local components include the activity context, user groups, domain standards, environmental configuration, and criteria of actual applicability. Preserve local variation where different conditions determine the outcome.

The transfer also establishes criteria for stopping and returning. Return an initiative to local design when the system boundary changes, a new user group appears, risk is found to have shifted, or verifiability is lost. Suspend program deployment when a shared dependency creates unacceptable risk across several projects or when local outcomes repeatedly contradict the original scaling assumption. These events trigger reconsideration at the program level.

Scaling is a new design condition. An effect shown in one context needs further verification before applying it to other groups, organizations, or life stages. Program coordination organizes domain adaptation and collection of results. HND supplies a shared contract for design compatibility and verification. Material changes in context require repeating the relevant part of the local cycle.

The program and local levels exchange information in both directions. The program sets priorities, resources, and common constraints. Local projects return evidence about feasibility, consequences, and residual risk. This feedback keeps formally compliant program decisions connected to human activity, recoverability, and human agency.

## 15. Cross-Cutting AI Requirements

AI affects design in two distinct capacities. It can be part of the environment under design and influence actions, decisions, access to opportunities, and the distribution of responsibility. The design team can also use AI to search, analyze, generate options, and prepare specifications, code, models, and other work products. These capacities call for distinct requirements, verification methods, and decisions on acceptability. Assessing them separately makes clear where the system boundary lies and who is accountable for the quality of the design process.

| Workstream | Design Object | Main Question | Required Outcome |
|---|---|---|---|
| AI as an environmental component | Authority, data, actions, and consequences of the AI component | Which functions are delegated to the system, and how is actual control preserved? | Limits on authority and arrangements for verification, stopping, cancellation, recovery, and responsibility |
| AI as a design tool | Distribution of functions among designer, team, and AI | How can the team obtain a useful artifact while retaining ownership of problem formulation, requirements, and acceptance? | Candidate status, traceability, competent verification, and a decision by an authorized person |

Consider each applicable workstream when framing the task, before finalizing requirements or choosing an architecture. This early start is necessary because using AI changes the system boundary, data sources, competencies required, failure modes, verification methods, and consequences of error. A late formal review of a solution already selected cannot recover lost alternatives or address an unrecognized shift in responsibility.

Both workstreams can be present in one project. A design team can use AI to build a system that also contains an AI component. In that case, separately verify the component's properties and the quality of design work performed with AI. Every significant decision retains a human owner. Actual control requires contextual access, authority, competence, time to verify, and a practical opportunity to change, reject, or stop the result.

### 15.1. AI as a Component of the System under Design

An AI component is part of the system under design when its output affects environmental state, the options available to a person, the sequence of actions, resource allocation, the contents of a message, or a significant decision. Assess risk through what the component does and the conditions under which it operates. Start by describing its function, limits on authority, affected participants, possible consequences, and conditions under which it can act.

#### Authority and System Boundary

Define the AI component's authority in terms of observable action and consequences. It can prepare information, make a recommendation, select an option within defined limits, initiate an action after confirmation, or act independently within a bounded part of the system. For each function, record the object affected, permitted range, exceptions, required confirmation, and accountable person or party.

| Field | Design Question |
|---|---|
| Function | What human or system task does the component perform? |
| Authority | What may the component propose, change, initiate, or complete? |
| Consequences | Who is affected, and how, when the output is correct or erroneous? |
| Limits | Which situations, data, user groups, and decisions are outside scope? |
| Control | Who observes the output, verifies it, and makes significant decisions? |
| Recovery | How can the action be stopped, a controlled state restored, and work resumed? |

The system boundary includes the technical component, data, interfaces, people, organizational roles, external services, and procedures on which the outcome depends. Include intermediaries and people who are affected without direct interaction with the system. In child-related, educational, clinical, social, and other dependent contexts, separately specify the authority of the child or user, the authority of the adult or institution, and acceptable limits on replacing independent action.

#### Data, Context, and Output Provenance

Specify data purpose, provenance, currency, completeness, quality, access conditions, and permitted uses. Account for groups and situations underrepresented in source data and for the consequences of misclassification or erroneous personalization. The domain projection specifies legal grounds, sector standards, and technical procedures with involvement from relevant specialists.

To verify a consequential action, retain a record of the AI output’s provenance. Include the model or service used, its version when available, significant input context, sources used, transformations of the output, and limitations. The extent of the record depends on the risk and the cost of error. A brief trace suffices for a low-risk supporting function. A critical action requires stronger traceability and independent verification.

Show users and responsible specialists the information they need to decide. Represent confidence, missing data, source conflicts, and excursions beyond the scope of applicability in forms appropriate to the activity. A model explanation provides supplementary evidence. Acceptance depends on verifiable outcomes, conditions of application, and observable consequences.

#### Actual Human Control

Actual control requires visibility of state and the ability to verify a rationale, redirect a process, cancel an action, stop the component, and restore work. The responsible person must have authority, competence, time, and access to the necessary context. A formal confirmation has substantive force only when these conditions are met.

High speed, large volumes of decisions, or complex models require a control interface that supports substantive participation. The design provides for prioritizing cases, accessing critical grounds, choosing alternatives, and referring questions to a specialist. If a person cannot verify the outcome in the time available, limit the component's authority, reduce its speed, add controls, or reallocate functions.

#### Verifiability and Acceptability Criteria

For each significant function, establish the conditions under which the output is fit for use. Verify typical and edge scenarios, missing data, conflicting signals, input errors, operation beyond applicable conditions, and interaction with other components. Tie the criterion to observable system behavior and human activity, and use technical metrics of a model within their evidential scope.

Match testing to the cost of error and reversibility of consequences. A low-risk recommendation may be deployed gradually on a limited scale with observation. A critical function requires prior confirmation, independent analysis, and an established shutdown procedure. Record residual uncertainty with a risk owner, time horizon, and conditions for repeated verification.

#### Error, Cancellation, and Recovery

For significant functions, determine in advance how to detect errors, stop safely, cancel, roll back, use a fallback method, and restore shared state. Assess cancellation by its actual consequences. Deleting a record, making a financial transaction, performing a physical action, publishing, changing access, and making a decision about a person require different mechanisms. An irreversible action needs stronger advance verification.

The system must remain controllable if the model, external service, data, or communication channel becomes unavailable. Fallback operation maintains a critical function or moves the system to a safe restricted state. Tell the user and operator what changed, which capabilities are temporarily unavailable, and who owns recovery.

Incident response includes containing consequences, retaining required records, notifying responsible parties, restoring operation, and analyzing the cause. Changes to the model, data, provider, authority, or operating conditions are changes to the system under design. Assess their impact and verify affected requirements again.

#### Life Course and Cumulative Exposure

Evaluate the AI component over a time horizon appropriate to its role. Immediate usefulness can coexist with dependence, skill weakening, shifts in choice, and displacement of communication, play, movement, rest, or independent action. In environments used by children and adolescents, check the developing function, the adult's role, available alternatives, intensity of personalization, and the possibility of gradually reducing support.

Limit personalization to user goals and conditions of acceptability. Disclose significant changes in mode, preserve choice, and provide an exit from the adapted route. Exploiting vulnerability, emotional state, or limited attention to increase retention constitutes a conflict of interest and requires a separate decision on acceptability.

The AI component specification covers function, authority, data, output provenance, affected participants, verification methods, stopping and recovery modes, responsibility, residual risk, and conditions for reconsideration. The domain projection adds applicable standards, testing methods, and professional requirements.

### 15.2. AI as a Design Tool and Substantive Human Control

AI can be used at different design stages to search for information, analyze situations, generate alternatives, prepare requirements, model, and produce text, diagrams, code, tests, and documentation. For each use, explicitly allocate functions among the person, team, and tool. Human owners retain responsibility for problem formulation, definition of the target state, approval of requirements, assessment of acceptability, and acceptance decisions.

#### Allocation of Functions

Before using AI, specify its task, available context, permitted sources, output format, and verification method. The tool can search, analyze, generate, transform, or assist with verification. Keep generation of a proposal and confirmation of its correctness distinct. Accept an output only with verification beyond the output itself.

| Stage | Permissible AI Contribution | Required Action by a Person or Team |
|---|---|---|
| Problem formulation | Structuring material and identifying questions and alternate formulations | Define the problem, target state, system boundary, and decision criterion |
| Search and analysis | Collecting candidate materials, comparing, extracting, and provisionally classifying them | Verify sources, coverage, currency, and what conclusions are permissible |
| Design | Generating options, scenarios, models, and preliminary specifications | Compare alternatives, assess consequences, and approve requirements |
| Implementation | Drafting code, configurations, text, diagrams, and test materials | Perform competent review, testing, and dependency analysis |
| Evaluation | Assisting with data processing, defect detection, and report preparation | Determine verification design, interpret outcomes, and bound conclusions |
| Transfer | Assembling documentation and change summaries | Confirm completeness, versions, open questions, and acceptance of ownership |

#### Candidate Status and Provenance

An AI-generated artifact remains a candidate until it passes competent verification. Coherent text, a working individual example, or a passed autogenerated test establishes only part of what is needed to confirm design requirements. Acceptance depends on connection to the original task, checking assumptions, testing under the stated conditions, and assessing consequences for the system as a whole.

For significant artifacts, retain provenance and transformation history. Record the task, tool or model, version where available, significant input context, output obtained, human changes, checks performed, defects found, and the acceptance decision. This requirement applies to text, code, models, sets of requirements, analytical conclusions, visuals, and test scenarios when they influence a design decision.

Verify that external data and materials are permitted, current, and fit for the context. Give AI access to confidential information, personal data, restricted architecture, or protected material only in an authorized environment and to the extent necessary for the task. Account for potential data retention by an external service, reuse of content, and disclosure of internal information.

#### Independent Verification Proportionate to Risk

Select the verification method according to risk, novelty, reversibility, and cost of error. A low-risk draft can be checked by the direct task owner. A decision affecting safety, rights, resources, major architectural features, or an irreversible action requires greater independence and relevant specialist competence.

Give the verifier the original problem formulation, constraints, and acceptance criteria. Verification includes comparison with primary sources, an alternative solution, testing, analysis of edge cases, a search for missed dependencies, and checking recovery after an error. For code and formal models, automated tools supplement substantive analysis. The domain and risk determine the scope of verification.

A person retains the right to reject the output, request revision, choose a different method, or stop using the tool. The organization must provide the time, authority, and resources to exercise that right. A verifier accountable for an outcome must have the ability to change a decision.

#### Retaining Competence and Recoverability

The workflow must retain the competence needed to frame a task, verify and correct results, and recover work when AI is unavailable. The degree of independence required depends on role and criticality. Training, error review, periodic performance of key actions without automated support, role rotation, and checks that people can explain an accepted decision can sustain it.

AI can provide scaffolding for learning the structure of a task or a way of acting. Define the conditions for reducing support, acting independently, and transferring capability to a new context. Continuous maximum assistance can hide a lack of competence when the team does not assess dependence.

Monitor changes in the quality of human participation. Risk indicators include inability to reconstruct the decision process, uncritical acceptance of suggestions, decreasing diversity of alternatives, weakened verification skills, and higher cost of work when the tool is unavailable. These indicators call for reconsidering the allocation of functions, training, or mode of use.

#### Contextual Evaluation of Performance

Evaluate the effects of AI in the specific activity across the full path of the outcome. Local time savings can coexist with more verification, rework, integration defects, coordination load, or delayed cost. Assess quality, speed, the number of returns for revision, stability of results, effects on learning, and the team's ability to keep working when conditions change.

The effect depends on the task, participants' experience, project maturity, access to context, tool quality, and organization of verification. A universal estimate of speed or quality would obscure these differences. Pilot outcomes apply to the investigated conditions. Transfer to other roles, domains, or tool versions requires separate grounds.

#### Responsibility in a Distributed Team

In a distributed cognitive system, identify the owners of problem formulation, input data, verification, integration, and final acceptance. A transfer includes the artifact version, context used, open questions, limitations, and completed checks. Recipients confirm which part of the outcome they accept into their work and which checks remain necessary.

Organizational responsibility belongs to people and institutions with authority to manage the process and its consequences. Stop or restrict tool use when the team cannot provide the necessary context, verification, data protection, or recovery.

Designing the use of AI produces a record of the allocation of functions, provenance and verification requirements, decision owners, conditions for retaining competence, performance evaluation criteria, and reasons for reconsideration. Include this record in the design outcome package and update it when the model, tool, data, team, or conditions of activity change.

## 16. Evaluating Outcomes and Bounding Conclusions

Evaluation of a design outcome in HND serves three distinct purposes. First, it describes **what changed** in useful activity, cognitive cost, control, recoverability, learning, collaboration, and distribution of consequences. Second, it establishes **what decision the evidence supports**, how well verification matches risk, and how far conclusions about causality and transferability can reach. Third, it examines **what may emerge later**: dependence on the environment, loss of skills, displacement of important activities, transfer of cost to other roles, and reduced ability to continue after conditions change.

| Evaluation Task | Main Question | Required Outcome |
|---|---|---|
| Outcome profile and evidential roles | What changes are observed, and what does each kind of data support? | A multidimensional profile with limits on interpretation and residual uncertainty |
| Verification design | Are the grounds sufficient for this decision and cost of error? | Verification design, supported conclusion, residual risk, and bounds of transferability |
| Delayed and cumulative effects | Does the outcome persist over time and outside the supporting environment? | Time horizons, indicators of dependence and displacement, and conditions for further verification |

Perform these tasks together because a strong local outcome can coexist with weak evidence or an unfavorable long-term trajectory. Define the evaluation before interpreting data: identify critical properties, acceptable trade-offs, and the decision that would follow from each possible result. Distinguish activity indicators, observations of behavior, self-reports, system state, and distributed consequences. Each data source has weight within its evidential role.

When AI is used, also verify output provenance, changes in authority, the practical ability to verify as a human, continuity when the tool is unavailable, and effects on competence. Complete the evaluation by recording the supported conclusion, residual risk, decision owner, and conditions under which the outcome must be reconsidered.

### 16.1. Outcome Profile and Evidential Roles

The outcome profile connects expected change with observational data, time horizon, and limits on what can be concluded. Its dimensions depend on the design problem, life context, criticality, mode of exposure, and cost of error. The multidimensional profile makes improvements, persisting constraints, regressions, and uncertainties visible together.

#### Structure of the Evaluation Profile

For each significant dimension, record:

1. the starting state and object of observation.
2. the required direction of change: improve, preserve, prevent deterioration, or investigate an uncertain effect.
3. the observable sign or indicator.
4. the data source and its evidential role.
5. observation conditions and time horizon.
6. critical constraints and unacceptable regressions.
7. residual uncertainty.

A project can show changes in different directions across dimensions. Greater speed may coexist with more errors, weaker comprehension, a transfer of coordination load to another participant, or poorer independent transfer. Report these changes separately. Keep any critical deterioration in safety, rights, actual control, or recoverability visible even when average outcomes improve.

#### Evidential Roles of Data

Data differ by what they measure, how they are collected, and the type of conclusion they support.

| Data Source | Main Evidential Role | Typical Limit on Interpretation |
|---|---|---|
| Outcome of useful activity | Quality, completeness, stability, and timeliness of the outcome | Mechanisms, perceived cost, and delayed effects require additional evidence |
| Observation of activity | Action sequence, errors, workarounds, assistance, interruptions, and recovery | Depends on the scenario, observer, and visibility of internal work |
| Self-report and interview | Perceived cost, understanding, confidence, sense of control, and reasons for a choice | Depend on accurate recall, expectations, the desire to give a socially acceptable answer, and whether the participant notices the difficulty of the task |
| System and process data | Events, delays, returns, changes, use of functions, failures, and transfers | Recorded behavior provides limited evidence of usefulness, voluntariness, or recovery |
| Expert analysis | Conformance to requirements, identification of failure scenarios and professional risks | The conclusion depends on expertise, completeness of context, and applicable discipline |
| Data from other system participants | Distribution of load and effects on intermediaries, operators, people close to the direct user, and institutions | A direct user's local outcome covers only part of the distributed system |

Immediate measures show performance and local responses to the solution. Delayed measures show persistence, learning, dependence, re-entry, recovery, and transfer to new conditions. Choose the horizon to match the mechanism. The effect of an interface error may appear in one session, while skill development or displacement of recovery requires repeated observation.

#### Data Quality and Scope

Before combining data, check completeness, provenance, currency, and fit with actual conditions. Record missing observations, attrition, and procedural changes as limitations and keep them visible in any aggregate results. For system logs, separately record the events captured and the forms of human work that the logs cannot show.

Include participants representing use profiles with critical differences. Average values can hide unacceptable regression in a small group, so examine results by relevant conditions and functional profiles. Define groups and grounds for comparison before the final interpretation to prevent selective searching for positive effects.

#### Reconciling Sources

Disagreement between sources is a substantive finding. High satisfaction alongside more errors may indicate hidden complexity or limited awareness of the consequences. An improvement in a system metric accompanied by more manual coordination is grounds to check whether some of the work has shifted to other participants. Where an action cannot be undone, an absence of recorded failures leaves the risk unverified.

Start interpretation by asking which object each source reflects. Combine data only after checking compatibility of units of analysis, conditions, and time horizons. If sources conflict, preserve the discrepancy, refine the hypothesis, and identify an additional check before aggregation.

#### Self-Regulation and Accurate Perception of Complexity

The profile includes the ability to understand the system's state, calibrate confidence, recognize limits of competence, and choose when to verify, seek help, or stop. Smooth interaction and high perceived confidence can coexist with an erroneous working model. Compare self-reports with actual outcomes, behavior under uncertainty, and ability to explain the rationale for a significant decision.

For a distributed cognitive system, separately assess access to shared state, knowledge of how expertise is distributed, quality of result transfer, and ability to detect when an owner is missing. Assess system-level loss of context and hidden workload shifted to another role independently. A good individual indicator is insufficient to make those losses acceptable.

#### Presenting the Outcome

Present the outcome as a multidimensional profile with an explicit status for every dimension: confirmed under the specified conditions, partly confirmed, unconfirmed, worsened, or requiring research. State the grounds, scope of applicability, and residual uncertainty for each. A composite indicator can serve as a supplementary local tool if its composition is transparent and critical properties and contradictions remain visible.

The profile is sufficient when it allows people to distinguish observed effects from interpretations, shows how consequences are distributed, and supports a specific design decision. It is a basis for context-specific choice among design options.

### 16.2. Verification Design, Causality, and Transferability

Design verification around the decision that must be made. Determine whether the purpose is to select a concept, confirm a requirement, authorize limited rollout, scale up, change the authority of a system, or stop work. Then set the required strength of evidence, acceptable uncertainty, and cost of an erroneous decision.

#### Verification Question and Decision Criterion

A verification question links a design assumption to useful activity and an observable result. It identifies:

- the object or mechanism to verify.
- the participants and conditions.
- the expected change.
- unacceptable regressions.
- the decision that will follow.
- which data count as sufficient for that decision.

Formulate the acceptance criterion before interpreting results. It may cover functional performance, absence of critical failure, retention of control, recoverability, acceptable load, and fulfillment of domain constraints. If the data cannot distinguish among design options, revise the verification before expensive or irreversible rollout.

#### Verification in Useful Activity

Verify a solution in the activity for which it is intended or in a justified approximation. Include typical conditions, significant variations, interruptions, errors, incomplete data, role changes, and recovery modes. Alongside testing individual elements, analyze their interaction with the rest of the system.

For highly critical functions, simulate situations in which an erroneous action would be hard to detect or reverse. In environments for learning or development, assess independent action after reducing support. In distributed work, assess state transfer, coordination load, and acceptance of responsibility. For an AI component, examine operation outside applicable conditions, quality of human control, changes to the model or data, and the ability to continue critical activity without the component.

#### Proportionality to Risk

The consequences of error, reversibility, scale of impact, uncertainty, and ability to detect a problem after rollout determine the depth of verification. A low-risk, reversible decision may need only limited verification with observation and rapid rollback. A decision with serious, distributed, or hard-to-reverse consequences requires more rigorous analysis, independent verification, a safe operating mode, and confirmation under relevant conditions.

Collect enough evidence for the decision. Excessive verification can delay beneficial change, increase cost, and add load for participants. Insufficient verification shifts uncertainty into operation without a clear owner. Record the choice together with its rationale and residual risk.

#### Comparison and Alternative Explanations

A conclusion about an effect requires distinguishing what the solution contributed from other changes. Depending on the task, compare with the starting state or an alternative, introduce components in sequence, make repeated observations, or use control conditions. Select the method to fit the verification question, data availability, and acceptability of intervention.

Consider alternative explanations: participants learning the procedure itself, novelty, changes in motivation, additional attention, changes in team composition, a parallel procedural change, selection of successful cases, and participant attrition. In a complex sociotechnical environment, several components may contribute causally. State the conclusion at the level of the mechanism or contribution the evidence supports and retain uncertainty about its precise share of the effect.

#### Combining Methods

A complex decision often requires complementary methods. Observation shows the actual sequence of action. A failure scenario tests resilience and recoverability. Interviews reveal reasons for choices and perceived control. System data show event frequency and distribution of load. Combine methods to address gaps in individual sources. Each method should answer a specific verification question.

Changing an operational system requires verifying the new component and the transition from the previous state. Data migration, temporarily parallel processes, training, changes of roles, and removal of the earlier route can each introduce risks. Finish the transition once the new mode has been shown to operate and recovery is available.

#### Causality and Supported Conclusions

Correlation, topical relevance of a source, and before-and-after comparisons provide insufficient grounds for causal claims on their own. The strength of a causal conclusion depends on the design, sequence of events, consistency of data, testing of alternative explanations, and reproducibility. State conclusions at the level the data support.

The strength of supported conclusions varies:

| Level of Evidence | Supported Conclusion |
|---|---|
| Observation of a single case | A problem, opportunity, or mechanism hypothesis has been identified |
| Repeated observation under specified conditions | The effect is consistently associated with the solution in the verified context |
| Justified comparison of alternatives | The selected option performs better on the stated criteria within known constraints |
| Design that can isolate the contribution of a solution | Evidence supports a causal contribution within the system and conditions verified |

Risk may be present before a causal effect has been established. For critical outcomes, a plausible mechanism and high cost of error can warrant a constraint or additional verification.

#### Transferability of Outcomes

Assess transferability in relation to specific differences: participants, life stage, competence, language, culture, physical environment, organization, scale, intensity of use, device, data, and allocation of responsibility. Apply a local pilot result only to settings whose relevant similarities can be justified.

Scaling up can change coordination, delays, quality of support, rare failures, and allocation of load. Moving to another age group or functional profile can change a setting's developmental or compensatory effect. Treat each significant difference as a transfer hypothesis and verify it separately where needed.

#### Measurement Burden

Collecting data affects activity. Additional surveys, observation, event logging, and interviews can raise cognitive cost, change behavior, affect privacy, and exclude people who have difficulty participating in the procedure. For each measure, assess whether it is necessary, minimum scope, means of obtaining consent, data protection, and impact on the result.

Evaluate passive logging as well. Availability of system data alone establishes little about the safety or sufficiency of collection. Prefer the smallest necessary set of data combined with targeted, in-depth checks. Retain direct measures when a critical decision requires them and indirect indicators are insufficient.

#### Residual Risk and Decision

Complete verification with a record of supported and unconfirmed requirements, scope of use, alternative explanations, residual risk, and conditions for checking again. Possible decisions include acceptance, limited use, revision, further research, transfer to the program, or stopping.

Sufficient verification supports a specific decision under specified conditions. Keep observing or verify again when scale, system composition, data, or life context changes.

### 16.3. Delayed Effects, Dependence, Displacement, and Recoverability

Delayed and cumulative effects occur when regular interaction with an environment changes ways of acting, the allocation of functions, expectations, skills, recovery patterns, or the availability of alternatives. These effects may be invisible in one session and emerge with prolonged use, withdrawal of support, changes in conditions, or scaling. The exposure mechanism determines the appropriate verification horizon, which can extend beyond the pilot.

#### Map of Cumulative Exposure

For a regularly used environment, describe frequency, intensity, duration, age or life stage, role of intermediaries, and conditions for leaving. Analyze direct consequences for the user and distributed consequences for people close to them, specialists, operators, organizations, and institutions.

| Type of Effect | What Can Accumulate | Indicators to Check |
|---|---|---|
| Dependence on support | Inability to keep acting without a cue, automation, or particular service | Increasing reliance on support, lower independent performance, lack of a fallback method |
| Skill change | Loss of practice, weaker error detection, narrowing of the working model | Performance after reducing support, actions in a new situation, quality of explanation and correction |
| Displacement of activity | Less sleep, movement, play, communication, independent activity, or low-stimulation recovery | Changes in how time is spent, consistency of transitions, accessibility and actual use of alternatives |
| Cost transfer | Additional verification, coordination, correction, and responsibility for another role or later stage | Hidden manual work, queues, repeated transfers, support load, and consequences of failures |
| Change in self-regulation | Reduced ability to stop, switch activities, judge complexity, and choose help | Responses to a pause, stopping, uncertainty, error, and absence of a personalized route |
| Institutional dependence | Lock-in through a provider, data, competence, or procedure that makes change difficult | Exit cost, compatibility, migration options, and availability of an alternative mode |

Acceptability of support depends on its intended role. Scaffolding must allow reduction and independent transfer. Compensatory support must remain accessible and reliable. Permanent automation of a critical function needs a fallback and trained participants. A mismatch between the stated role and actual dependence gives rise to risk.

#### Retaining Skills and the Ability to Continue

For functions delegated to the environment, define the minimum human or organizational competence required to verify, redirect, and recover. Assess retained competence through actions taken in the event of error, incomplete data, or an unavailable component. Formal training needs practical demonstration for a finding of readiness to resume control.

Test fallback methods periodically when skill loss increases the cost of failure. The frequency and depth depend on criticality and the pace of change. In a low-risk everyday environment, an accessible alternative and clear exit are sufficient. Critical activity requires practice, observable capability, and organizational support.

#### Displacement and the Structure of Life Contexts

Evaluate a regularly used environment through the activities it supports and those it makes less accessible. Engagement and perceived relief alone are insufficient evidence of recovery. A setting for entertainment or relief may help people switch activities while sustaining stimulation and making it harder to move to sleep, physical activity, communication, or independent play.

For children and adolescents, separately examine free play, joint attention, language interaction, movement, ability to wait, independent initiation, and ability to spend unstructured time. For adults, examine recovery from work, family coordination, physical activity, and ability to maintain boundaries between modes. In later life, examine independence, social participation, availability of help, and risk of unnecessary replacement of retained functions.

Displacement analysis covers the availability of alternatives, quality of transitions, and distribution of decisions. An alternative must be usable in practice even when reward design, notifications, personalization, or organizational procedures discourage it.

#### Distribution and Reversibility of Consequences

A cumulative effect can benefit the direct user and disadvantage another role. Automating self-service, for example, can shorten local action and add load for support, family, or operators handling exceptions. Longitudinal evaluation identifies who takes on verification, correction, emotional work, and responsibility.

Assess reversibility at the level of skills, data, established routes, organizational competence, and contractual dependencies. Reversing a change requires restoring prior activity without loss of quality or safety, beyond simply disabling a technical function.

#### Verification Horizons

Verification spans several horizons:

- **immediate**: activity performance, errors, state, and ability to stop.
- **repeated use**: stability after adoption and on returning to the task.
- **transition**: action after reduced support or a change of role, device, team, or context.
- **cumulative**: changes in skill, patterns of activity, dependence, and allocation of cost.
- **system-level**: effects of scaling, institutional entrenchment, and changes in provider or data.

The domain projection sets the calendar length of each horizon. Specify in advance which mechanism could become visible in the selected period. A short observation supports conclusions only about immediate effects. Long-term development of a function requires a matching horizon, with the direction of change established relative to the starting state.

#### Transitions and Withdrawal of Support

Some delayed effects become apparent only when the operating mode changes. Verify reduced prompting, personalization turned off, service unavailability, a change of participant, return after a pause, and transfer to a new environment. For scaffolding, assess independent transfer. For compensation, assess retention of function when the supporting means changes. For automation, assess failure detection and safe continuation.

Design the exit from the environment in advance. Users and organizations need access to their data, decision history, an alternative route, and a clear account of what happens when they stop. Difficulty of exit is part of the outcome, especially for children, users who depend on support, and institutions with limited ability to change providers.

Verify a case where the tools still operate and a material change in conditions makes the prior approach insufficient. Observe detection of change, reconstruction of the grounds for an alternative, choice of the level to reconsider, and recovery of an adequate outcome. Also examine changes under which the earlier solution remains applicable. Measure time, full cost, retention of critical functions, and later ability to apply the approach that was learned.

#### Triggers for Renewed Verification

Repeat verification when a function, authority, interface, model, data, participant group, scale, frequency of use, target group, legal conditions, or available alternatives change. Further triggers include more errors, requests for help, manual coordination, conflicts of responsibility, signs of dependence, or displacement of significant activities.

Assign each trigger an owner, the data needed, and a possible decision. A weak signal may prompt observation or limited research. A confirmed critical regression calls for limiting authority, changing the architecture, restoring a safe mode, or stopping use.

#### Bounds of Longitudinal Conclusions

Record the observed horizon and conditions of longitudinal evaluation. Distinguish immediate effects, sustained change in the verified context, and hypotheses about a life trajectory. Observation of one group, even for an extended period, supports conclusions within the bounds of life stage, culture, and patterns of use represented.

The outcome includes verified effects, open risks, signs of dependence and displacement, recoverability, cost distribution, and conditions for reconsideration. A short-term gain may be implemented only with visible longitudinal risk, an owner for observation, and the ability to change or stop the solution.

## 17. Completing Design Work and Choosing the Next Action

Completing design turns the materials and verification results into a recorded decision with named owners, a scope of application, and conditions for reconsideration. A cycle closes when the reasoning can be traced from the original problem and system boundary through the requirements, selected solution, verification results, and next action. Completion requires both a decision and a traceable record. A prototype, implemented component, or favorable indicator is part of the evidence package.

The final decision record includes six required elements:

1. **Accepted outcome.** Identify the decision, configuration, or change accepted, and state the contexts, user groups, operating modes, and time horizon for which it applies.
2. **Decision rationale.** Record the data used, verification results, assumptions, and limits on causal or transferable conclusions. Preserve uncertainties after selecting an option.
3. **Residual risk and cost.** Describe known constraints, unresolved risks, possible transfers of load to other roles and stages, and consequences of failure, dependence, or displacement of significant activity.
4. **Ownership and authority.** Assign responsibility for implementation, operation, effect monitoring, corrective decisions, and stopping use. In a distributed cognitive system, record who accepts the outcome and where shared responsibility and individual authority begin and end.
5. **Conditions of application.** Define scope, permissible modes, limits of scale, and requirements for preparation, support, fallback methods, and recovery.
6. **Reconsideration.** Set a date, event, or observable indicator for reassessment. Changes in context, technology, AI model, team, user group, regulatory requirements, scale, frequency of use, or observed consequences can trigger review.

| Next Action | Condition | Required Record |
|---|---|---|
| Implement or continue using the solution | Requirements are met, verification is sufficient for the cost of error, and an authorized owner accepts residual risk | Scope, owners, operating constraints, observation plan, and review triggers |
| Use on a limited scale or run a pilot | The solution shows promise and transferability, scale, or delayed effects need more verification | Pilot boundaries, protected groups, stopping criteria, and data for deciding whether to expand |
| Reconsider the decision | The problem and requirements persist and the architecture fails to deliver the required outcome profile | Discrepancy, point to revisit in the cycle, owner, and schedule for redesign |
| Refer to research | The decision depends on an unknown mechanism, causal relationship, affected group, or long-term effect | Research question, supportable conclusion, and material to return to design |
| Refer to the program | Further action depends on the portfolio, resources, sequencing, scale, or an institutional decision | Local outcome, external dependencies, required program decision, and remaining local responsibility |
| Stop or decline to deploy | Risk, conflict of interest, lack of control, or insufficient evidence is incompatible with the cost of error | Reason to stop, affected commitments, safe exit, data retention, and conditions for possible resumption |

A decision to implement applies within its specified scope. It confirms that a particular package is sufficient for a defined action under particular conditions. Changes in the environment can make prior verification insufficient even when the technology still operates. The final record must distinguish a verified property from an assumption, temporarily accepted risk, or question left for later observation.

Check the completeness of transfer when closing the cycle. The recipient needs access to the system boundary, requirements, constraints, key decisions, verification outcomes, known failure scenarios, fallback modes, and grounds for reconsideration. Transfer is complete after explicit acceptance of ownership and confirmation of authority to act if outcomes diverge from expectations. Filing the materials alone leaves future work without an owner.

For decisions affecting development, learning, recovery, dependent groups, or prolonged use, include a longitudinal observation plan. Record indicators of lost independence, weaker skill transfer, changes in patterns of rest, or displacement of sleep, movement, play, communication, or other important activities. For AI systems, also retain the model version, provenance of significant artifacts, allocation of human and automated authority, and requirements for renewed verification when the model or data change.

Closure also entails managing the cycle's materials. Retain the current outcome package, key decision log, connections between requirements and checks, rejected alternatives, open risks, and next action selected. The archive must make it possible to recover the reasons for decisions and revisit them without sorting through indistinguishable intermediate files. Identify superseded versions and keep the current decision unambiguous.

Return to an earlier stage if the problem, system boundary, required function, cost of error, or sufficiency of evidence changes. Start a new cycle for a new context, scale, group, technology, or life stage. Move to operational monitoring when the solution is accepted and its resilience and delayed effects still need to be checked. The final record preserves continuity in each case. The next participant receives the outcome with its rationale, constraints, assignment of responsibility, and conditions for reconsidering or ending its use.

# Appendix 1. Initial Design Problem Description Form

Use this form before detailed diagnosis. It defines the minimum information needed to justify starting design work: the original signal, observed mismatch, required state, system boundaries, affected contexts, and constraints. The completed form records the problem formulation while leaving the causal mechanism and choice of solution open.

## 1. Initiative Record

| Field | Entry |
|---|---|
| **Working title** |  |
| **Initiator** | Person, team, organization, or public institution |
| **Owner of the initial description** |  |
| **Date and version** |  |
| **Expected scale** | Individual case, group of cases, process, product, space, organization, or interorganizational system |
| **Preliminary route** | Observation, diagnosis, research, design, specialist review, or stopping work on the current formulation |

## 2. Initial Signal

| Field | Entry |
|---|---|
| **What prompted the work** | Observation, recurring difficulty, error, incident, change in conditions, new risk, requirement, opportunity to improve, or proposed solution |
| **Where and when the signal appears** | Situations, tasks, locations, devices, processes, frequency, and duration |
| **Who is affected** | People, groups, roles, teams, organizations, and participants who depend on support |
| **Observable consequences** | Effects on comprehension, action, recovery, learning, safety, coordination, access to participation, outcome quality, or resources |
| **Source of information** | Observation, process data, report, incident, interview, test, study, regulatory requirement, or other grounds |
| **Current assumptions** | Interpretations, causal explanations, and expected effects that require verification |

## 3. Initial Design Problem Formulation

| Field | Entry |
|---|---|
| **Observed mismatch** | The property of the environment, process, product, or organization that hinders required activity or creates excess cost and risk |
| **Required human function** | What a person or distributed cognitive system needs to understand, retain, choose, perform, verify, transfer, learn, or recover |
| **Current state** | How the activity is actually organized now |
| **Target state** | The observable capabilities and conditions that must be secured |
| **Criterion for distinguishing the states** | Observable signs that distinguish the current and target states independently of any preselected solution |
| **Initial working hypothesis** | Properties of the task, environment, or organization that may sustain the mismatch |
| **Alternative explanations** | Other causes consistent with available information |

## 4. Boundary of the System under Consideration

| Field | Entry |
|---|---|
| **System of interest** | Product, service, process, space, organization, infrastructure, or a combination of these |
| **Included components** | People, roles, interfaces, physical objects, data, rules, AI components, communication channels, and organizational conditions |
| **External dependencies** | Standards, providers, adjacent processes, institutions, infrastructure, and mandatory procedures |
| **Responsibility of the current initiative** | Components and decisions that can be changed within this initiative |
| **Excluded elements** | Anything outside current authority, budget, professional competence, or acceptable risk |
| **Owners of adjacent elements** | Who is responsible for excluded elements and how the initiative needs to work with them |

## 5. Context of Use and Significant Differences

| Field | Entry |
|---|---|
| **Life context** | Learning, play, entertainment, rest and recovery, everyday life, communication, movement, care, work, institutional participation, or another context |
| **Life-course stage and functional profile** | Relevant characteristics of development, experience, independence, and sensory, motor, and cognitive capabilities |
| **Roles of adults, specialists, or institutions** | Mediation, support, authorization, control, protection of interests, and responsibility |
| **Typical conditions** | Time, place, duration, frequency, interruptions, multitasking, available means, and social situation |
| **Adverse and extreme conditions** | Failure, time pressure, high cost of error, incomplete data, stress, overload, limited accessibility, or absent support |
| **Groups that may be affected differently** | Differences that can change risk, accessibility, outcomes, or verification requirements |

## 6. Significance, Constraints, and Cost of Error

| Field | Entry |
|---|---|
| **Expected value of the change** | Human, organizational, societal, or economic outcome |
| **Cost of maintaining the current state** | Errors, time loss, rework, dependence, exclusion, adverse delayed effects, and other consequences |
| **Cost of an erroneous design decision** | Possible harm, difficulty of reversal, scale of propagation, and duration of exposure |
| **Mandatory constraints** | Safety, rights, ethical acceptability, privacy, accessibility, regulation, professional standards, and contractual requirements |
| **Specialist expertise needed** | Areas requiring involvement of domain specialists or a mandatory verification procedure |
| **Resource constraints** | Time, data, expertise, infrastructure, budget, and ability to observe |

## 7. Decision on the Next Action

| Option | Selection Condition | Decision and Owner |
|---|---|---|
| **Continue observing** | The signal is insufficiently consistent or its consequences remain undetermined |  |
| **Proceed to diagnosis** | The problem has a verifiable scope, and the team needs to identify mechanisms, conditions, and available intervention targets |  |
| **Refer to research** | The decision requires information about causality, robustness, differences among groups, or transferability |  |
| **Start design** | The required function, system boundary, and sufficient diagnostic profile are established |  |
| **Refer to a specialist process** | The question involves mandatory standards, safety, rights, or medical, educational, engineering, or other professional competence |  |
| **Stop work on the current formulation** | The problem is unconfirmed or outside the scope of responsibility, or the proposed change lacks sufficient grounds |  |

## 8. Sufficiency Criterion

The initial description is ready for transfer when the next accountable participant can determine:

- what was observed and which parts are assumptions.
- the human function and target state under consideration.
- where the system boundary and scope of responsibility lie.
- for whom, in which contexts, and under what conditions the problem arises.
- the cost of error and the constraints that apply from the outset.
- the next action selected, who owns it, and what information still needs to be obtained.

# Appendix 2. Diagnostic Map of Cognitive Work, Mechanisms, and Conditions

Complete this map after the initial confirmation of the design problem. Its purpose is to describe the required activity, establish working hypotheses about mechanisms, identify sources of cognitive cost, and determine what conditions to account for when formulating requirements. The map distinguishes observations, interpretations, and unknown parameters.

## 1. Diagnosis Record

| Field | Entry |
|---|---|
| **Design problem** |  |
| **System of interest** |  |
| **Diagnosis owner** |  |
| **Collection period and methods** | Observation, interviews, activity analysis, process data, testing, incident analysis, research, or another method |
| **Participants and conditions** |  |
| **Limitations of materials** | Completeness, quality, availability, representativeness, and significant gaps |

## 2. Unit of Analysis

| Field | Entry |
|---|---|
| **Who or what performs the activity** | An individual, group, team, or distributed cognitive system |
| **Goal of the activity** | The outcome to be achieved or state to be maintained |
| **Participants and roles** | Who perceives, explains, chooses, acts, verifies, recovers, transfers, and bears the consequences |
| **Significant artifacts and means** | Interfaces, documents, physical objects, data, AI, tools, and external supports that affect how the activity works |
| **Temporal and spatial boundary** | Beginning, completion, re-entry, duration, location, and distribution of the activity |
| **External dependencies** | Adjacent teams, services, infrastructure, rules, specialists, and institutions |

## 3. Life Context and Mode of Activity

| Field | Entry |
|---|---|
| **Primary context** | Learning, play, entertainment, recovery, everyday life, communication, movement, care, work, institutional participation, or another context |
| **Nature of the activity** | Goal-directed task, free activity, exploration, social interaction, recovery, recurring domestic practice, or a mixed mode |
| **Life-course stage and functional profile** | Record relevant functions, experience, independence, and conditions of support. Age alone is insufficient as an explanation. |
| **Mediation** | Roles of parents, educators, specialists, managers, operators, digital agents, and institutions |
| **Frequency and duration of exposure** | One-time, periodic, or continuous exposure, session duration, and overall horizon of use |
| **Competing activities** | Sleep, movement, free play, communication, recovery, independent practice, and other activities that may be displaced |

## 4. Required Activity

Describe the required human work at each significant stage. Use the full cognitive cycle when the activity involves goal-directed comprehension, decision-making, and verification. Record the specific functional requirements of play, recovery, movement, and other contexts.

| Stage or Situation | Required Perception and Orientation | Working Model and Comprehension | Choice and Action | Verification of Outcome | Recovery, Learning, or Transfer |
|---|---|---|---|---|---|
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |

## 5. Observations, Interpretations, and Mechanism Hypotheses

| Situation | Observed Information | Interpretation | Working Mechanism Hypothesis | Alternative Explanation | What to Verify |
|---|---|---|---|---|---|
|  |  |  |  |  |  |
|  |  |  |  |  |  |

A working hypothesis should connect properties of the task, environment, or organization to the observed outcome. Record the degree of confidence separately and verify the hypothesis.

## 6. Cognitive Cost Profile

Describe the cost profile by component. The profile can remain multidimensional without a single universal indicator.

| Cost Component | Where It Arises | Who Bears the Cost | Observable Consequences | Compensatory Work | Possible Intervention Target |
|---|---|---|---|---|---|
| **Orientation and search** |  |  |  |  |  |
| **Building and updating a working model** |  |  |  |  |  |
| **Keeping the goal and context in memory** |  |  |  |  |  |
| **Choice, planning, and switching** |  |  |  |  |  |
| **Action and monitoring of execution** |  |  |  |  |  |
| **Verification and error detection** |  |  |  |  |  |
| **Coordination and state transfer** |  |  |  |  |  |
| **Re-entry and recovery** |  |  |  |  |  |
| **Learning and independent transfer** |  |  |  |  |  |
| **Emotional and motivational regulation** |  |  |  |  |  |
| **Sensorimotor and spatial load** |  |  |  |  |  |

## 7. Operating Conditions, Variability, and Criticality

| Area | Typical Conditions | Adverse Conditions | Significant Differences among Participants | Consequences of Error or Failure | Further Verification Required |
|---|---|---|---|---|---|
| **Task and workflow** |  |  |  |  |  |
| **Information environment** |  |  |  |  |  |
| **Physical and spatial environment** |  |  |  |  |  |
| **Roles and organization** |  |  |  |  |  |
| **Technical and AI components** |  |  |  |  |  |
| **Social mediation and support** |  |  |  |  |  |
| **Timing and cumulative exposure** |  |  |  |  |  |

Criticality depends on the combination of likelihood, scale of consequences, reversibility, availability of a fallback, and ability to detect an error in time.

## 8. Map of Interactions and Cost Transfer

| Element to Change | Expected Useful Effect | Reinforcing Relationship | Compensatory Relationship | Possible Transfer of Cost or Risk | Affected Role or Context | What to Verify |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |

## 9. Gaps in Evidence and Limits on Conclusions

| Field | Entry |
|---|---|
| **Verified information** |  |
| **Working hypotheses** |  |
| **Unknown parameters** |  |
| **Missing groups or conditions** |  |
| **Data unavailable in the current cycle** |  |
| **Decisions permissible under current uncertainty** |  |
| **Decisions requiring further research or specialist verification** |  |

## 10. Diagnostic Outcome

| Field | Entry |
|---|---|
| **Main mechanism or combination of mechanisms** |  |
| **Conditions that reproduce the problem** |  |
| **Functions required of the environment** |  |
| **Available targets for change** |  |
| **Elements to preserve** |  |
| **Unacceptable regressions** |  |
| **Preliminary design directions** | Several alternatives with implementation still open |
| **Additional evidence needed** |  |
| **Recommended next route** | Requirements formulation, research, specialist review, further observation, or stopping work on the current formulation |

## 11. Sufficiency Criterion

Diagnosis is sufficient for requirements formulation when:

- the unit of analysis, life context, and system boundary are defined.
- the required activity is described through observable functions.
- observations are distinct from interpretations and working hypotheses.
- the cost profile identifies where load arises and who actually bears it.
- variability, criticality, adverse conditions, and recovery methods are accounted for.
- cost transfers, possible conflicts, and unacceptable regressions are identified.
- evidential gaps and limits on conclusions are recorded.
- the next route and its owner are selected.

# Appendix 3. Requirements, Decisions, and Verification Form

This form keeps diagnosed functions, design requirements, selected solutions, and verification methods traceably connected. Use it iteratively. Record changes to requirements, alternatives, prototypes, or verification results in a new version. The domain projection, applicable standards, and professional methods determine specific technical parameters.

## 1. Record Details

| Field | Entry |
|---|---|
| **Design problem** |  |
| **System and design object** |  |
| **Requirements owner** |  |
| **Design decision owner** |  |
| **Person responsible for verification and acceptance** |  |
| **Version and date** |  |
| **Related diagnostic materials** |  |
| **Applicable standards and mandatory constraints** |  |

## 2. Function, Requirement, and Constraint

Each row describes one required function. State requirements in a way that allows comparison of different implementations.

| Required Function | Context and Participants | Observable Condition for Fulfillment | Design Requirement | Constraint or Unacceptable Regression | Criticality | Evidence and Limits on Conclusions |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |

State requirements through a property of the system or the conditions of activity. Specify a technology, interface pattern, or tool only when justified by a compatibility constraint or mandatory standard.

## 3. Alternatives and Design Decision

| Alternative | Functions It Supports | Main Assumptions | Expected Advantages | Cognitive Cost and Risks | Effects on Other Roles and Contexts | Reversibility and Recovery | Decision |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |

### Decision Record

| Field | Entry |
|---|---|
| **Selected alternative** |  |
| **Rationale for selection** | Connection to functions, constraints, risks, and available materials |
| **Rejected alternatives** | Reasons for rejection and conditions for reconsideration |
| **System trade-offs** | Which characteristics improve, which costs or risks are accepted, and by whom |
| **Compensatory measures** | Temporary measures, owner, duration, and conditions for removal or reconsideration |
| **Open questions** |  |
| **Reserve of available approaches** | Rationale, degree of verification, people with the relevant competence, and conditions for returning an option to consideration |
| **Cost of maintaining the reserve** | Required materials and competence, and periodic verification of availability |
| **Level and cost of transition** | Implementation, way of acting, requirements, or problem formulation, plus expected outcome, full costs, resources, and authority |

## 4. Prototype or Verifiable Representation of the Solution

| Field | Entry |
|---|---|
| **Prototype type** | Diagram, scenario, mock-up, physical sample, simulation, organizational procedure, technical prototype, or another verifiable artifact |
| **Functions and requirements to verify** |  |
| **What the prototype reproduces** | Significant properties of the task, environment, roles, data, and consequences |
| **What the prototype does not yet reproduce** | Scale, duration, actual risk, range of users, integrations, and other constraints |
| **Required fidelity and completeness** | Sufficient level for the current decision |
| **Conditions for safe use** | Access restrictions, supervision, fallback procedures, data protection, and stopping |
| **Criterion for moving to the next version** |  |

## 5. Verification Plan

| Field | Entry |
|---|---|
| **Decision verification must support** | Continue development, change the concept, permit a limited pilot, reject the solution, or refer the question to research or a specialist process |
| **Claim to verify** | A specific assumption about a function, risk, or condition of use |
| **Unit of analysis** | Person, group, task, process, system, episode, period, or another object of observation |
| **Participants and contexts** | Typical, adverse, and critical conditions, and significant differences among groups |
| **Scenarios and tasks** |  |
| **Observable indicators** | Actions, errors, model quality, recovery, transfer, independence, load, and other relevant characteristics |
| **Data sources** | Activity outcomes, observation, system data, self-report, expert analysis, and other sources with their roles stated |
| **Acceptance criteria** | Local criteria linked to the decision and proportionate to risk |
| **Unacceptable consequences** | Conditions for stopping or returning to a previous version |
| **Time horizon** | Immediate outcome, repeated use, transfer, delayed effect, and review date |
| **Measurement burden** | Effects of verification itself on the activity and how to limit those effects |
| **Limits on causal conclusions** | Conclusions the verification design supports and those that remain hypotheses |
| **Material change in conditions while tools still work** | Which change makes the prior approach insufficient, compared with conditions in which it remains applicable |
| **Detection and reconsideration** | Ability to report new conditions, consider objections, and access the rationale for alternatives and the necessary authority |
| **Maintaining and recovering the outcome** | Sufficiency criterion, detection time, level of decision revision, transition time, and full transition cost |

## 6. Verification Results

| Requirement or Claim | Observable Outcome | Data Source | Differences among Participants and Conditions | Adverse and Unexpected Effects | Confidence | Limits on Conclusions |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |

For each material change in conditions, link the outcome to the observed discrepancy, available alternatives, and selected level of decision revision. Record initial attainment of a sufficient outcome, maintenance, subsequent recovery, time, and full costs separately.

## 7. Residual Risk and Readiness for Use

| Area | Residual Risk | People Exposed | Detection Method | Prevention, Constraint, or Fallback Mode | Owner | Trigger for Reconsideration |
|---|---|---|---|---|---|---|
| **Comprehension and orientation** |  |  |  |  |  |  |
| **Action and verification** |  |  |  |  |  |  |
| **Recovery and transfer** |  |  |  |  |  |  |
| **Collaborative activity and responsibility** |  |  |  |  |  |  |
| **Safety, rights, and privacy** |  |  |  |  |  |  |
| **Dependence and delayed effects** |  |  |  |  |  |  |

## 8. Final Design Decision

| Field | Entry |
|---|---|
| **Status** | Continue development, revise, permit a limited pilot, accept for the specified scope, suspend, reject, or refer to research or a specialist process |
| **Permissible scope of use** | Participants, contexts, scale, duration, and conditions |
| **Accepted requirements** |  |
| **Unmet requirements and exceptions** | Rationale, owner, and review deadline |
| **Residual risk** |  |
| **Mandatory operating conditions** |  |
| **Owners of implementation, observation, and stopping** |  |
| **Next review date and triggering events** |  |
| **Materials for transfer** | Specification, prototype, verification results, constraints, decision log, and other artifacts |
| **Grounds and authority for reconsideration** | Level of the decision to change, recipient of new information, and person responsible for review |
| **Reserve of alternatives and transition resources** | Available approaches, conditions for use, maintenance and transition costs, and critical commitments |

## 9. Sufficiency Criterion

The record is ready for transfer or decision when:

- every significant function is linked to a verifiable requirement.
- the selected solution has been compared with alternatives and system trade-offs.
- the prototype reproduces the properties required for the current decision.
- the verification method is proportionate to risk and cost of error.
- outcomes, evidential roles, and limits on conclusions are recorded separately.
- residual risks, owners, and triggers for reconsideration are defined.
- the next participant can continue without reconstructing the rationale.

# Appendix 4. Transfer Forms

Use these forms when another owner must accept the outcome of the current stage: a research team, a developer, or the program. Transfer is complete once the recipient confirms the materials received, scope of the accepted decision, open questions, and responsibility for the next action. Sending a file or holding a meeting is only one step toward acceptance of ownership.

The three forms use a common transfer record and a specialized section. Complete the fields in proportion to risk, cost of error, and irreversibility of the next step. Critical or long-running decisions and those affecting people who depend on support require a fuller trace of evidence, constraints, and verification.

## 1. Common Transfer Record

| Field | Entry |
|---|---|
| **Transfer type** | Research question, specification to development, or outcome to the program |
| **Working title** |  |
| **Sending party** | Organization, team, role, and accountable person |
| **Receiving party** | Organization, team, role, and accountable person |
| **Package date and version** |  |
| **Grounds for transfer** | Decision made and reason the next action requires another owner |
| **System and scope of interest** | Object, boundary, contexts, participants, and significant external dependencies |
| **Required outcome of next stage** | Decision, knowledge, implementation, program action, or other expected outcome |
| **Package materials** | Documents, data, models, prototypes, decision log, verification results, constraints, and appendices |
| **Unresolved questions** | Matters the recipient must account for, verify, or return for clarification |
| **Restrictions on use** | Permitted contexts, groups, scale, duration, confidentiality, and other conditions |
| **Related owners** | People and workstreams whose decisions or resources are needed to proceed |
| **Transfer acceptance criterion** | What the recipient must confirm before starting the next stage |

## 2. Research Referral Form

Use this form when a design decision depends on information about a mechanism, causality, robustness, differences across groups, transferability, or delayed effects. It identifies the decision that research must support and distinguishes the observed fact, working interpretation, and testable hypothesis.

### 2.1. Research Request

| Field | Entry |
|---|---|
| **Design decision requiring research** | Which decision cannot yet be justified at the current level of uncertainty |
| **Research question** | A question that can be investigated through observation or testing and is linked to a specific decision |
| **Observed facts** | Verified events, actions, outcomes, and conditions stated independently of causal interpretation |
| **Working interpretation** | Proposed explanation of the observations and its current status |
| **Testable hypothesis** | Expected relationship among mechanism, conditions, exposure, and outcome |
| **Alternative explanations** | Competing mechanisms and factors the research must distinguish |
| **Unit of analysis** | Person, group, distributed cognitive system, episode, task, process, environment, or time period |
| **Participants and significant differences** | Life stage, functional profile, experience, independence, intermediary role, and excluded groups |
| **Contexts and conditions** | Typical, adverse, critical, and long-term conditions of use |
| **Required time horizon** | Immediate outcome, repeated use, transfer, delayed effect, or cumulative effect |
| **Observable indicators** | Data that could change the design decision |
| **Minimum sufficient outcome** | The conclusion that would allow design to proceed, change, be restricted, or stop |

### 2.2. Available Evidence and Research Constraints

| Field | Entry |
|---|---|
| **Available sources and data** | Provenance, currency, quality, and acceptable evidential role of each source |
| **Previous verification** | Design, participants, conditions, results, and limits on conclusions |
| **Missing information** | Gaps that prevent a decision |
| **Limits on causal conclusions** | Relationships that the current evidence cannot establish |
| **Risks and stopping conditions** | Safety, rights, development, dependence, privacy, and other constraints |
| **Acceptable measurement burden** | Limits on interference with participant activity and recovery |
| **Professional expertise required** | Ethical, medical, educational, engineering, legal, or other competence |
| **Materials expected on return** | Data, analytical report, uncertainties, proposals for the next decision, and limits on transfer |

### 2.3. Acceptance of the Research Question

| Field | Entry |
|---|---|
| **Accepted for research** | Yes, accepted with conditions, returned for clarification, or rejected with rationale |
| **Understanding of the decision the research supports** |  |
| **Refined question and design** |  |
| **Accepted constraints and groups** |  |
| **Accountable research owner** |  |
| **Deadline or event for return of the result** |  |
| **Questions referred back to the design team** |  |

## 3. Form for Transferring a Specification to Development and Implementation

Use this form once the architectural decision is made and the verifiable specification is prepared. It must let the implementation team understand the required human function, system boundary, constraints, system states, verification criteria, and consequences of deviation, while retaining scope for professional judgment about how to implement it.

### 3.1. Specification Package

| Field | Entry |
|---|---|
| **Target state and scope of use** | Participants, contexts, scale, duration, and significant conditions |
| **System of interest and scope of change** | Included components, external dependencies, and excluded elements |
| **Required human functions** | Comprehension, orientation, action, verification, recovery, learning, transfer, and other relevant functions |
| **Functional requirements** | Verifiable requirements that keep implementation choices open |
| **Cross-cutting constraints** | Safety, accessibility, rights, privacy, ethical acceptability, recoverability, and other mandatory conditions |
| **Selected solution** | Architectural principle, key components, and rationale |
| **Alternatives considered** | Rejected options, trade-offs, and reasons for the decision |
| **States and transitions** | Routine, edge-case, failure, fallback, and recovery modes |
| **Roles and authority** | Who initiates, accepts, verifies, cancels, recovers, and is accountable |
| **Interfaces between components** | Data, material, signals, responsibility, and transfer completion criteria |
| **Specific domain grounds** | Applicable standards, legal requirements, professional methods, and owners of their interpretation |
| **AI components or AI artifacts** | Authority, provenance, verification approach, logging, stopping, and human acceptance decision |

### 3.2. Verification and Change Management

| Field | Entry |
|---|---|
| **Prototype or solution representation** | What must be reproduced before full implementation |
| **Acceptance criteria** | Observable indicators that requirements are met, and unacceptable consequences |
| **Verification plan** | Scenarios, participants, conditions, data sources, independence, and time horizon |
| **Residual risk** | Known limitations, warnings, fallback modes, and owners |
| **Open engineering questions** | Decisions left to the developer and limits on discretion |
| **Triggers for returning to design** | Changes to the system boundary, inability to verify, new risk, cost transfer, or conflict among requirements |
| **Rules for changing the specification** | Rationale, owner, new version, impact assessment, and repeat verification |
| **Implementation materials to return** | Implemented version, change log, verification results, deviations, and current residual risk |

### 3.3. Specification Acceptance

| Field | Entry |
|---|---|
| **Package completeness** | Confirmed, confirmed with conditions, or clarification required |
| **Accepted implementation scope** |  |
| **Requirements and constraints understood** |  |
| **Agreed engineering matters** |  |
| **Implementation owner** |  |
| **Verification owner** |  |
| **Starting version** |  |
| **Specific requests for clarification** |  |

## 4. Form for Transferring an Outcome to the Program

Use this form when implementation requires coordination across several projects, owners, organizations, or institutions, as well as shared resources and a long sequence of changes. It conveys a locally justified outcome to the workstream responsible for portfolio management and scaling.

### 4.1. Grounds for Program Transfer

| Field | Entry |
|---|---|
| **Local design outcome** | Problem, target state, requirements, solution, verification, and residual risk |
| **Indicator that program coordination is needed** | Interdependent objects, several owners, shared infrastructure, a long trajectory, institutional change, or scaling |
| **Expected program action** | Inclusion in an initiative, formation of a program, division into projects, coordination of resources, research, or suspension |
| **Shared and local components** | What can be standardized and what requires renewed domain specification |
| **Dependencies across projects** | Sequencing, interfaces, commitments, data, infrastructure, and regulatory decisions |
| **Resource assumptions** | Competence, financing, data, infrastructure, schedules, and organizational readiness |
| **Stakeholders and owners** | Participants, decision-makers, affected groups, and intermediaries |
| **Scope of the effect the program commits to** | Verified outcome, scope of transfer, and remaining uncertainty |
| **Scaling risks** | Cost transfer, exclusion, loss of recoverability, cumulative effects, and changes in responsibility |
| **Requirements for renewed adaptation** | Contexts, life stages, and domains that require a new local cycle |

### 4.2. Program Decision and Feedback

| Field | Entry |
|---|---|
| **Accepted program route** |  |
| **Program coordination owner** |  |
| **Dependent initiatives and sequencing** |  |
| **Shared constraints and mandatory checks** |  |
| **Criteria for stopping, returning, and reconsideration** |  |
| **How outcomes are returned to local owners** |  |
| **Date or event triggering reassessment** |  |
| **Open decisions and accountable parties** |  |

### 4.3. Acceptance of Program Ownership

| Field | Entry |
|---|---|
| **Package accepted** | Yes, with conditions, returned for clarification, or referred to another workstream |
| **Accepted boundaries of the local outcome** |  |
| **Accepted dependencies and obligations** |  |
| **Decisions remaining local** |  |
| **Decisions accepted by the program** |  |
| **Owner of the next action** |  |
| **Grounds for changing priority, timing, or scale** |  |

## 5. Version Log and Transfer Confirmation

| Version | Date | Reason for Change | Sections Changed | Author of Change | Verifier | Acceptance Status |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |

Transfer is ready for completion when the recipient can recover the decision rationale, identify the scope of the accepted material, distinguish confirmed information from open questions, name the owner of the next action, and establish conditions for return or reconsideration. Acceptance applies to a specific version of the package. Significant changes require a new record and renewed agreement on the affected parts.

# Appendix 5. Domain Projection Contract

A domain projection specifies HND for a class of activity, environment, product, process, or professional field. It links the universal engineering and design grammar to domain objects, applicable standards, professional methods, the cost of error, and verification conditions. The projection preserves mandatory elements of the universal core while making the requirements more specific to the domain. Local rules and solutions retain their domain scope.

Use this contract to create or reconsider a domain projection and check compatibility. It applies to digital, physical, spatial, industrial, educational, organizational, clinical, infrastructure, and other domains in which the system under design materially affects a person or distributed cognitive system's activity.

## 1. Projection Record

| Field | Entry |
|---|---|
| **Domain projection name** |  |
| **Scope and purpose** | The class of system, activity, and design decision the projection is intended for |
| **Projection owner** | Organization, professional role, and person responsible for keeping it current |
| **Version and date** |  |
| **Intended participants** | Designers, engineers, researchers, operations specialists, clients, and other users of the projection |
| **Limits of applicability** | Included objects, contexts, life stages, scale, and time horizon |
| **Excluded areas** | Objects and solutions requiring another projection or a specialist process |
| **Related projections and standards** |  |
| **Grounds for creation or reconsideration** | Changes in practice, technology, regulation, risk, data, or architecture of the universal core |

## 2. Required Elements of the Universal Core

A domain projection must retain the elements below in identifiable and traceable form.

| Required Element | Requirement for Domain Specification | Evidence of Compatibility |
|---|---|---|
| **Design problem and target state** | Formulate the problem through required activity and observable differences between states while keeping the choice of solution open | Problem formulation and criteria for distinguishing the states |
| **System boundary** | Account for people, roles, artifacts, rules, data, physical conditions, external dependencies, and time scales that materially affect the outcome | System diagram and list of included and excluded elements |
| **Required human function** | Distinguish the function from the solution, interface pattern, technology, and indicator | Map of functions and requirements |
| **Mechanisms and conditions** | Keep observations, interpretations, and mechanism hypotheses distinct and state the scope of domain models | Diagnostic map and evidence |
| **Functional requirements and constraints** | Make requirements verifiable and connect them to safety, accessibility, rights, recoverability, and other applicable constraints | Register of requirements and verification criteria |
| **Alternatives and system trade-offs** | Document alternatives considered, cost transfer, consequences for other roles, and conditions for reconsideration | Decision log |
| **Action, feedback, and control** | Verify the ability to understand state, act, verify results, cancel, and recover under relevant conditions | Verification scenarios and results |
| **Continuity, learning, and transfer** | Define requirements for re-entry, state retention, independent transfer, and withdrawal of temporary support | Scenarios for repeated use and transfer |
| **Collaborative activity and responsibility** | Explicitly define roles, authority, channels for state transfer, and acceptance of ownership | Role map and transfer forms |
| **Ontogenetic applicability and applicability across life contexts** | Account for life-course stage, functional profile, mediation, mode of function, and cumulative exposure where they change requirements or risk | Completed domain section of the life-context matrix |
| **Sufficiency of evidence** | Match verification methods, evidential roles, and limits of causality and transferability to the cost of error | Evaluation plan and record |
| **Delayed effects and reconsideration** | Define dependence, displacement, recoverability, time horizon, and triggers for reassessment | Observation plan and conditions for reopening the cycle |
| **Traceability** | Preserve the path from evidence and function to requirement, design decision, verification, outcome, and final decision | Traceability matrix |

## 3. Domain Specification

| Area of Specification | What the Projection Must Define | What the Domain Owns |
|---|---|---|
| **Domain objects** | Classes of systems, components, materials, spaces, roles, and processes in the domain | Domain classification and professional model of the object |
| **Operating conditions** | Typical, adverse, critical, emergency, recovery, and sustained operating conditions | Sector scenarios, modes, and acceptable ranges |
| **Cost of error and criticality** | Consequences for people, organizations, society, property, and the environment | Domain risk categories and mandatory safety procedures |
| **Standards and legal requirements** | Applicable documents, scope, version, and person responsible for interpretation | Numerical standards, conformity assessment procedures, and legal decisions |
| **Professional methods** | Methods of analysis, modeling, prototyping, measurement, and verification | Specific techniques and qualification requirements |
| **Data and evidence** | Permissible sources, quality, provenance, limitations, and update arrangements | Domain registers, datasets, and specialized evidential rules |
| **Acceptance criteria** | Local criteria for fulfilling functions and constraints | Numerical thresholds, compulsory metrics, and certification rules |
| **Means and tools** | Acceptable classes of tools and conditions of use | Specific products, software, instruments, templates, and pattern catalogs |
| **Life cycle** | Creation, operation, maintenance, change, shutdown, and decommissioning | Sector configuration and quality management processes |
| **Incidents and recovery** | Detection, containment of consequences, return to a safe state, and learning from events | Domain response plans and mandatory reporting |

## 4. Life Stage, Functional Variability, and Excluded Groups

The projection must identify differences among participants and conditions that can change the required function, risk, acceptable solution, or verification method.

| Field | Entry |
|---|---|
| **Life-course stages** | Stages for which the projection applies and stages requiring separate specification |
| **Functional profiles** | Sensory, motor, cognitive, communication, and other characteristics relevant to the domain |
| **Degree of independence** | Independent action, joint action, assistance, guardianship, or institutional mediation |
| **Developing functions** | Functions whose development can be supported, restricted, or prematurely replaced by the environment |
| **Compensation and replacement** | Permissible compensatory measures, time limits, owner, and conditions for reconsideration |
| **Excluded or underrepresented groups** | People outside the evidence, verification, or conditions of use |
| **How exclusions will be addressed** | Additional research, specialist review, a separate projection version, or limits on application |
| **Cumulative effects** | Dependence, displacement of activity, and changes in skills, recovery, social relations, and allocation of responsibility |
| **Observation horizon** | Immediate, repeated, longitudinal, and event-triggered observation |

## 5. Compatibility Contract

| Check | Compatibility Question | Required Evidence | Outcome |
|---|---|---|---|
| **Role of the projection** | Does the document specify a domain while preserving the independence of universal HND? | Projection record and limits of applicability | Compatible, needs correction, or incompatible |
| **Core completeness** | Are the mandatory elements of the common engineering and design grammar retained? | Crosswalk to Section 2 |  |
| **Object ownership** | Are universal requirements distinguishable from domain norms, tools, and solutions? | Map of owners and sources of requirements |  |
| **Evidence** | Are the role, quality, scope, and limits of domain sources clear? | Evidence register |  |
| **Applicability across life contexts** | Are life stage, functional variability, mediation, and cumulative exposure accounted for? | Completed fields from Section 4 |  |
| **Verifiability** | Do functions and requirements have verification methods appropriate to the domain? | Verification plan and acceptance criteria |  |
| **Transferability** | Is the verified domain conclusion distinguished from assumptions about other contexts? | Limits on conclusions and rules for renewed adaptation |  |
| **Traceability** | Can the path from evidence to the decision and its reconsideration be reconstructed? | Traceability matrix |  |
| **Currency** | Are the owner, version, triggers, and update procedure defined? | Version log and review plan |  |

A projection is compatible when all mandatory elements of the core are represented, domain additions have owners and grounds, and local rules preserve the meaning of universal concepts. Limited compatibility is possible when gaps, temporary compensation, and a route for resolving them are recorded explicitly. A projection is incompatible if it omits a mandatory workstream without grounds, presents a domain solution as universal, or obscures the provenance of requirements and conclusions.

## 6. Requirements for Changing the Universal Core

A domain projection can refine the universal core only through a separate HND review. The following remain at the domain level unless that review establishes wider applicability:

- sector numerical standards and thresholds.
- mandatory conformity and certification procedures.
- local metrics, scales, and indicators.
- patterns used in one type of interface, space, equipment, or organization.
- conclusions verified for one group, culture, organization, or life stage.
- results of one pilot or brief trial.
- specific software products, AI models, instruments, and tools.
- professional methods that require specialized qualifications.

A proposal to change the universal core must identify a recurring mechanism across domains, provide verified grounds, analyze compatibility with current concepts, and assess effects on other projections. The provision retains its domain status until the change is adopted.

## 7. Version Management and Reconsideration

| Field | Entry |
|---|---|
| **Current version and effective date** |  |
| **Content owner** |  |
| **Owners of standards and regulation** |  |
| **Related versions of universal HND** |  |
| **Changed domain grounds** |  |
| **Impact of change on projects and current decisions** |  |
| **Need for renewed verification** |  |
| **Transition period and supported versions** |  |
| **Triggers for unscheduled review** | Incident, new user group, change in technology or regulation, transfer of risk, loss of verifiability, or new longitudinal effect |
| **Date of next scheduled review** |  |

## 8. Minimum Domain Projection Package

A complete projection must include:

1. the projection record, scope of use, and exclusions.
2. a table showing retention of mandatory universal core elements.
3. domain objects, system boundaries, and classes of design task.
4. applicable standards, legal requirements, and professional methods.
5. a domain map of risks, cost of error, and operating conditions.
6. requirements relating to life stage, functional variability, and mediation.
7. verification methods, acceptance criteria, and limits of transferability.
8. a traceability matrix for requirements and their grounds.
9. procedures for version management, incidents, and reconsideration.
10. recorded gaps, excluded groups, and owners responsible for addressing them.

A projection is ready when the design team can use it to specify HND for a domain, a qualified specialist can verify the correctness of specific requirements, and the universal core owner can establish that additions preserve the framework's meaning.

# Appendix 6. Traceability Matrix for Evidence, Requirements, Decisions, and Verification

Use the matrix to recover the full path of a design decision from the original observation, requirement, or constraint through function, requirement, selected solution, verification, outcome, and next action. It supports controlled changes, transfer of material between participants, and analysis of the reasons a decision was accepted, limited, reconsidered, or stopped.

The matrix links the evidence base, decision log, verification plan, and domain documentation. It shows where grounds have been verified, where an assumption applies, what conclusion is supportable, and who owns an unresolved uncertainty.

## 1. Matrix Record

| Field | Entry |
|---|---|
| **Project, system, or design workstream** |  |
| **System boundary version** |  |
| **Matrix version and date** |  |
| **Matrix owner** |  |
| **Owners of individual records** |  |
| **Cost of error and criticality** |  |
| **Related domain projections, standards, and registers** |  |
| **Period of validity** |  |
| **Triggers for unscheduled review** | Changes to the system boundary, evidence, requirements, decision, operating conditions, life context, participants, or cost of error |

Assign each row a stable identifier within the project. Keep the identifier across changes to status and version so the previous decision can be recovered and distinguished from the current one.

## 2. Common Traceability Chain

<!-- visual-id: VIS-GLOBAL-837B1F01F9 -->
```mermaid
flowchart LR
    A["Observation, evidence,<br/>or constraint"] --> B["Supported conclusion<br/>and hypothesized mechanism"]
    B --> C["Required human<br/>or system function"]
    C --> D["Requirement<br/>and acceptance criterion"]
    D --> E["Available alternatives<br/>and design decision"]
    E --> F["Implementation,<br/>prototype, or change"]
    F --> G["Verify outcome<br/>and recovery after conditions change"]
    G --> H["Outcome,<br/>limits on conclusions, and risk"]
    H --> I["Final decision<br/>and next action"]
    I -. "Reconsideration" .-> Q["Level of change,<br/>full cost, resources, and authority"]
    Q -. "Evidence" .-> A
    Q -. "Requirements" .-> D
    Q -. "Approach" .-> E
```

Each connection between adjacent objects must be explainable. Starting with an observation, establish the supportable conclusion, the affected function, and the requirement that follows from the mechanism, condition, or constraint before choosing the solution.

Traceability preserves the condition detected, the objection considered, the level selected for reconsideration, and the grounds for available alternatives. Connect a decision to change course with the expected outcome, full costs, resources, and authority.

## 3. Matrix of Evidence and Supported Conclusions

| Record Code | Design Claim or Question | Observation, Source, or Mandatory Constraint | Evidential Role | Supported Conclusion | Alternative Explanations and Limitations | Evidential Gap and Action to Address It | Owner |
|---|---|---|---|---|---|---|---|
|  |  |  | Direct normative grounds, support for a mechanism, contextual evidence, domain method, or limiting or conflicting evidence |  |  |  |  |

### Evidential Roles

| Role | Use | Conclusions This Evidence Does Not Support |
|---|---|---|
| **Direct normative grounds** | Establish a mandatory requirement within its scope | Universality beyond the applicable law, standard, or contract |
| **Support for a mechanism** | Support the plausibility of a causal or functional connection | The precise effect in another system, group, or life context without further verification |
| **Contextual evidence** | Show that a phenomenon, risk, or practice exists | A mandatory solution architecture or general quantitative effect |
| **Domain method** | Provide a professional method of analysis, verification, or management | Transfer to other domains without assessing applicability and expertise |
| **Limiting evidence** | Show a limit to a conclusion, contradiction, or condition under which an effect changes | Excluding all alternatives based on one study or case |

A blank supported-conclusion field marks work still to do. Give any requirement based mainly on an assumption an explicit status and verification owner.

## 4. Matrix for Deriving Functions and Requirements

| Record Code | Hypothesized Mechanism or Material Condition | Affected Activity and Participants | Required Function | Mode of Function | Requirement or Constraint | Context and Limits of Applicability | Criticality and Priority | Dependent Requirements |
|---|---|---|---|---|---|---|---|---|
|  |  |  |  | Development, maintenance, compensation, or replacement |  |  |  |  |

State the required function as an outcome that must be available to a person or distributed cognitive system. Keep it independent of any particular interface, technology, organizational measure, or indicator. Express the function as a verifiable requirement with conditions of use, critical constraints, and a sufficiency criterion.

## 5. Matrix of Decisions, Verification, and Final Action

| Record Code | Alternatives Considered | Selected Solution and Rationale | System Trade-Offs and Cost Transfer | Verification Method and Conditions | Acceptance Criterion | Actual Outcome | Supported Final Conclusion | Residual Risk and Excluded Groups | Final Decision | Owner of Next Action | Revision and Review Trigger |
|---|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  | Accept, restrict, revise, investigate, or stop |  |  |

Record the verification result separately from its interpretation. Finding a required element in the implementation establishes its presence. To establish that the human or system function is fulfilled, observe relevant activity under the conditions in question. If verification covers only the immediate effect, conclusions about transfer, dependence, or delayed effects remain open.

## 6. Status of Objects and Relationships

| Object | Permitted Statuses |
|---|---|
| **Evidence** | Under review, applicable, applicable with limits, superseded, or rejected |
| **Claim or mechanism** | Hypothesis, partly supported, supported within stated scope, refuted, or requires reconsideration |
| **Requirement** | Proposed, accepted, under implementation, implemented, verified, restricted, or superseded |
| **Decision** | Candidate, selected, accepted, implemented, restricted, suspended, or canceled |
| **Verification** | Planned, in progress, completed, insufficient, or to be repeated |
| **Gap** | Open, assigned, partly closed, closed with limitations, or closed |
| **Final decision** | Implementation, limited pilot, revision, further research, transfer to the program, or cessation |

| Relationship Type | Meaning |
|---|---|
| **provides grounds for** | Evidence supports a claim or requirement within the stated scope |
| **limits** | A source, condition, or risk narrows a conclusion or its applicability |
| **specifies** | A function is expressed as a verifiable requirement |
| **implements** | A design decision realizes a requirement |
| **verifies** | A method and criterion assess whether a requirement or function is fulfilled |
| **supports** | An outcome supports a conclusion under stated conditions |
| **refutes** | An outcome is incompatible with an assumption or criterion |
| **depends on** | A change to one object requires examination of another |
| **supersedes** | A new version retains a link to the previous version and records the reason for replacement |

## 7. Worked Example

This example illustrates the relationships for a particular design problem.

### 7.1. Evidence and Conclusion

| Record Code | Design Question | Observation or Evidence | Role | Supported Conclusion | Limitation | Owner |
|---|---|---|---|---|---|---|
| PR-01 | How can work continue after an interruption? | After a long break, participants spend time recovering the last confirmed state and sometimes repeat completed actions | Observation during activity and support for the mechanism of context loss | The environment needs to help recover state and unfinished commitments | The observation applies to the stated process and roles. Transfer to other processes requires verification. | Owner of the design problem formulation |

### 7.2. Function and Requirement

| Record Code | Mechanism | Function | Requirement | Scope |
|---|---|---|---|---|
| PR-01 | Context is distributed among participant memory, artifacts, and actions of other roles. Part of the state is unavailable after interruption. | Recover the last confirmed state, unfinished actions, and significant changes | The system must retain and present enough state for safe continuation, with provenance and time of change | The domain, cost of error, and legal constraints determine which data to retain and for how long |

### 7.3. Decision and Verification

| Record Code | Alternatives | Decision | Verification | Outcome and Conclusion | Next Action |
|---|---|---|---|---|---|
| PR-01 | Free-form note, automated summary, structured checkpoint record, or joint state confirmation | Prototype a structured record showing confirmed state, open actions, and changes since transfer | Participants resume after a specified interruption. Assess correct recovery, omissions, repeated actions, time, and need for help. | Acceptance requires meeting the domain's accuracy criterion. Speed gains must preserve correctness. | Limited pilot, verification in another working mode, and reconsideration of what the record contains |

## 8. Change Impact Analysis

A change to any element triggers a dependency check.

| Changed Object | What to Check |
|---|---|
| **System boundary or participants** | Functions, roles, excluded groups, requirements, cost of error, and verification conditions |
| **Evidence or supported conclusion** | Linked mechanisms, requirements, and decisions, and the need for renewed verification |
| **Requirement** | Implementation, acceptance criteria, dependent requirements, and specifications already transferred |
| **Decision or component** | Functions performed, system trade-offs, recoverability, and earlier verification results |
| **Operating conditions** | Transferability, criticality, fallback routes, and learning |
| **AI model, data, or degree of autonomy** | Output provenance, authority, human verification, cancellation, and renewed verification |
| **Life context or functional profile** | Mode of function, acceptability of compensation or replacement, observation horizon, and cumulative effect |
| **Availability of alternatives or people with relevant competence** | Rationale, conditions of applicability, maintenance cost, and ability to transition |
| **Material conditions while infrastructure remains operational** | Detection of discrepancies, level of decision revision, authority, time, and full cost of recovering a sufficient outcome |

Unaffected objects retain their current status. Rebuild documentation broadly only if the change invalidates the basis on which earlier conclusions were accepted.

## 9. Matrix Quality Check

The matrix is ready to use when:

1. every accepted requirement has a function and a rationale or recorded assumption.
2. every decision shows the alternatives considered, rationale, and system trade-offs.
3. the verification method is connected to the acceptance criterion and relevant conditions.
4. the outcome is distinct from its interpretation and limits on conclusions.
5. each open gap has an owner, action, and deadline or triggering event.
6. residual risk, excluded groups, and limits of use are visible before the final decision.
7. a version change reveals which checks and transfers require updating.
8. the next participant can continue without reconstructing the design reasoning.

The completed matrix establishes the integrity of the design trace. Acceptability depends on the substance of requirements, verification results, cost of error, and established limits of applicability.

For a decision being reconsidered, also verify the connection between the new condition and selected level of change, access to the grounds for an alternative, and the sufficiency of transition resources. Track costs to distinguish sustaining the reserve from using it.

# Appendix 7. Matrix of Ontogenetic Applicability and Applicability across Life Contexts

Use the matrix to verify how an environment under design affects human functions at different life-course stages and in different activity contexts. It applies to digital and physical products, spaces, processes, organizational arrangements, services, and institutional procedures.

Verification considers the combination of life stage, current functional profile, context, environmental layer, mode of exposure, social mediation, and time horizon. Chronological age contributes to this assessment alongside the other factors. Use the outcome to define the project's functions, requirements, constraints, and verification methods.

## 1. Verification Record

| Field | Entry |
|---|---|
| **System under design and its boundary** |  |
| **Life-course stages** |  |
| **Functional profiles** | What participants can do independently, what is developing, and what is temporarily or persistently difficult |
| **Life contexts** |  |
| **Layers of the environment under design** | Physical, sensory, informational, interaction, social, temporal, algorithmic, organizational, institutional, and economic |
| **Mode of exposure** | Frequency, duration, intensity, repetition, personalization, ability to end use, and availability of alternatives |
| **Social mediation** | People close to the participant, educators, specialists, colleagues, organizations, and institutions |
| **Mode of the human function** | Development, maintenance, compensation, or replacement |
| **Degree of independence** | Independent action, joint action, assistance, guardianship, or institutional mediation |
| **Activities that could be displaced** | Sleep, movement, free play, in-person communication, independent action, creativity, recovery, and other significant contexts |
| **Recovery and reversibility** | Ways to stop, return, change routes, recover state, and reduce support |
| **Cumulative effect** | Changes in skills, dependence, preferences, social relationships, allocation of responsibility, and functional independence |
| **Verification horizon** | Immediate, repeated, after a break, transfer to another context, longitudinal, and event-triggered |
| **Excluded or underrepresented groups** |  |
| **Owner of decision and reconsideration** |  |

## 2. Application Sequence

<!-- visual-id: VIS-GLOBAL-9F71AE4F84 -->
```mermaid
flowchart TD
    A["Life-course stage<br/>and functional profile"] --> B["Life context<br/>and required activity"]
    B --> C["Development, maintenance,<br/>compensation, or replacement of a function"]
    C --> D["Environmental layer<br/>and mode of exposure"]
    D --> E["Mediation,<br/>independence, and responsibility"]
    E --> F["Displacement, recovery,<br/>and cumulative effect"]
    F --> G["Requirement, constraint,<br/>verification, and observation horizon"]
```

Begin by describing the required human function and life context. Establish how the environment distributes performance of the function among the person, other people, and technical means. Then assess intensity and duration of exposure, ability to act independently, displaced activities, and consequences of repeated use.

## 3. Life-Course Matrix

Age boundaries are specified by domain projections and relevant professional sources. This table frames design questions across life stages. Clinical and educational classifications remain domain-specific.

| Stage | Central Design Questions | Particularly Important Functions | Main Risks | Required Verification |
|---|---|---|---|---|
| **Early preschool years** | Does the environment preserve joint attention, speech, movement, exploration, and emerging independence? What roles do adults and pre-literate interfaces play? | Sensorimotor exploration, speech, joint attention, understanding of cause and effect, initiative, and emotional regulation | Premature replacement of action by cues or automation, overstimulation, and displacement of movement and in-person interaction | Observe joint and independent activity, ability to end interaction, and transfer of the learned action beyond the tool |
| **Preschool years** | Does the environment support free play, imagination, social rules, and the development of self-regulation? | Pretend and open-ended play, imagination, planning, inhibition, and interaction with peers | Turning play into the execution of a prescribed scenario, continuous external rewards, and support that never recedes | Look for an open-ended outcome, independent initiative, pauses, and a transition to physical and social activity |
| **Early school years** | Does the environment help children acquire symbolic systems and learning practices while becoming more independent? | Reading, writing, voluntary attention, working memory, verification, and planning | Automation before a basic method is learned, hidden errors, and dependence on cues | Check performance without support, transfer to a new task, ability to explain the method, and independent error detection |
| **Adolescence** | How does the environment affect autonomy, identity, belonging, risk, and social comparison? | Critical assessment, long-term decision-making, self-regulation, social understanding, and authorship | Capture by social rewards, opaque personalization, and entrenchment of incidental responses as preferences | Check visibility of influence, ability to change settings and history, and effects of prolonged use and social pressure |
| **Early adulthood** | Does the environment support independent organization of life, learning, work, and relationships while keeping ownership of key decisions visible? | Planning, coordination of roles, professional learning, responsibility, and financial and life decisions | Infrastructure dependence, delegation of goal-setting and verification, and coordination overload | Verify ability to act in a changed environment, recover context, check outcomes, and take ownership |
| **Midlife** | How does the environment support complex work, family, and public roles when obligations are dense? | Allocation of attention, system-level decisions, state transfer, recovery, and mentoring | Transfer of costs to other roles, chronic fragmentation, and loss of restorative contexts | Check combined load, quality of transfer, limits on availability, and the ability to replenish resources |
| **Later life** | Are independence, dignity, safety, mobility, and participation in decisions preserved? | Functional ability, memory, communication, asking for help, and participation | Overprotection, exclusion from decisions, digital inaccessibility, and irreversible infrastructure dependence | Check proportionality of compensation, preservation of remaining capabilities, alternative routes, and involvement in decisions |
| **Temporary dependence, illness, or recovery** | Does support fit the changed state, and can it be reduced as the person recovers? | Orientation, safety, self-care, communication, and recovery of skills | Temporary compensation becoming permanent replacement, and reducing or retaining support at the wrong time | Review the functional profile, conditions for reducing help, and ability to act independently and safely on a regular basis |

## 4. Life Context Matrix

| Context | What to Preserve or Secure | Typical Design Risks | Key Check |
|---|---|---|---|
| **Care, safety, and emotional support** | Access to help, predictability, trust, and involvement in decisions | Total control, deprivation of choice, and opaque observation | Does the person understand who decides and how, and can they ask for help, refuse, or challenge an action? |
| **Free play, exploration, and creativity** | Initiative, open outcomes, imagination, experimentation, and ability to change the plan | Predetermined scenarios, rewards for a single acceptable action, and replacement of creation with selection among ready-made options | Does the person set their own goal, and can they reach an unprescribed outcome and transfer play beyond the setting? |
| **Learning and acquiring ways to act** | Comprehension, practice, error correction, withdrawal of support, and transfer | Giving an answer in place of practice, continuous cues, and perceived ease without understanding | Can the person explain the method, perform without support, and apply it to a changed task? |
| **Entertainment and media consumption** | Considered choice, stopping, diversity of experience, and protection from manipulative attention retention | Variable rewards, endless content, social pressure, and opaque personalization | Can the person stop without penalty, understand the basis for a recommendation, change the mode, and return to other contexts? |
| **Rest, relief, and recovery** | Reduced stimulation, recognition of fatigue, breaks, sleep, and restoration of attention | Continued consumption presented as rest, suppression of fatigue cues, and fragmentation of breaks | Does use reduce load, can the person stop, and can they recover the ability to act afterward? |
| **Everyday life and self-care** | Independently sequencing actions, choice, understanding cause and effect, and ability to request help | Ongoing prompting, automatic execution without comprehension, and loss of a fallback route | Can the person perform critical steps when the tool is unavailable and recover after an error? |
| **Movement, embodiment, and sensory experience** | Physical activity, spatial orientation, varied sensory experience, and safety | Prolonged immobility, sensory overload, and replacement of material experience with symbolic experience | Are movement, accessibility, bodily feedback, and the ability to reduce stimulation preserved? |
| **Socialization, belonging, and communication** | Reciprocity, negotiation, in-person interaction, belonging, and responsibility | Algorithmic mediation, social comparison, replacement of a person by an agent, and loss of negotiation skills | Can the person distinguish participant and system intentions, interact directly, and challenge a decision? |
| **Work, creation, and contribution** | Goal-setting, professional judgment, authorship, coordination, and responsibility | Covert delegation of decisions to automation, loss of verification skills, fragmentation, and coordination debt | Can the participant verify the outcome, explain the decision, recover work, and accept responsibility? |
| **Transitions and rhythms** | Clear beginnings and endings, state retention, waiting, mode switching, and return | Lack of natural boundaries, context loss, and forced continuity | Are there stopping points, ways to retain unfinished state, and smooth transitions to another context? |
| **Health, treatment, and support for limitations** | Informed participation, safety, accessibility, privacy, and an agreed level of help | Automated decisions without participation, excessive protection, and inaccessible explanations or alternatives | Does the person understand the action and consequences, and can they consent, refuse, contact a specialist, and regain control? |
| **Consumption, choice, and economic behavior** | Transparency of options, costs, consequences, and interests of the environment owner | Dark patterns, artificial urgency, personalized manipulation, and hidden subscriptions | Are full cost and the basis for the offer visible? Can the person compare options without pressure, refuse, and cancel? |
| **Civic and institutional interaction** | Equal access, understandable rules, explainable decisions, appeals, and participation | Exclusion, opaque ranking, automated sanctions, and shifts of access barriers to intermediaries | Is an alternative channel available, and can people obtain explanations, correct data, and challenge a decision? |

## 5. How the Environment Relates to the Human Function

| Mode | Design Purpose | Required Questions | Main Risk | Acceptability Criterion |
|---|---|---|---|---|
| **Development** | The function develops through the person's own action, interaction, and feedback | What experience is required? What should a person begin to do independently? How is support reduced? | The environment performs the operation before the person learns how to act | Support has limits and is reduced as the skill develops. Transfer is verified outside the original environment. |
| **Maintenance** | An established function must be available under specific conditions | Which properties of the environment allow the function to be performed? What prevents its use? | Convenience hides reduced independence or declining skill | The function persists through repeated use and changes in context. |
| **Compensation** | The environment reduces effects of a limitation and broadens participation | Which capability is limited? What remains with the person? Is the support proportionate? | Compensation deprives a person of a remaining capability or participation in the decision | Help increases accessibility, preserves control, and is reconsidered when the person's state changes. |
| **Replacement** | Performance of a function is transferred to another person or technical system | Why is replacement needed? What is the cost of error? Can the human route be restored? | Dependence, skill loss, and concealed transfer of authority and responsibility | Purpose and limits are transparent. Verification, cancellation, an alternative route, and ownership of consequences are defined. |

## 6. Environmental Layers and Exposure Profile

### 6.1. Layers of the Environment under Design

| Layer | Examples of Exposure | What to Verify |
|---|---|---|
| **Physical** | Space, furniture, equipment, toys, and transport | Movement, accessibility, safety, and ability to act independently |
| **Sensory** | Light, sound, animation, density of stimuli, and tactile input | Overload, variety, predictability, and ability to reduce stimulation |
| **Informational** | Text, symbols, navigation, rules, explanations, and feedback | Comprehensibility, level of abstraction, visibility of state, and hidden complexity |
| **Interaction** | Action sequences, cues, constraints, errors, and return | Initiative, choice, reversibility, learning through action, and ability to switch routes |
| **Social** | Roles, status, expectations, and interaction with people and agents | Reciprocity, belonging, responsibility, limits to mediation, and ability to challenge decisions |
| **Temporal** | Rhythm, duration, waiting, breaks, completion, and re-entry | Capture of time, transitions, recovery, and fit with daily rhythms |
| **Algorithmic** | Recommendations, ranking, generation, personalization, and automated decisions | Transparency of influence, reinforcement of behavior, authority, and ability to disable |
| **Organizational** | Procedures, distribution of authority, support, and transfer of state | Transfer of load, cost of coordination, access to help, and decision ownership |
| **Institutional** | Rules, rights, assessment, access, sanctions, and appeal procedures | Fairness, exclusion, human participation, and long-term consequences |
| **Economic** | Attention monetization, purchases, subscriptions, and owner incentives | Conflicts among personal well-being, retention, data collection, and revenue |

### 6.2. Exposure Profile

| Parameter | Entry and Design Question |
|---|---|
| **Start of sustained use** | At what life stage and with what functional profile does exposure begin? |
| **Frequency and duration** | How often, for how long, and within which time windows is the environment used? |
| **Intensity and density of stimuli** | Does the load fit the context? Can it be reduced? |
| **Continuity and fragmentation** | Does the environment create repeated interruptions or make it hard to stop? |
| **Personalization and rewards** | Which data and responses shape what is presented? Are variable rewards present? |
| **Social support** | Who participates, explains, sets limits, decides, and bears the load? |
| **Ability to stop** | Are there natural stopping points, state retention, and an exit without penalties? |
| **Alternative route** | Can people still act without this infrastructure or if a component fails? |
| **Displaced activities** | Which contexts become less available with prolonged use? |
| **Change in exposure over time** | How does the environment change complexity, autonomy, support, and demands on people? |

## 7. Matrix of Risk Mechanisms, Requirements, and Verification

| Risk Mechanism | Observable Indicator | Required Design Response | Possible Verification |
|---|---|---|---|
| **Premature functional replacement** | The environment takes over goal-setting, sequencing, reading, verification, or regulation before the function is learned | Preserve action by the person, limit automation, and set conditions for reducing support | Performance without support, explanation of the method, and transfer to another context |
| **Scaffolding that never recedes** | Prompting or assistance continues regardless of progress | Define levels of support, transition criteria, and the participant's right to return to assistance | Changes in independence, errors after support is withdrawn, and recovery when difficulties arise |
| **Capture of attention through rewards** | External signals, streaks, urgency, or unpredictable rewards prolong interaction | Limit manipulative retention, make ending clear, and provide a controllable mode | Ability to stop, change in duration when cues are disabled, and perceived and observed recovery of control |
| **Displacement of recovery by stimulation** | Entertainment sustains stimulation and displaces breaks or sleep | Provide a low-stimulation mode, time boundaries, and a route to recovery | State after use, quality of stopping, and ability to transition to rest |
| **Displacement of play and initiative** | Ready-made scenarios and responses to content fill unstructured time | Preserve open periods, undetermined outcomes, and the ability to start independently | Share of self-chosen goals, diversity of action, and transfer of activity beyond the environment |
| **Concealment of complexity** | An action appears easy while its state, causes, and consequences remain unclear to the person | Show the essential model, uncertainty, and result of action | Explanation, error detection, and decisions under changed conditions |
| **Loss of bodily and spatial experience** | Symbolic or screen-based action repeatedly replaces movement and material interaction | Provide complementary physical activity and a connection to physical context | Movement, spatial orientation, accessibility, and performance in the actual setting |
| **Social replacement** | Algorithmic agents displace reciprocal human interaction | Make the agent's role explicit and retain direct access to people and human responsibility | Quality of negotiation, ability to identify the source of a response, and ability to contact a person |
| **Algorithmic shaping of preferences** | Personalization reinforces early responses and narrows experience | Make influence visible, give people control over history and variety, and limit sensitive inference | Changes after configuration, understanding the basis of recommendations, and stability of preferences outside the setting |
| **Loss of natural boundaries** | Interaction lacks an ending, a pause, a point of satiation, or a transition to another context | Provide stopping points, state retention, and controllable transitions | Ability to end, return later, and leave without loss or penalty |
| **Transfer of load to adults or institutions** | Greater convenience for one person creates constant monitoring, explanation, or correction for another | Use the joint unit of analysis, allocate roles, and provide support | Combined load across roles, transfer quality, and resilience when the intermediary is unavailable |
| **Infrastructure dependence** | Basic activity is infeasible when one system or provider is unavailable | Provide a fallback route, data portability, and conditions for recovery | Component failure, migration, recovery, and continuation of critical activity |
| **Design for an assumed average** | A design built for a hypothetical average participant excludes people with different capabilities | Define functional profiles, excluded groups, and adaptation methods | Test different profiles and analyze systematic failures |
| **Compensation that removes remaining capabilities** | Assistance excludes the person from a part of the activity they could perform | Preserve choice and participation and periodically reconsider the extent of compensation | Performance of the accessible part, participation in decisions, and adjustments through development or recovery |

## 8. Detailed Matrix for Early Preschool and Preschool Years

| Context | Developing Functions | Main Risk | Requirement for the Environment | Possible Verification |
|---|---|---|---|---|
| **Joint attention and care** | Focusing on a shared object, emotional regulation, trust, and asking for help | The tool captures attention and reduces direct reciprocity | The digital or physical object must support child–adult interaction and keep both responses and the adult's role visible | Observe joint activity, shifts in who takes the initiative, and reestablishment of contact after distraction |
| **Language and pre-literate interfaces** | Understanding speech, naming, dialogue, and linking symbols to actions | A voice or pictographic interface chooses and formulates on the child's behalf | Answers and cues must allow the child to express, clarify, and correct things independently | Independent naming, explanation of choices, and use of a word or symbol in another context |
| **Free play** | Imagination, stories, rules, social negotiation, and an open outcome | Play becomes completion of a prescribed sequence | The environment must allow changes to the goal, materials, roles, and outcome | A self-chosen idea, diverse play scenarios, and continuation without the tool |
| **Exploration and causality** | Trying an action, predicting and observing its effects, and correcting it | Automatic correction hides the link between an action and its outcome | Actions and effects must remain distinguishable, and exploring errors must be safe | Prediction, explanation of causes, and an independent change of strategy |
| **Early learning and sequencing** | Holding a short-term goal in mind, ordering actions, inhibition, and completion | Continuous prompting replaces planning and control | Support must be staged, with conditions for reducing it and a return to help if difficulties arise | Performance of a familiar sequence with less support and in a changed situation |
| **Entertainment and media environments** | Choice, satiation, recognizing interest, and stopping | Intense stimulation, automatic continuation, and variable rewards | Provide a limited episode, clear ending, low-stimulation alternative, and adult participation | Independent stopping, transition to another activity, and absence of pronounced loss of control |
| **Sleep, breaks, and recovery** | Noticing fatigue, reducing activity, and settling down | The environment prolongs arousal and displaces recovery routines | Account for timing, light, sound, ending, and transition to a calmer activity | Time to stop, state after use, and preservation of a reliable transition to sleep or rest |
| **Self-care and everyday life** | Initiative, memory for sequences, cause and effect, and asking for help | Automation or constant prompting removes experience of independent action | Help must support the accessible part of the action and recede as the child learns | Complete the sequence without prompts, detect a missed step, and ask for help |
| **Movement and sensory experience** | Coordination, spatial model, bodily feedback, and regulation of stimuli | Prolonged immobility and substitution of screen activity for material exploration | Preserve movement, physical exploration, and the ability to reduce sensory load | Variety of movement, orientation, safety, and ability to change intensity independently |
| **Socialization with peers** | Reciprocity, waiting, negotiation, rules, and recovery after conflict | An individualized setting replaces joint negotiation or manages relationships | Support shared goals, visibility of participants' actions, and human resolution of conflict | Quality of turn-taking, negotiation, shared outcomes, and recovery of interaction |
| **Transitions between modes** | Stopping, retaining context, waiting, and switching activity | Abrupt interruption or endless continuation creates conflict and loss of state | Provide predictable signals for ending, outcome retention, and a smooth transition | Ending without loss, returning later, and moving to the next context |

For preschool environments, the unit of analysis often includes the child, a close adult, an educator or specialist, a technical tool, and institutional rules. Reducing a child's load is insufficient if it creates persistent hidden load for an adult, weakens joint interaction, or removes experience needed to develop a function.

## 9. Final Decision Map

| Field | Entry |
|---|---|
| **Function supported or protected** |  |
| **Mode of function** | Development, maintenance, compensation, or replacement |
| **Primary life context** |  |
| **Additional and displaced contexts** |  |
| **Key risk mechanisms** |  |
| **Requirements and constraints** |  |
| **Conditions of mediation and responsibility** |  |
| **Method for verifying the immediate outcome** |  |
| **Verification of independence and transfer** |  |
| **Verification of recovery and reversibility** |  |
| **Horizon for cumulative observation** |  |
| **Excluded groups and evidential gaps** |  |
| **Residual risk** |  |
| **Decision** | Acceptable, acceptable with constraints, requires redesign, requires research, or discontinue use |
| **Owner and trigger for reconsideration** |  |

A decision is justified when the team can show what function the environment supports, which parts of the action people retain, how life context and mediation are accounted for, which activities may be displaced, how independence can be recovered, and when to verify the local outcome again. Record missing data on cumulative exposure as a limit on conclusions and assign a route for observation or research.
