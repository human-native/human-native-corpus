---
version: "1.0"
---

# Cognitive Mechanics

A Disciplinary Manifesto


## 1. Subject and Purpose

Cognitive mechanics studies how human cognition is organized in activity and how its organization changes across scales, from an individual's work to the joint activity of groups and institutions. An individual's work is considered a local contour of this organization. Explaining a participant's contribution requires tracing how their actions relate to those of other people, accumulated experience, the environment, and the means of activity.

When a team hands a decision over to the next person carrying out the work, that person's ability to continue depends on access to the grounds for the choice, material constraints, and methods of verification. Three tasks converge within one episode: reconstructing the working model, coordinating the next action, and preserving the grounds of the decision for subsequent work.

An automated support can speed up the handoff. Will the recipient be able to revise the decision in a new task? How will the team continue if its usual support becomes unavailable? The program's working hypothesis is that the delayed outcome depends on which verification operations people perform with support and which grounds for decisions remain accessible after that support is restricted.

The author's contribution is to connect existing explanations of thinking, learning, joint activity, and institutional work within a shared research framework. This framework makes it possible to pose questions about transitions between scales and test individual links in those transitions. For example, how do preserved grounds for a decision change the next shift's actions, and under what conditions does this affect the entire team's work? How, in turn, do role distribution, access to data, and the organization of verification change what an individual participant can do?

The evolved mechanisms of human cognition provide grounds for explanation over time scales on which their relative stability can be justified. Workload, a person's state, available supports, and methods of coordination form part of the mechanics itself. Changes in these conditions help investigate when people can retain and verify complex models, where they lose this capability, and how they recover it.

Two developments provide the program's model foundations. The **Think Horizons Model (THM)** describes how a participant constructs, retains, verifies, and revises a working model. **Adaptation Threshold Dynamics and Systemic Effects of Distributed Cognition (ATD)** investigates how a distributed system of cognition copes with changes in complexity, workload, and coordination cost. Their connection makes it possible to investigate how a participant's capabilities and the organization of joint work influence one another. **Cross-Scale Cognitive Mechanics (CCM)** connects the mechanisms of these models, examines their joint consequences, and specifies conditions for transferring conclusions between scales and subject areas. The manifesto defines the discipline's subject and research program; THM and ATD develop the original models, and CCM develops their synthesis.

**Cognitive Experience (CgX)** is a discipline that studies and designs the conditions in which people work with tasks, their environment, and external supports. Cognitive mechanics provides a basis for explaining how this work takes place. Explaining a mechanism helps formulate a design problem and select what to change in the conditions of activity. Testing the solution shows how the change affected the work of people and the system and provides material for refining the original explanation.

The study of human cognition opens a prospect for comparative work with other forms of life. This work asks which principles of cognitive organization have broader applicability and how that applicability can be justified.


## 2. Subject, Unit of Analysis, and Language


### 2.1. Cognition in Activity

The subject of cognitive mechanics is the organization of human cognition in activity and its change when the task, participant's state, environment, or method of coordination changes. Analysis encompasses identifying significant information, constructing and retaining a model of the situation, identifying possible actions, testing their consequences, and using accumulated experience. Thinking is considered in relation to perception, memory, action, communication, and learning. The processes included in a particular study are determined by which are needed to explain the observed outcome.

The same action permits different explanations. A person carrying out the work may apply a rule in response to a familiar cue, reconstruct dependencies and justify a decision, or perform a step proposed by an external system. These possibilities differ in what the person can verify and revise when the initial conditions change. The outcome of an action is therefore considered together with the conditions under which it was obtained, available representations of the task, and the subsequent possibility of continuing the work.

A working model is a temporary organization of information and relations sufficient to make progress on a task under specified conditions. It may include a goal, observations, constraints, causal assumptions, selection criteria, and verification methods. A participant retains and uses some connections directly, reconstructs others from traces of previous work, and obtains others from different holders. Model sufficiency is assessed in relation to a particular action. One organization of the material is sufficient to reproduce a familiar operation; testing its applicability in a changed situation requires making explicit the dependencies on which it rests. [THM, §4.1 — the working model as the central object](#thm-section-4-1)


### 2.2. The Cognitive System and Its Boundary

A cognitive system is delineated relative to a task and the interval over which it is performed. The researcher traces which people, means, and representations participate in obtaining, preserving, transforming, and verifying the information that determines the next action. Including a component in the description requires an established account of how it participates. A log falls within the episode's boundary if a participant finds grounds for a choice in it or if a procedure directs the participant to it during revision. Another log may matter to the organization's overall structure while remaining outside the boundary of this episode.

A local contour identifies the work of a particular participant. It encompasses signal selection, reconstruction of the situation, retention of relevant connections, action, and response to feedback. Access to support and the participation of other people are considered where they change this work. For example, the possibility of consulting a specialist may remove the requirement to derive part of the solution independently while leaving the person carrying out the work responsible for checking which situation the explanation applies to.

In a distributed contour, material parts of cognitive work are connected across several holders. One participant's observation becomes material for another's interpretation, and a third participant's conclusion changes the shared task state. Describing this connection requires showing what information is transmitted, how it is transformed, and how the recipient can clarify or contest it. In his cockpit ethnography, Hutchins shows how the calculation and subsequent use of landing speeds are distributed among pilots, instruments, and external markers. This analysis provides an example of justifying a boundary through actual transformations of representations. [Hutchins, 1995](https://doi.org/10.1207/s15516709cog1903_1)

In ATD, the cognitive system performing particular work is considered part of a more enduring **system of cognition**. The system of cognition supports recurring work through roles, access to experience, communication tools, procedures, and opportunities for verification. In a failure investigation, the execution contour includes those who construct and test the explanation in that episode. Shift arrangements, authority to conduct checks, and the availability of preserved data belong to the system that makes this contour possible. The distinction helps localize a change. A new person carrying out the work changes the composition of the execution contour, while the loss of access to a log changes a supporting condition and may affect several episodes at once. [ATD, §1.2 — the cognitive system and the system of cognition](#atd-section-1-2)


### 2.3. Units of Observation

In local analysis, a bounded unit of intellectual work can serve as the unit of observation. It is defined by the current task version, the required result, and the conditions for verifying it. One person may perform several such units in sequence within an overall investigation: first identifying the symptom that requires explanation, then comparing two observation intervals, and subsequently testing an alternative. If the purpose of the check changes or a new constraint becomes known during the work, the change is recorded as a transition to another task version.

At the distributed scale, analysis concerns an episode of work by a node, which may be a person or a group. Comparing episodes requires recording the time window, task version, distribution of dependencies, available supports, and consequences. The unit of comparison is selected according to the question. In a study of handoff between shifts, a pair of episodes linked by a transfer of responsibility is important. Assessing a procedure's stability requires a series of handoffs in which the recurring effect of work organization can be distinguished from the particular features of a single case. [ATD, §1.1 — the primary unit of analysis](#atd-section-1-1)

At the organizational scale, the researcher traces how the conditions for such episodes are reproduced and changed. An individual participant's indicator, a group's observed action, and a property of an organizational regime each have their own units. A delay in one handoff can prompt a question about the quality of the available trace. A conclusion about the system's overall capacity requires establishing recurrence, the distribution of workload across roles, and the possibility of recovery when conditions change.


### 2.4. A Running Example

An engineering team is investigating an intermittent failure. The first shift hypothesizes a connection between the symptom and high load. In one interval, a rise in load preceded the failure; in another, the symptom did not appear under comparable load. Information about changes in configuration between the intervals remains incomplete. The next shift is assigned to continue the investigation.

With a status-only handoff, the recipient learns that the load hypothesis is under consideration. The recipient must establish which observations prompted the hypothesis, what it was compared against, and which conditions remain unknown. A structured trace may contain both intervals, links to data, the identified limitation, and the next discriminating test. Preparing it takes time for the first shift. The recipient must check data accessibility and whether the conditions still apply. Both forms of handoff provide grounds for questions about local model reconstruction, coordination between shifts, and accumulated repeated work. This synthetic case serves as a shared unit of analysis in the following sections.


## 3. Foundations of the Synthesis


### 3.1. Contributions from Different Research Traditions

At the local scale, the psychology of memory, attention, and action enables investigation of how a person maintains access to information, changes tasks, and returns to an interrupted action. Working-memory studies use tasks that require simultaneous retention and processing of material to distinguish these demands. In Altmann and Trafton's memory-for-goals model, returning to a deferred goal depends, among other things, on its accessibility among competing goals and on contextual cues. For cognitive mechanics, these studies provide ways to observe individual operations and their conditions of performance. [Baddeley and Hitch, 1974](https://doi.org/10.1016/S0079-7421%2808%2960452-1) · [Altmann and Trafton, 2002](https://doi.org/10.1207/s15516709cog2601_2)

Research on distributed cognition reveals the movement of representations between people and material means. One of its tasks is to establish where information acquires a form available to the next operation. Studies of grounding in communication complement this perspective. Joint action requires participants to establish that their mutual understanding is sufficient for the current goal. The method of verification depends on the communication medium and the cost of clarification. In a shift handoff, such verification may take the form of asking the recipient to formulate the next move and identify the condition under which it applies. [Hutchins, 1995](https://doi.org/10.1207/s15516709cog1903_1) · [Clark and Brennan, 1991](https://doi.org/10.1037/10096-006)

Biological and evolutionary research raises questions about the origins and stability of human capabilities. Research on learning makes it possible to test changes in ways of working over a lifetime. The study of organizations and institutions concerns reproducible roles, access arrangements, rules, and the consequences of decisions. Systems and computational methods provide means of explicitly describing dependencies, states, and feedback. Their contribution is determined by which transitions can be explained and which implications of the explanation can be tested.

The technical means of representing information affects which actions are available to a participant. In Gilbert's experiments, participants could create external reminders of intentions deferred until a later point in the task. This design makes it possible to observe support selection and the outcome in a particular episode. Studying learning or dependence after prolonged work with support requires additional measurements. [Gilbert, 2015](https://doi.org/10.1080/17470218.2014.972963)

Studies of shift handoff provide specific ways to observe how a recipient reconstructs an action plan. In the clinical I-PASS program, one handoff element involves the recipient restating what was heard in their own words. Studies of organizational resilience consider how a system expands its adaptive capabilities when new demands bring it close to its resource limit. For cognitive mechanics, these studies identify two areas of observation: reconstructing a plan in an individual episode and changes in the system's capability to continue working. [The I-PASS program](https://doi.org/10.1056/NEJMsa1405556) · [Adaptation near a resource limit](https://doi.org/10.1007/s10669-018-9708-3)

In developmental psychology, Baltes uses the term *cognitive mechanics* for basic processes of information processing in a model of intellectual development across the lifespan. In the proposed research program, the subject is broader: it encompasses the organization of human cognitive work in activity, including its distribution among participants, means, and rules. [Baltes, 1997](https://pure.mpg.de/rest/items/item_2103220_8/component/file_2103219/content)


### 3.2. What the Author's Synthesis Adds

The author's synthesis connects the explanation of an individual's work with the explanation of joint activity. Through which dependencies does the loss of grounds in one decision become repeated work for several participants? In the running case, the recipient needs to reconstruct which observations belong to the same configuration. If the next check depends on this distinction and clarification requires consulting a busy specialist, the delay may affect other tasks as well. Each link can be observed separately. It is possible to establish which grounds the recipient reconstructed, what clarification they requested, and whose work subsequently changed.

The synthesis also identifies the different functions of similar concepts. The retention resource in THM characterizes the availability of model elements, connections, and verification operations to a participant in a given state. Capacity in ATD characterizes a distributed system's capability to perform and coordinate the necessary work. A change in a participant's available time may affect both quantities through particular responsibilities and dependencies. Explaining the transition requires establishing, for example, that verification depends on this participant's actions and that the others do not yet have access to the information or methods needed to complete it. In this formulation, a limitation at one link becomes a systemic limitation through the dependency structure.

This formulation connects explanation with design. A change is selected with attention to where the chain is interrupted. In CgX, this becomes a task of changing working conditions and testing whether the solution affected the proposed link and subsequent actions.


### 3.3. The Status of Claims and Their Relation to Data

Claims within this framework have different roles. A definition establishes a concept's boundary and use. An empirical result pertains to the observations, units, and conditions of the original study. The author's reconstruction connects results on the basis of explicitly stated assumptions. A transition between levels introduces an assumption about how conditions at one scale change a process at another. A synthetic example makes it possible to trace a mechanism under specified conditions and derive testable implications.

For example, experimentally observed switching costs in a specified task provide grounds for studying local context recovery. Explaining a long-term organizational delay additionally requires data on handoffs, the distribution of responsibility, repeated work, and the stability of traces. If mean execution time has increased, possible changes include task composition, participant experience, queues, and the availability of tools. Separate measurements of these conditions make it possible to test how much of the observed change is explained by context reconstruction. [Trafton et al., 2003](https://doi.org/10.1016/S1071-5819%2803%2900023-5) · [ATD, Evidence and Measurement Appendix, subsection 10 — causal discipline](#atd-evidence-appendix-section-10)

Testing the synthesis requires the ability to formulate conditions under which explanations diverge. In the running example, the hypothesis of lost grounds predicts difficulty identifying the next verification step and distinguishing a confirmed observation from an assumption. The hypothesis of delayed authorization allows correct model reconstruction to coexist with a long wait for permission to act. If observation covers only the time to task closure, the predictions remain indistinguishable. Describing intermediate operations connects data with the mechanism.


## 4. Evolutionary and Biological Foundations of Human Cognition


### 4.1. Origins, Development, and Performance

The study of a capability distinguishes several questions. One concerns the origins and stability of a mechanism in the history of the species. Another concerns how the capability develops in an individual. A third concerns its operation in a particular episode. In ethology, Tinbergen distinguished questions of proximate causation, development, function, and the evolutionary history of behavior. For cognitive mechanics, this distinction establishes discipline in explanation. A claim about a capability's possible adaptive function requires a different justification from a claim about how a person uses it following a particular signal. [Tinbergen, 1963](https://doi.org/10.1111/j.1439-0310.1963.tb01161.x)

Human capabilities develop through the interaction of biological possibilities, individual experience, and the social environment. The capability to use external representations is realized in particular languages, notations, and learning practices. A participant in an investigation may know how to read a graph and compare events with timestamps. Applying this capability requires learning what the indicators for the object under study mean, how they are obtained, and how to detect missing data. Learning these connections has its own history and changes which features will be selected in the next encounter with the task.

In a comparative experiment, Dean and colleagues presented children, chimpanzees, and capuchin monkeys with an apparatus involving successive levels of solution. Under the experimental conditions, the children's attainment of more complex levels was associated with an observed combination of teaching, imitation, and prosocial actions. The result pertains to that apparatus, those groups, and that method of observation. It helps identify questions about how access to others' actions and transmission of a solution method change the possibilities for accumulating results. [Dean et al., 2012](https://pubmed.ncbi.nlm.nih.gov/22383851/)


### 4.2. Stability over a Selected Time Scale

An explanation requires specifying what is treated as relatively stable and what can change within the selected interval. During a single shift, methods of attention, retention, and context recovery are considered given mechanisms with changing states and inputs. Over several weeks, the person's experience or access to supports may change. Over a longer observation period, the distribution of roles, rules, and recording practices changes. A claim of stability has meaning relative to the mechanism, population, and time scale for which it is made.

The distinction between time scales matters when assistance is assessed. A prompt can improve the quality of the immediate action. Repetition with understandable feedback may change strategy and access to connections in the next task. A participant accustomed to receiving a completed conclusion may learn prescribed steps while having little practice in checking the grounds. These trajectories require different observations. In §9.4, the immediate effect is assessed in the current episode, while capability change is tested after a series of episodes on a new task with reduced support.

Variability in state forms part of the explanation. A person may use one verification schema under calm conditions and limit action to the nearest acceptable step when tasks compete. Analysis needs to establish how time, available operations, verification requirements, and admissible error have changed. Defining a stable mechanism helps investigate such change under different conditions. Predicting a particular outcome additionally depends on the description of the state, task, and environment.


### 4.3. Working-Model Compression, Reconstruction of Grounds, and Accumulation of Experience

Learning changes how people identify what matters, connect information, and test a conclusion. An experienced participant can use an acquired schema to recognize relations from a small number of features. Such compression saves time in a familiar class of situations. When a material condition changes, access to the original distinctions makes it possible to unpack the schema and test it again. The relationship between compression and reconstruction is especially important in work where a conclusion will later need revision.

An environment organized by previous activity participates in the next episode. Records of checks, accepted methods of comparison, and handoff rules become supports for those who continue the work. Using these supports changes the environment again. When refining a rule, a participant leaves grounds that will later help distinguish an ordinary case from an exception. Preserving experience at the organizational level requires this trace to be accessible, distinguishable among other materials, and suitable for verification in a new context.

This interaction connects several temporal levels. A working model is reconstructed in an individual episode. Across a sequence of episodes, a participant develops competence or becomes accustomed to a particular support. Within an organization, the availability of experience to new participants changes. The connection between levels can be investigated through what participants do with preserved material, where transfer errors occur, and which elements of practice can be reconstructed after changes in membership.

**Reading Map: Diagnostic Handoff between Shifts**

| Scale | Model construction | Trace recording | Reconstruction | Verification |
|---|---|---|---|---|
| Participant | Connects the signs of failure, load, and configuration | Records the grounds of the hypothesis and the limit of the comparison | After a pause, reconstructs connections from the record and log | Selects a test that distinguishes explanations |
| Handoff between shifts | The outgoing shift identifies what has been established and the open question | A card connects observations, sources, and the next step | The incoming shift reconstructs the course of verification and clarifies conditions | Revises the next step when new data arrive |
| Organization | Connects the results of individual investigations with general diagnostic rules | Establishes roles, access rules, and locations for storing grounds | After membership changes, participants reproduce the diagnostic process from shared traces | Checks which functions are preserved when support is restricted |

**THM** helps trace how a participant constructs, retains, and reconstructs the working model (§§5 and 7). **ATD** connects handoff and repeated work with coordination, costs, and the team's recoverability (§§6 and 7). In **CgX**, the explanation becomes the basis for a design change. For example, a new handoff card is assessed by the current episode's outcome, the costs to both shifts, and the recipient's actions in the next task (§8.5).


## 5. How a Person Constructs and Verifies a Working Model


### 5.1. Working-Model Construction and Feedback

A **working model** is a temporarily stabilized representation of a situation, sufficient for orientation, anticipation of consequences, selection of an action, and verification. It includes relevant objects, their relationships, task conditions, result criteria, and limits of confidence. At any moment, the available portion of this structure is the part a participant can keep active through memory, attention, and external means. In THM notation, `W(S,T,t)` relates the working model to the human cognitive agent `S`, the unit of intellectual work `T`, and the moment or period `t`. It makes it possible to compare different episodes of one person's activity and account for which relations are available for action in each. [THM, §8.4 — the working model](#thm-section-8-4)

Signals for model construction include observed changes, other people's messages, records, bodily sensations, and discrepancies between what was expected and what occurred. They arrive in fragments and acquire significance in relation to the task's goal. Cognitive reconstruction includes selecting what matters, relating it to existing experience, reconstructing missing connections, compressing material, and checking assumptions. A participant's preparation and state affect which connections they notice and which expectations they can derive. After action, feedback provides material for verification. For a discrepancy to lead to refinement, the participant needs to retain the original expectation, distinguish observation conditions, and reconstruct the connection between the result and the assumption being tested. [THM, §4.2 — reconstruction from fragmentary input](#thm-section-4-2) · [THM, §4.3 — prediction and updating](#thm-section-4-3)

In the running example, an engineering team investigates an intermittent failure and hands the work over to the next shift. The symptom appeared in one of two intervals with elevated load. A connection with load became the provisional hypothesis. Testing it requires comparing logs, clarifying configuration versions, and reconstructing operating conditions in both intervals. A possible difference between configurations remains in the working model as an open condition of comparison. Observation directs the search, while the planned comparison defines conditions under which the hypothesis can be revised. Here, the cognitive cycle includes the transition from a signal to an expectation and a verification action, evaluation of feedback, and preservation of the state from which the next move will begin. [THM, §25 — the basic cognitive cycle](#thm-section-25)


### 5.2. Retention, Competence, and Mobilization

The **retention resource** `U(S,t)` characterizes the possibility of preserving active coherence among model elements, intermediate states, constraints, and criteria. Retention requires attention and working memory. It depends on the person's state, current workload, competing tasks, and the possibility of recovery after interruption. **Domain competence** `Cptn(S,D,t)` characterizes the methods available to the human cognitive agent for distinguishing objects, constructing connections, selecting operations, and recognizing errors in domain `D`. An experienced engineer identifies more quickly which log intervals are comparable and reconstructs the check from a few substantive cues. Lack of time or frequent interruptions may prevent completion of this check while competence remains intact. [THM, §8.6 — the retention resource](#thm-section-8-6) · [THM, §8.7 — domain competence](#thm-section-8-7)

The **mobilization contour** connects significance, priority, and resource allocation. A participant may consider several versions of the same task. Each includes a frame, strategy, required depth, verification actions, and completion conditions. When another failure is a threat, the investigation's significance increases. At the same time, the time allowed before the next decision may shrink. Detailed causal reconstruction then competes with a shorter strategy that enables assessment of the current risk while preserving grounds for later verification. The choice depends on time, retention stability, available checks, the cost of delay, and the acceptability of error. These parameters constitute the execution budget. A reduced budget changes the feasibility of strategies in that episode. [THM, §6.11 — task versions and the execution budget](#thm-section-6-11)

The relationship between state and the choice of a course of action has limited empirical support. In Schwabe and Wolf's experiment, participants exposed to acute laboratory stress adjusted their instrumental behavior less when the outcome's value was reduced. This effect shows the possibility of a shift toward habitual action in a particular experimental situation. In an engineering investigation, time compression and reduced verification need to be established from the course of work, observations of switching, and the sequence of decisions. [Schwabe and Wolf, 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC6666491/) · [THM, §6.11 — stress calibration](#thm-section-6-11)


### 5.3. The Costs of Work, Switching, and Recovery

The same result may entail different costs of entering a task, retaining conditions, switching, verification, updating, and transfer. Cost is therefore considered as a profile of demands. At the beginning of a shift, time is spent reconstructing the investigation's frame. During verification, the load shifts toward comparing observations and retaining comparison criteria. If a new signal requires interruption, returning to the task requires reconstruction of the tested assumptions, active constraints, and point of continuation. Recovery cost depends on task organization and how much of its coherence has survived. Reduced initial search time may accompany increased verification time or subsequent context reconstruction. [THM, §8.9 — the cost profile](#thm-section-8-9) · [THM, §5.4 — switching and return](#thm-section-5-4)

In Rubinstein, Meyer, and Evans's experiments, switching between tasks increased execution time. Switching costs depended on rule complexity and decreased when cues identified the current task. Transferring this result to an investigation requires separately testing how much of a delay is explained by the participant's reconfiguration, searching records, or waiting for another person or data access. The same return time is compatible with different causes, so the point at which the delay arises and the information needed to continue matter alongside its total duration. [Rubinstein, Meyer, and Evans, 2001](https://www.apa.org/pubs/journals/releases/xhp274763.pdf)

THM relates effective working capacity `R_eff` to retention, competence, mobilization, the environment, and external supports. The condition of working sufficiency compares it with the cost profile for the required horizon. In the model notation, `R_eff ≥ Cost_profile` denotes coverage of the material requirements of particular work. Recognizing a working horizon also requires substantive verification and at least a minimal possibility of transfer. This operational expression defines questions to ask about an episode. Empirical assessment uses heterogeneous signs, including entry and return time, preservation of criteria, and the availability and outcome of verification. [THM, §11.1 — the status of formalization](#thm-section-11-1) · [THM, §11.7 — working sufficiency](#thm-section-11-7)


### 5.4. The Horizon as a Mode of Working with a Model

The **horizon of thinking** characterizes the composition, type, and stability of working-model layers that a participant can connect and verify during a task. In an investigation, layers may include log events, equipment operating sequences, causal dependencies, reproduction conditions, and operational consequences. Identifying the horizon requires establishing which transitions between layers the person can make. They may relate a failure record to a configuration version, detect a missing comparison condition, and adjust the check. Such actions show the working coherence of particular layers. [THM, §8.1 — the horizon of thinking](#thm-section-8-1)

The **required horizon** is defined by the relations and checks needed to solve the task. The **available horizon** describes a potentially attainable mode in a given domain and state under favorable conditions. The **working horizon** is established through the model actually retained and the capability to connect, verify, reconstruct, and transfer the structure that matters to the task. The **peak horizon** denotes a temporary rise above the usual working mode under exceptional mobilization or support. The **regressive horizon** denotes compression of the model under load, in which some previously available connections cease to participate in the solution. The mode should be identified for a particular task, period, and set of conditions. [THM, §10.1 — horizon modes](#thm-section-10-1) · [THM, §10.4 — working-horizon criteria](#thm-section-10-4)

The horizon and the depth of the selected strategy characterize different aspects of an episode. Actual depth shows how far verification has reached into nested connections and grounds. An engineer may retain the causal schema and deliberately stop at a comparison of two modes because further discrimination requires unavailable data. In that case, the stopping point can be justified by identifying the remaining uncertainty and the condition for continuation. The ability to explain this boundary and resume verification when conditions change is a sign of working with the model. Studies of the illusion of explanatory depth show that a subjective assessment of understanding may diverge from the outcome of attempting to explain how a system works. [THM, §8.14 — actual depth and the trace](#thm-section-8-14) · [Rozenblit and Keil, 2002](https://onlinelibrary.wiley.com/doi/10.1207/s15516709cog2605_1)

The level of decision revision identifies which grounds change in the search for a new course of action. At a given level, relations and requirements accepted as preserved conditions define the field of permissible implementations. These preserved conditions are called decision invariants. Revising their grounds at the parent level changes the field of lower-level decisions itself. In the engineering example, the order of diagnostic steps can be changed while the explanation of the failure is retained; subsequently, the causal hypothesis or the rule for comparing observations can be revised. The level of such revision, actual verification depth, working horizon, system scale, and observation duration describe different aspects of the work. [CCM, §2 — levels of decision description](#ccm-section-2)


### 5.5. External Supports and Attribution of the Result

An external support changes the conditions of model construction, retention, verification, or transfer. A log preserves observations, a diagram retains connections, a procedure specifies the sequence of checks, and another specialist provides missing experience. Each support has a use cost. To use a diagram, a participant needs to find the current version, understand its notation, compare it with the actual configuration, and check its suitability for the present case. In THM, the net support effect `Support_net` equals the effective gain `Support_gain_eff` minus the full use cost `T_use`. Applied analysis concerns the particular operations that became more accessible or costly and the stages at which the change occurred. [THM, §11.5 — effective working capacity](#thm-section-11-5) · [THM, §11.10 — external support cost](#thm-section-11-10) · [THM, §8.10 — net support effect](#thm-section-8-10)

The mode of external mediation is determined by the distribution of the task frame, strategy, verification, and control of the next step. With support, the participant retains the critical part of the model and uses the support for particular operations. In co-processing, several holders participate in constructing and verifying the shared result. In managed delegation, the external executor is assigned a bounded operation, while the task setter retains acceptance criteria, risk assessment, and the possibility of stopping it. In borrowing, the critical model is held externally and applied within known boundaries. In substitution, the external contour determines the central framing or strategy. In each mode, actual contribution is established through who can reconstruct grounds, verify material connections, and determine subsequent action. [THM, §21.2 — modes of external mediation](#thm-section-21-2)

A status note stating “load hypothesis; testing continues” communicates the direction of the investigation. A structured trace adds the hypothesis's grounds, observation conditions, comparisons already made, limitations of the logs, and the criterion for the next step. It may reduce the cost of return if the incoming shift finds the record, relates it to the current equipment, and detects conditions that have changed. Criteria for the effect include time to substantive action, preservation of material constraints, and reproducibility of verification. The gain is compared with the costs of preparing, maintaining, and reading the record. [THM, §25 — cognition flow trace (cg-flow trace)](#thm-section-25)


### 5.6. Testing the Result and Capability Change

Testing a result establishes whether the current conclusion withstands comparison with observations, criteria, and material alternatives. Testing learning concerns subsequent capability. It shows whether a participant can reconstruct the grounds, perform substantive verification, and transfer the solution method to a changed task with less dependence on a critical external prompt. A preserved operational trace can support continuity between shifts, while a change in the method of reconstruction appears in the participant's subsequent actions. These effects require different observations. Sweller's experimental work on cognitive load during problem solving provides grounds for treating attainment of the current goal and acquisition of a transferable schema as separate research outcomes. [THM, §21.2 — the learning mode](#thm-section-21-2) · [Sweller, 1988](https://onlinelibrary.wiley.com/doi/10.1207/s15516709cog1202_4)

When tasks recur under changed conditions, a participant may stabilize comparison rules, error cues, and ways of returning to unfinished work. THM relates this transition to the accumulation of domain schemas and reduced cost of basic operations. When features of the operating mode, configuration, and observation quality can be distinguished with less effort, more attention can be devoted to causal connections and independent verification. Stability of the change is established across a series of tasks with different surface features and preserved material relations. Far transfer requires renewed verification of correspondences, because similar formulations may conceal differences in goals, causal dependencies, or result criteria. [THM, §9.12 — the horizon assembly principle](#thm-section-9-12) · [THM, §19.7 — near and far transfer](#thm-section-19-7)

If the new shift continues the comparison using the materials handed over, preservation of work coherence is observed. If one of its participants can subsequently select a justified comparison under a different combination of load and configuration, there are grounds to investigate transfer. Conditions of comparison include prior preparation, data access, the complexity of the new case, and the amount of support. The organizational effect is additionally assessed through the coordination of several participants' checks and the amount of repeated work required by the next handoff. A conclusion about an individual participant's capabilities rests on their actual actions. A conclusion about the system concerns the organization of connections among those actions, records, and procedures. [THM, §16.5 — distribution of cognitive labor](#thm-section-16-5) · [THM, §31 — distributed cognition flow](#thm-section-31)


## 6. How Local Decisions Become Joint Work


### 6.1. How Local Work Enters the Shared Process

In distributed work, participants perform different operations on a shared task. One observes a change, another relates it to operating conditions, a third tests the explanation, and a fourth decides on an intervention. The result of each operation becomes a condition for subsequent operations. Such a dependency arises when a subsequent action relies on the content of a preceding conclusion and may change if that conclusion is revised. Analysis needs to trace exactly what passes between operations, who can verify the transmitted content, and how the result of verification returns to the participants.

In the engineering example, an operator identifies the time of failure and the conditions under which the event was recorded, an engineer checks queues and available resources, and a measurement specialist assesses sensor limitations. Together, these contributions help establish which observation pertains to a change in system state and which part of the picture may have resulted from measurement error.

If participants compare logs with measurements, change hypotheses after verification, and retain a shared representation of the conditions for further action, the episode can be considered joint cognitive work. This description requires a functional boundary. Within it are the people, tools, procedures, and records through which significant information transformations are performed in that episode. The boundary changes when the task changes. For example, the measurement infrastructure belongs to the contour testing the connection between failure and load, while the unit that sets log-access rules may define an external condition for that test. In an analysis of access policy, that unit becomes a direct participant in the process under consideration. [Hutchins on distributed cockpit memory](https://pages.ucsd.edu/~johnson/COGS102B/Hutchins95.pdf) · [ATD, §1.2 — the cognitive system and the system of cognition](#atd-section-1-2)

A participant's human agency supports the connection between the shared decision and its local conditions of execution. The participant may notice a constraint absent from the shared model, assess the consequences of an action, and initiate revision. In the engineering case, the operator may know of a change in operating mode that was not recorded in the log. This information changes verification conditions only when it is available to other participants and can be compared with the data. Both the independence of this assessment and the possibility of incorporating it into shared verification matter to distributed cognition. [THM, §31 — distributed cognition flow](#thm-section-31) · [CCM, §3 — the functional contribution of human agency](#ccm-section-3)


### 6.2. Coordination through Dependencies

Dividing work enables participants to perform operations simultaneously where they have the data, skills, and means of verification. Preserving this gain when results are combined requires aligning the conditions under which each result was obtained. A configuration change between two measurements, for example, limits their comparability. If only one participant knows about it, different specialists' conclusions may be internally consistent yet rest on different task versions.

Coordination includes agreeing on which conditions apply, what result the next participant needs, and what verification that participant can perform. Some of this work precedes action, when roles, dependencies, and criteria are defined. Some takes place at interfaces, where participants compare local results. Detecting a discrepancy initiates a return: its source must be established, an assumption revised, or data collected again. This work increases demands on participants and occupies the same time needed for the substantive solution.

In the engineering case, the team can agree in advance on the time window and configuration versions for comparing logs. Evidence about load and evidence about the failure then enter a single test with known limitations. If timing is aligned only after a discrepancy appears, the provenance of each record must be reconstructed and the affected conclusions identified. Coordination is justified by making a joint conclusion possible. Its return depends on how well dependencies between operations are defined and how reusable the agreed rules are. [Grounding in communication](https://doi.org/10.1037/10096-006) · [ATD, §3 — distributed flow and context handoff](#atd-section-3)


### 6.3. Retaining a Decision between Episodes

The shared process continues through changes in personnel, pauses, and changing conditions. The possibility of continuing it depends on available traces. A record of a result preserves the outcome of an action. A trace from which a decision can be reconstructed additionally preserves the task formulation, grounds for the choice, applicable constraints, alternatives, and method of verification. Its quality is determined by whether the next participant can reconstruct material connections and apply them in a changed situation.

When the next shift encounters a similar failure, an available trace may let it immediately check whether the configuration and recording method match. If only the status has been preserved, the conditions of the previous comparison must be reconstructed. In either case, the cause still requires testing. Investment in the trace depends on the costs of future reconstruction and error, the frequency of changes, and the number of participants who will use the result. [ATD, §2 — nested cycles and a strong trace](#atd-section-2)


### 6.4. Handoff and the Boundaries of Responsibility

Handing off a decision includes access to its grounds and the possibility of acting on them. To continue diagnosis, an engineer needs the logs and an understanding of the check. Intervention requires authority to change the operating mode, conditions for safe reversal, and the possibility of reporting an error. These properties may belong to different roles. The system remains controllable when participants know where the model is held, who can revise it, and how the update becomes accessible to those carrying out subsequent work.

The transition to the organizational level can be traced through the recurrence of these relationships. In an individual episode, an engineer checks the log against measurement conditions. When the comparison rule is established in a procedure, known across shifts, and supported by data access, the check can be reproduced after changes in membership. The organization preserves capability through a combination of competencies, rights, shared memory, and verification order. A change in one link affects the integrity of this combination. For example, the log may remain technically preserved while the loss of configuration history increases the cost of checking connections between events.

At the institutional level, analysis concerns recurring rules, the distribution of authority, and ways of preserving decisions across organizations and periods. Justifying a connection with local cognitive mechanics requires showing a sequence of observable transitions. Participants perform particular operations, roles connect their results, shared rules and traces make that connection reproducible, and changes in this organization affect collective work. Each case requires attention to environmental properties, resources, incentives, and the distribution of responsibility. In the engineering example, reproducible testing of the connection between failure and load provides grounds for identifying an organizational capability in that class of tasks. Transfer to a different infrastructure requires a separate test of comparability in roles, data, verification methods, and error costs. [ATD, §7 — domain projections and transfer conditions](#atd-section-7)


### 6.5. Assessing Outcomes across Scales

A change in a local episode has consequences according to which other operations depend on it. Faster log selection saves time for a particular participant. For the shift, the effect also depends on whether the selected records are available to the engineer, whether they suffice to test the hypothesis, and whether selection can be repeated under new conditions. If a tool passes on a list of events without specifying the criteria, reduced time in one area may accompany additional verification elsewhere. If the selection rules are clear and reproducible, the released time can be used for the next operation. The same local gain is therefore compatible with different consequences for the shared process.

Assessing the systemic outcome takes account of the node's position in the dependency network, the duration and reversibility of changes, and their possible propagation to other areas. Mean work time across all participants may decrease while workload increases for one role through which critical checks pass. Such an effect matters to robustness when this role limits the throughput of the shared process. Justifying a transition between scales requires comparing the change in local operations with changes in work distribution, verification outcomes, and the capability to continue activity after handoff. In this case, that requires separately measuring selection time, verification time, the quality of the trace handed over, and the next shift's outcome. [ATD, §1.3 — the local adaptation vector and the systemic resultant](#atd-section-1-3)


## 7. THM and ATD: From the Working Model to Decision Coordination


### 7.1. Working with a Model and Organizing the Decision Flow

The **Think Horizons Model (THM)** describes how a human cognitive agent constructs and changes a working model of reality. This model includes the task elements, connections, applicability conditions, and verification methods available to that person. It enables retention of an explanatory sequence, assessment of the consequences of changed conditions, and selection of the next action. The horizon characterizes the organization of work with relations of a given degree of complexity. The depth actually realized depends on the task, state, motivation, available time, and supports. This distinguishes potential capability from the work performed in a particular episode. [THM, §4 — working-model construction](#thm-section-4) · [THM, §9.17 — potential horizon and actual depth](#thm-section-9-17)

**ATD** considers how such episodes connect into distributed work and how its organization changes as complexity, the rate of change, uncertainty, and coordination costs increase. Its primary unit of analysis is an episode of work by a cognitive node, a person or a group, within a comparable time window. The task version, position in the flow, supports, and systemic consequences are recorded. The same role can be observed under different load regimes. Interpretation requires the conditions of the particular episode and its connection to subsequent decisions. [ATD, §1.1 — ATD's unit of analysis](#atd-section-1-1)

| Dimension | THM | ATD |
|---|---|---|
| Main question | How does a human cognitive agent construct, retain, and revise a working model under the task's conditions? | How does a system coordinate interdependent decisions and preserve its capability to adapt? |
| Unit considered | Work with a model in a defined task | A node's episode within a distributed flow, connected to other decisions |
| Significant outcome | The work actually performed with the model's connections and conditions | Coordination, handoff, verification, and recoverability of the distributed process |
| Observations for testing | Explanation of connections, verification, reconstruction, and action when the task changes | Time costs, handoff losses, repeated work, changes in dependencies, and decision reconstruction |
| Connection between the models | Participants' capabilities to construct and verify models establish conditions for joint work | Roles, supports, and coordination methods change the availability and use of these capabilities |

ATD distinguishes the cognitive system from the system of cognition. The cognitive system performs intellectual work, retains the model, verifies conclusions, and creates a trace. These functions may be carried by a person or a stable distributed configuration. The system of cognition supports the work through roles, procedures, interfaces, documents, environmental memory, and external supports. The distinction is functional. An engineer participates in constructing a model of the failure when connecting observations and testing a hypothesis. Log access, the recording format, and the shift-handoff procedure support this work. If an algorithm participates in constructing and revising the model, analysis specifies which functions it performs and which remain with people. [ATD, §1.2 — distinguishing the systems](#atd-section-1-2)


### 7.2. Demand, Pressure, and Available Capacity

In ATD, total cognitive demand includes substantive work, adaptation to change, coordination, context recovery, and servicing of systematization debt. This distinction helps identify where effort is spent and why costs arise. In an engineering investigation, queue analysis belongs to substantive work, while timestamp alignment belongs to coordination. Reconstructing lost configuration history requires context work. If the history is repeatedly lost because practice and its recording diverge, the same costs are related to debt servicing. Numerical assessment requires comparable units and a rule for accounting for such overlaps. [ATD, “List of Abbreviations and Variables”](#atd-abbreviations) · [ATD, §6.4 — channels of effective pressure](#atd-section-6-4)

ATD considers cognitive density through environmental pressure generated by changes, connectedness, the rate of updating, and coordination requirements. Growth in the data flow has different consequences depending on how participants obtain and verify information. Automatic report generation, for example, may reduce preparation time while increasing the number of outputs that need comparison with primary measurements. Base pressure describes environmental demands. Effective pressure accounts for how accumulated debt, repeated coordination, verification, external dependence, and the consequences of capability loss manifest in a particular organization. Coherent work organization can reduce recurring coordination costs. [ATD, §6.2 — base pressure](#atd-section-6-2) · [ATD, §6.4 — effective pressure](#atd-section-6-4)

Cognitive capacity characterizes the system's capability to perform substantive work and adapt to change. Effective available capacity indicates which portion of this capability can be used in a particular situation. It depends on participants' practice, the distribution of ownership, support availability, and verification and recovery costs. If a qualified engineer spends a shift establishing the provenance of earlier conclusions, the share of time available for testing a new hypothesis shrinks. If participants have reconstructed the conditions of earlier decisions from traces and can check one another's results, some time is released. [ATD, §6.1 — resource architecture and capacity](#atd-section-6-1) · [ATD, §6.5 — effective available capacity](#atd-section-6-5)


### 7.3. Systematization Debt and the Adaptation Threshold

Systematization debt arises when changed reality and adopted decisions are insufficiently incorporated into stable, verifiable, and transmissible models, traces, and rules. Debt describes the accumulated discrepancy. Servicing it appears in current costs of search, clarification, repeated verification, and reconstruction of grounds. In the engineering case, the absence of a connection among measurements, configuration version, and hypothesis creates repeated work at each shift change or new failure. Refining the recording method reduces debt to the extent that it subsequently enables reproduction of the check and correct revision of the conclusion. [ATD, §5 — systematization debt](#atd-section-5)

As demands approach available capacity, ATD proposes a region in which work becomes more sensitive to additional load and error costs increase. The location of this region depends on the organization of coordination, work distribution, context availability, and recovery methods. Relative diagnostics compare normalized pressure with normalized resource capacity. Difference-based diagnostics compare effective pressure with actually available capacity on calibrated, comparable scales. If pressure is higher, the model shows a capacity deficit. If capacity equals or exceeds pressure, the model shows functional gap closure. The region of similar values provides a reference for observation. The shape of the transition and the existence of an abrupt change remain to be established empirically. People's capability to explain and change decisions is tested separately. [ATD, §6.6 — two forms of threshold diagnostics](#atd-section-6-6)

Over time, first gap closure, maintenance of sufficiency across a sequence of comparable episodes, and recovery after a new disruption are established separately. Each observation specifies duration, admissible error, support availability, and cost distribution. A temporary excess of capacity over pressure may give way to a new deficit as coordination costs rise or conditions change. The durability of closure is therefore assessed together with the number of recurrent disruptions, recovery time, and the cost of returning to a sufficient result. [CCM, §4 — the dynamics of sufficiency and recovery](#ccm-section-4)


### 7.4. Orchestration, Ownership, and Recoverability

Orchestration concerns coordination of a flow of interdependent decisions. Order `N` is defined by how the flow of order `N−1` decisions is coordinated. At a higher order, dependency coverage and the capability to decompose the overall decision back into coordinated actions matter. If a team processes its existing set of incidents faster, it has increased operational productivity. If it establishes an arrangement in which the results of several investigations change shared rules of measurement, routing, and verification, a question arises about transition to a different coordination order. Recognizing transfer as valid requires checking dependency coverage, internal coordination, predictable implementation, decomposition quality, repeated work, and independent reconstruction. [ATD, §6.8 — orchestration order](#atd-section-6-8) · [ATD, §6.9 — valid transfer](#atd-section-6-9)

Actual ownership is determined by the distribution of the functions of problem formulation, model construction, generation of alternatives, choice, redirection, and verification of grounds. It may be shared. If an external system retains the dependency model and the decision trajectory, it is attributed a functional role in orchestration. Human agency is characterized by people's capability to form intentions, independently assess conditions, change a decision, and accept responsibility for consequences. Its functional contribution appears in detecting material circumstances, testing the applicability of a shared decision, and revising the problem formulation. [ATD, §6.10 — ownership and human agency](#atd-section-6-10) · [CCM, §3 — intermodel relationships](#ccm-section-3)

Reduced human agency creates a functional risk when a distributed system loses these ways of detecting conditions and revising decisions. Current performance may be maintained through external support, while vulnerability becomes visible when the task changes. The distribution of functions throughout the system matters. Delegation may release resources for independent verification, and another participant may take on part of that verification. Assessing the change involves tracing who now notices discrepancies, who has access to the grounds, and who can change the course of work.

Differing assessments, approaches, partial models, and skills form a reserve of alternatives if their grounds are accessible and further verification is possible. An individual assessment may prove wrong; selection rests on comparison with conditions and verification outcomes. The reserve's value emerges when changes make a previously adopted approach insufficient. Maintaining holders, traces, and verification methods requires resources. Assessment of the reserve considers its accessibility, differences between approaches, and the cost of bringing them into use. [CCM, §4 — the reserve of alternatives and decision revision](#ccm-section-4)

The working hypothesis is that, while available changes at a lower level can improve the outcome at acceptable cost, the system may retain the grounds of the adopted decision. When these possibilities are exhausted, revising the grounds at a higher level opens a new field of decisions. Transition cost includes preparation, verification, learning and implementation, coordination, temporary disruption of work, and subsequent maintenance. Such revision becomes justified when the expected outcome over the selected time horizon covers the full costs and consequences taken into account. Preserved alternatives provide material for the transition even if they offered no immediate return under the previous conditions. [CCM, §§2 and 4 — levels of revision and transition cost](#ccm-section-4)

Robustness characterizes preservation of critical functions and a sufficient result under perturbations within a specified range. Adaptability characterizes the capability to change the model, course of action, or organization of functions when conditions change materially. Recoverability concerns resuming critical work and attaining a sufficient result after disruption, accounting for time, costs, and available means. In the engineering case, the comparison concerns preserving diagnosis under additional load, changing the verification method after a configuration change, and restoring work after the loss of a familiar tool. [ATD, §6.14 — the systemic outcome profile](#atd-section-6-14)

Expansive dynamics are possible when coordinated transfer releases capacity, reduces repeated work, and enables participants to practice solving higher-order tasks. Erosive dynamics are possible when substitution under pressure reduces independent practice and weakens ownership, increasing dependence on an external contour. Outcomes may coexist. For example, automating report preparation reduces the shift's time expenditure and improves the recording of observations. If the mechanism for constructing the conclusion is accessible to verification, the next person carrying out the work can continue diagnosis. If, after losing the service, the team struggles to reconstruct the grounds of its decisions, the same time saving coexists with limited recoverability. Comparing these effects requires separate observations of output, practice, ownership, and work after conditions change. [ATD, §6.11 — adaptation loops](#atd-section-6-11) · [ATD, §6.12 — hysteresis](#atd-section-6-12)

Recoverability also depends on adaptation history. Under the same current pressure, teams with different practice, role distributions, and preservation of grounds may have different possibilities for recovery. Technical restoration of a support restores access to its functions. Regaining capability may also require reconstructing connections, learning changed rules, and renewed practice. Testing hysteresis compares the loss and recovery of the same capability or reference norm. The reference norm is defined through observed independent practice. The comparison accounts for the effective gap between demand and available capacity: identical external pressure may accompany different resource states. ATD treats this dependence on the preceding trajectory as hysteresis. [ATD, §6.12 — hysteresis and recoverability](#atd-section-6-12)


### 7.5. The Intermodel Relationship and Its Testing

In THM, the actual depth of an individual decision shows how far verification has reached into nested connections and grounds. In ATD, orchestration order characterizes which dependencies between decisions a team can coordinate and decompose into actions. The intermodel hypothesis is that a sustained reduction in the depth of decisions on which mutual checks depend reduces the likelihood that a team can independently construct, verify, and maintain coordination of the corresponding order. The distribution of functions, support availability, and the possibility of reconstructing grounds matter. The depth of individual checks and the team's capability to resolve discrepancies when the task, membership, or tool changes are assessed separately. [ATD, §6.7 — the bridge between the models](#atd-section-6-7)

ATD's integrated mechanics has the status of the author's working hypothesis. It distinguishes observed events, analytically reconstructed indicators, latent characteristics, and synthetic scenarios. For example, in a studied population of 986 nodes, the top decile, defined separately in each 28-day window, accounted for an average of 51.6 percent of recorded email contacts. Observation covered 18 such windows, or 504 days. When the entire period was aggregated, the top decile's share was 46.9 percent. This is evidence of event-load concentration in a particular channel. Assessing a node's capacity additionally requires task content, dependencies, checks, and outcomes. A causal conclusion about the threshold requires comparable time windows, alternative explanations, and a traceable sequence of changes. For transfer between domains, unit definitions, measurement, and calibration are specified anew. [ATD, “Map of Evidential Status”](#atd-evidence-status) · [ATD, §9.2 — the observed episode](#atd-section-9-2) · [ATD, Evidence and Measurement Appendix, subsection 8 — pilot design and limitations](#atd-evidence-appendix-section-8)

CCM considers these transitions as relationships with their own testing conditions. Each transition specifies material functions, the system boundary, the time window, and the way a local change is transmitted to other decisions. Detecting an inaccessible shared condition, preserving alternatives, and drawing on the reserve after a regime change become separate links in this analysis. Their contribution is tested through changes in work on both sides of the transition. [CCM, §§3–5 — intermodel relationships and their testing](#ccm-section-5)


### 7.6. From an Episode to Diagnosing Regime Change

For diagnosis, the model distinguishes an individual event, a recurring manifestation, a comparable indicator, and a coherent set of indicators. An individual handoff delay shows that a problem occurred in a particular episode. If handoff regularly takes longer on comparable tasks and involves renewed searches for the conditions of earlier verification, a reconstruction-cost indicator can be defined. Inferring a systematic change requires comparing this indicator with others. For example, an increase in the number of dependencies may be followed by successive increases in coordination costs, verification delays, repeated work, and the share of tasks that cannot be continued from preserved traces. At each link, measurement comparability and alternative causes are checked, including changes in shift composition and task difficulty. [ATD, §8.1 — from event to signal](#atd-section-8-1) · [ATD, §8.3 — relating a signal to a mechanism](#atd-section-8-3)

Temporal sequence is particularly important for comparing expanding and eroding adaptation. Faster output immediately after support becomes available enables assessment of the proximal effect. Capability dynamics are shown by repeated episodes, testing after a delay, and responses to changed conditions. Across the history of an investigation, it is possible to compare how well shifts reconstruct hypotheses and constraints from handed-over traces, which actions they perform when the original tool is unavailable, and how the time required to return to verifiable work changes. This design connects a change in work organization to an observed change in the process and its robustness. Interpretation of these measurements retains the status of empirical testing of individual model links. [ATD, Evidence and Measurement Appendix, subsection 10 — causal discipline](#atd-evidence-appendix-section-10)

When a decision is revised, the sequence of available local corrections, their outcomes, changes in grounds, and transition cost are recorded. This distinguishes improvement within the existing field of decisions from a transition to a different problem formulation. Observation records whether the alternative used existed before conditions changed, who had access to its grounds, and what checks were needed to apply it. Robustness and adaptability are assessed through whether a sufficient result is preserved and at what cost a new way of working is achieved. [CCM, §§4–5 — transitions and discriminating tests](#ccm-section-5)


## 8. Domain and Applied Projections


### 8.1. Conditions for Transferring Mechanisms

Cognitive mechanics connects an applied problem with a general explanation through a particular mechanism. In the original case, the researcher establishes which model a person constructs, which operations other participants and external means perform, and how the distribution of those operations affects the outcome. In a new field, the researcher seeks conditions under which that relationship may persist. Transfer changes the material, unit of observation, cost of error, and available verification methods. For example, finding the grounds of a decision in technical documentation and reconstructing the logic of a proof in a learning task both require reconstruction of connections. In the first case, the outcome is a justified next step in a particular system; in the second, it is the capability to reconstruct the conclusion and apply it to different material.

An applied conclusion requires its own justification. Even with a similar mechanism, the usefulness of a particular support depends on participants' experience, access conditions, the distribution of responsibility, and the time allocated to the work. The boundary of transfer can be formulated through an observable consequence and the conditions under which it appears. If a support preserves grounds and a participant can use them, reduced costs of model reconstruction after a pause are expected. The magnitude of the gain, its effect on decision quality, and capability change remain questions for that case. The DMF checklist calls for diagnosing new conditions, revising the model, and testing an alternative in the changed case. [DMF, Appendix B — Transfer and applicability](#dmf-section-28)

Transfer distinguishes changes in material within an adopted solution method from revision of the grounds defining permissible methods. The first case tests preservation of material relations; the second justifies a new problem formulation and assesses its implementation cost. Transfer between scales additionally establishes which roles and dependencies provide the same function. An available reserve of approaches is considered together with the possibility of reconstructing their grounds and testing their suitability in the new field. [CCM, §6 — transfer conditions](#ccm-section-6)


### 8.2. Learning and Capability Development

In learning, the object of transfer is the relationship among external support, model reconstruction, and subsequent independent work. A worked example enables a learner to identify material task features, see the verification process, and compare alternatives. To trace the contribution of such support, it is useful to establish which action the learner performs with it and which ground the learner can explain independently. Successful performance following an example characterizes the current episode. Capability change appears on return after a pause, in a task with changed conditions, and with reduced assistance. Explanation quality, correctness of the result, and flexibility of transfer provide different information about learning.

For example, diagnostic training can show a learner how two similar symptoms relate to different causes. In the first task, a table links each cause to its conditions of manifestation and a verifying observation. In the next task, one condition changes and the table is reduced to a list of observations. The researcher examines whether the learner identifies the changed constraint, selects a discriminating check, and can explain its result. If improvement depends on memorizing a ready-made action sequence, it will remain tied to that familiar sequence. If a reconstructible model has been retained, the learner will be able to reorganize the sequence for the new conditions. The applied question concerns the relationship between support design and reproducible capability in that class of tasks. [CgX, §12.2 — CgX's educational projection](#cgx-section-12-2)


### 8.3. Environmental Design and Cognitive Experience

The subject of the discipline of Cognitive Experience (CgX) is the cognitive quality of the relationship among the human cognitive agent, task, environment, and external support over time. The human cognitive agent may be a person or group that understands the task, selects an action, and bears responsibility for the decision. The environment sets working conditions, while supports distribute the work among participants, documents, interfaces, and automation tools. CgX's unit of analysis is the complete cognitive episode. It encompasses task entry, context recovery, construction of a working model, choice and action, result verification, trace preservation, and subsequent return or handoff. Individual steps may recur, and their performers may change during the work. [CgX, §2.1 — the subject of CgX](#cgx-section-2-1) · [CgX, §4.1 — the complete episode](#cgx-section-4-1)

The design cycle begins with observing work and identifying where a loss occurs. The researcher reconstructs the likely mechanism and specifies which data can distinguish it from alternatives. The designer translates the finding into a change in representation, action sequence, or distribution of operations. The subsequent test examines how the change affected the entire episode, who now performs verification, and who has access to its grounds. For example, a linked representation may reduce transitions between sources while increasing the amount of verification needed when information is updated. The decision about applicability rests on working-model quality, the episode's full cost, and preservation of decision ownership. If the effect diverges from expectations, renewed observation can refine the mechanism or identify the area to which costs have moved. [CgX, §13 — from research to design](#cgx-section-13) · [CgX, §16 — retesting](#cgx-section-16)

The same observed failure may require different changes. Repeated status questions arise when task state is hard to find, when parties understand the readiness criterion differently, or when the decision is accessible to only one role. In the first case, design concerns the path to information; in the second, alignment of the verification criterion; in the third, the distribution of access and authority. The choice of intervention follows from the established cause and remains testable. If participants find the status faster after navigation changes but still differ in their understanding of readiness, the observation refines the effect's boundary and indicates which mechanism should be investigated next. [CgX, §13 — areas of intervention in CgX](#cgx-section-13)


### 8.4. Organizations, Economics, and Institutions

Within an organization, an individual cognitive episode belongs to a sequence of interdependent tasks. One employee's delay in recovering context may require clarification from several colleagues and postpone verification of a decision. If this transition recurs, some available time goes toward servicing the consequences of earlier losses. At this scale, ATD makes it possible to examine how coordination arrangements connect individual episodes with reconstruction, rework, and accumulated systemic debt. The organizational level becomes relevant when losses recur, subsequent decisions depend on a delayed result, and the distribution of load among roles becomes visible. [ATD, §5 — channels of systemic debt in ATD](#atd-section-5) · [CgX, §12.3 — CgX's organizational projection](#cgx-section-12-3)

The economic projection adds the question of who bears the costs and who receives the gain. Shorter handoff preparation releases resources for the sending role. When this causes the recipient to repeat checks and defer dependent work, the organization pays elsewhere. Assessment benefits from distinguishing each participant's time, delay before the decision, amount of rework, and consequences of error. The conclusion also depends on incentives. If a person is evaluated by the speed of completing a stage, they may reduce work on the trace while increasing the next participant's workload. An economic explanation considers the valuation of labor and allocation of resources alongside cognitive cost. [CgX, §7.2 — full episode cost in CgX](#cgx-section-7-2)

At the institutional level, rules of access, accountability, and authority matter. When a decision passes between departments, the working model includes applicable rules, limits of discretion, revision methods, and sources available to both parties. A high-quality trace may preserve the decision's grounds, while authority to verify and change it determines whether the recipient can use them. Transferring the mechanism requires showing which actions are established by a norm, who controls the means of verification, and how individual participants' decisions change coordination across the system. One episode helps identify a break. A conclusion about a stable institutional effect requires observation of rules and consequences across a series of connected decisions. [ATD, §7 — ATD's organizational and institutional scales](#atd-section-7)

In research on public decision-making, an analogous formulation may concern how information about a measure's consequences reaches the body authorized to revise it. Participants collect data under different rules and use different assessment criteria. The explanation must trace information transformations, selection grounds, and the feedback path. A judgment about the quality of this organization is supplemented by analysis of authority, interests, and accountability. For example, the possibility of comparing a report with primary data improves verification conditions. The effect of that verification on the outcome depends on who may initiate revision, which arguments matter, and how disagreements are considered. This formulation connects cognitive mechanics with institutional research through particular functions and procedures.


### 8.5. The Running Case: Diagnostic Handoff between Shifts

Let us return to the shift handoff in §2.4. The design change concerns the card with which the recipient enters the investigation. Two initial versions are compared: a card containing the status and a log link, and a card containing a structured trace. Section 9.2 adds free-form text with the same content as the structured trace to test the contribution of structure separately. [CgX, §9.4 — handoff as part of the episode in CgX](#cgx-section-9-4)

The structured trace records the load hypothesis, the intervals being compared, the log version, and the limitation associated with incomplete configuration history. The trace identifies the data needed for verification and who is authorized to initiate it. If the recipient discovers that the peak coincided with a component update, they may revise the next step. The capability to reconstruct the verification process and apply it after conditions change is tested in §9.2. [THM on the model-reconstruction package (§15.4)](#thm-section-15-4) · [CgX on the verifiability of support (§6.3)](#cgx-section-6-3)

THM explains why access to grounds may reduce reentry cost. The recipient can reconstruct connections among observations, the limitation, and the next action with fewer consultations of scattered data. ATD connects recurring losses at such transitions with reconstruction and rework that occupy capacity in the organizational contour. CgX defines which contribution can be tested within the episode itself. The recipient explains why load remains a working hypothesis, separates verified circumstances from the open question, and selects an action in light of available data and authority. An alternative explanation of the gain concerns the recipient's experience. An engineer familiar with this failure may reconstruct the verification process from a brief card. The comparison accounts for experience and case complexity. [THM on reentry cost (§15.4)](#thm-section-15-4) · [ATD on diagnostic channels (§8.2)](#atd-section-8-2)

The immediate episode is assessed for the effort spent preparing the trace, the time the recipient spent entering the task, and what they could actually verify. The full cycle accounts for both shifts' labor, clarification requests, log consultations, repeated checks, and error-correction work. Quality appears in preservation of the ground, appropriateness of the next check, and the possibility of changing the selected action when new data arrive. Preservation of human control appears in the recipient's capability to check the source, contest the inherited hypothesis, and explain the choice. An unfavorable outcome is also possible: a rigid template entrenches the first hypothesis, trace preparation consumes more resources than it saves at handoff, or the recipient can see the verification criterion but lacks access to the data. Each outcome identifies a particular condition on which the solution's suitability depends. [CgX, §7.2 — full cost](#cgx-section-7-2) · [CgX, §10, T1 — reentry and handoff](#cgx-section-10-t1)

Testing aims to distinguish three outcomes that may diverge. The card may enable rapid entry, the working model may survive a change in participant, and capability for the next diagnosis may change after a series of handoffs. If time is saved but unjustified checks increase, the designer returns to the trace's content and the presentation of constraints. If the model is preserved but recording costs are high, the designer specifies which information can be taken automatically from the log and where an explicit judgment by the outgoing shift is required. These results enable testing the explanation at the part of the episode where it predicts a change. [CgX, §10 — CgX time horizons](#cgx-section-10)

The delayed test concerns the next failure of comparable complexity. With reduced support, it assesses whether the engineer can identify a material change, select a check, and leave a reproducible trace. If difficulties arise when assistance is reduced, it is necessary to establish which operations still depend on support. This distinction is used in §9.4. [CgX, §10, T2 — transfer and dependence](#cgx-section-10-t2)

One environmental change may accelerate work in the current episode, redistribute costs across roles, and change a capability that can be assessed only in subsequent tasks.


## 9. Research Program: From Observation to Testing a Mechanism


### 9.1. The Testing Sequence

The research program begins by establishing which operations, states, and dependencies can be distinguished in observation. In the investigation-handoff task, it is necessary to distinguish reconstruction of the goal and grounds from file search, coordination of the next action from waiting for authorization, and actual repetition of a check from justified verification of changed conditions. These distinctions determine which data the study needs and which explanations can compete.

The next step concerns testing the local mechanism. A change in support should affect action through the proposed intermediate process. If a trace works by restoring material connections, the effect should appear in which grounds the recipient can identify and use. If it works as a more noticeable pointer to the task, the observed gain may be limited to finding it faster. Both mechanisms can reduce entry time. Measuring reconstruction quality and the selection of a check makes it possible to distinguish them.

After local testing, the connection between episodes is investigated. Here, recurrence of changes, dependencies between roles, and cost redistribution matter. A change in one area of work may affect the organization through a queue of requests, the need for repeated verification, or released specialist time. Assessing these consequences requires observation series with comparable task structures and an explicit time window. This scale makes it possible to investigate when observed local improvements change the working conditions of the system of cognition. [ATD, Evidence and Measurement Appendix, subsection 9 — the map of evidential roles](#atd-evidence-appendix-section-9)


### 9.2. A Hypothesis about Working-Model Reconstruction

The first proposed study would compare three ways of handing over one stage of an investigation. A status card states the hypothesis's status and links to the original log. Free-form text adds observations, the grounds of the hypothesis, the comparability limitation, and the next discriminating test. A structured trace conveys the same information and semantic connections in explicit fields. Across the three versions, source data, available time, means of access, task complexity, and authority are comparable. Comparing the status card with the structured trace assesses the effect of two complete handoff methods. Comparing free-form text with the structured trace assesses the contribution of structure with identical content.

The working hypothesis is that handing over grounds and verification conditions reduces reconstruction costs relative to a status card. An additional hypothesis concerns the contribution of structure with identical content. The recipient should be able to explain what was observed in the two intervals, why the configuration difference matters, and which observation would advance verification. Reconstruction quality is assessed through how accurately the participant reconstructs relations and uses them to select an action. Time to first opening the log is recorded separately.

A participant may memorize the action sequence on the card and repeat it successfully. To distinguish reproduction from working with a model, one condition is changed. For example, the recipient is told that some observations belong to a different configuration. The test examines whether the recipient revises the applicability of the comparison and can explain which data are needed next. If improvement appears only in the familiar sequence, the explanation through reconstruction of a transferable model narrows to assistance in a particular episode.

If the structured trace helps reconstruct grounds and select a check more accurately after conditions change than free-form text does, the result supports the hypothesis of a structural contribution. If both detailed versions yield comparable gains relative to the status card, the result supports an explanation through handoff content. Concluding that the two detailed versions are similar requires enough precision to exclude a predefined practically significant difference. If only search time decreases, the observation supports a navigational explanation.

The study can use comparable learning or simulation tasks, with variants assigned across participants or a counterbalanced presentation order. With repeated participation, transfer of experience between tasks is taken into account. Substantive assessment may use anonymized response records without identifying the support version. Scoring rules are specified before results are compared. To assess the effect's origin, the study records domain familiarity, baseline ability to interpret logs, and actual use of trace elements. [ATD, Evidence and Measurement Appendix, subsection 5 — the independent-reconstruction test](#atd-evidence-appendix-section-5)


### 9.3. A Hypothesis about Systemic Costs

The second proposed study concerns recurring handoffs. The proposed mechanism is that an accessible trace reduces repeated reconstructions, while released capacity makes previously deferred checks and subsequent tasks possible. This hypothesis requires observation of intermediate consequences. Reduced repeated search, a shorter queue for an experienced specialist, and changes in the timeliness of checks may occur at different times.

The unit of observation is a connected series of episodes with specified roles and work types. Each episode accounts for handoff preparation, entry time, repeated requests, checks, corrections, and the remainder of open tasks. Both shifts' time is recorded on a comparable basis. Waiting duration and participants' labor are usefully represented separately. A case may finish earlier through redistribution of waiting while total labor remains unchanged or increases.

Systematization debt is investigated through accumulated discrepancies between current practice and available grounds; its servicing is investigated through costs incurred when these discrepancies are encountered again. For example, an unrecorded exception in a procedure may remain unnoticed for a long time. When conditions change, it prompts a request to an experienced participant, renewed verification, and correction of already completed work. After the recording method changes, disappearance of these episodes requires delayed testing because new records begin to operate as the relevant class of tasks is encountered again. [ATD, §5 — systematization debt](#atd-section-5)

Comparing periods requires accounting for changes in task flow, personnel, log availability, and organizational rules. Phased introduction of a change in comparable contours allows observation of where the dynamics coincide with the support's introduction and where they are related to overall load. If only observation is available, the event sequence and qualitative examination of mechanisms support the explanation within the described case. Establishing a more general effect requires repeated observations under other conditions.

The threshold hypothesis is investigated under several regimes of load and resource availability. There may be a range in which the system preserves quality up to a particular combination of conditions, beyond which the share of deferred checks and repeated work increases. Establishing this transition requires observations on both sides of the proposed region and assessment of robustness to the choice of indicators. A number obtained for one team or constructed in a scenario characterizes a particular calibration. Transfer requires testing the comparability of tasks, scales, and work organization. [ATD, §6.6 — forms of threshold diagnostics](#atd-section-6-6)

A separate comparison concerns the available reserve of alternatives when conditions change. Before the change, differing approaches, holders of their grounds, and maintenance costs are recorded. A change is then specified under which the previous solution method becomes insufficient. Observations cover detection of the discrepancy, duration of local corrections, the point at which grounds are revised, the selected alternative, and the full cost of returning to a sufficient result. Interpretation accounts for baseline experience, additional resources, data access, and authority. A difference in the number of recorded variants alone leaves their accessibility and suitability open.

The proposition about the role of human agency is tested through a sequence of actions: who notices a new condition, whether that person can question the previous approach, and how the assessment changes shared verification. Configurations with different distributions of these functions are compared under known resources and coordination methods. If the result is maintained through another role or an external support, this is accounted for as a change in function distribution. [CCM, §5 — testing the functional contribution](#ccm-section-5)


### 9.4. A Hypothesis about Capability Change with Support

The third proposed study would distinguish immediate assistance, the stability of reentry, and subsequent capability change. In the immediate episode, observations concern which actions became available and what they cost. Reentry or handoff tests preservation of the grounds. After a series of episodes, a material task condition is first changed while access to support is maintained. In a separate comparison, the critical part of assistance is restricted on a comparable task while the ordinary means for that class of work are preserved. Changing both the task and the support then makes it possible to investigate their interaction. [CgX, §10 — observation time horizons](#cgx-section-10) · [CCM, §5 — separate testing of conditions and support](#ccm-section-5)

The hypothesized expansive trajectory is one in which assistance contributes to forming a verification schema available to the person. Current work quality may then improve, and when support is subsequently reduced, the person retains the capability to identify the changed condition, reconstruct the ground, and select a check. Another hypothesized trajectory involves sustained improvement in supported performance alongside difficulties with independent revision. Such dynamics may be related to the person's rarely performing the operations on which reproducible capability depends.

The study distinguishes three outcomes: capability development, stable compensation, and erosion of a previously available capability. Baseline performance and recovery are recorded before the series of supported episodes; repeated tests vary task conditions and access to critical assistance separately. Preservation of a gain only with support characterizes compensation. A decline in previously available capability requires separate confirmation relative to baseline, accounting for performance conditions. Difficulty after assistance is removed does not by itself distinguish these outcomes.

The delayed outcome also depends on experience, the interval between episodes, task similarity, and familiarity with the interface. Reducing assistance itself changes working conditions. The observed decline is therefore compared with ordinary performance variability and with the results of participants who worked under different support conditions. Testing recovery quality requires establishing which functions were actually lost with the support and which remain available through ordinary means of activity.

Recoverability of a distributed system is investigated separately from an individual's mastery. It may be provided through role changes, access to source data, a backup procedure, and partially preserved traces. The test defines an acceptable continuation regime under restricted support and examines which critical functions remain available. A simulation task allows failure and handoff conditions to be varied in a controlled setting. [ATD, Evidence and Measurement Appendix, subsection 6 — recoverability and external dependence](#atd-evidence-appendix-section-6)


### 9.5. Indicators and Conclusions

Comparison of variants examines the sequence proposed by the explanation. Support availability should change a particular action. The change in action should appear in model quality or episode cost. A systemic effect requires observation of consequences in related tasks. Measurements at each stage make it possible to detect where the chain holds and where a discrepancy arises. This structure allows conclusions within one study to have different statuses.

| Observed change | What it can establish | Additional grounds for a broader conclusion |
|---|---|---|
| The recipient finds the source data sooner | A change in navigation or accessibility in this episode | Testing which grounds the recipient can extract and apply |
| The recipient preserves material constraints when choosing the next action | Reconstruction of part of the working model | Repetition with a different task and changed conditions |
| Requests and repeated checks decrease across a series of handoffs | A possible change in recurring costs | Accounting for workload, experience, shifts in costs across roles, and changes in quality |
| The system preserves a sufficient result under a specified perturbation | Robustness within the investigated range of conditions | Testing effect duration, critical dependencies, and cost distribution |
| When conditions change, participants revise the grounds and apply an available alternative approach | Adaptability manifested in this transition | Accounting for the initial reserve, resources, authority, and full transition cost |
| After disruption, the system resumes critical functions and achieves a sufficient result | Recoverability of the configuration under study | Recovery time and cost; separate assessment of individual mastery, control, and responsibility |

Indicators are first defined in units of observation. Time, the sequence of operations, errors, completeness of explanation, and accessibility of source information retain their separate meanings. A composite measure is admissible when its construction rules are explicit and the result's sensitivity to them is assessed. Assessments of the distribution across roles reveal changes concealed by averaging. For example, identical mean recovery times may coexist with an increasing number of severe cases concentrated in the new shift or with a single specialist.

Alternative explanations are recorded before data are interpreted. In the running example, these include domain familiarity, access to materials, configuration complexity, authority, workload, and familiarity with the interface. Each condition specifies the operation through which it could produce the observed result. If the available data-collection design leaves explanations indistinguishable, the conclusion describes the observation and the range of mechanisms consistent with it. Refinement uses a comparison that changes a material condition while preserving task comparability. [ATD, Evidence and Measurement Appendix, subsection 10 — causal discipline and limitations](#atd-evidence-appendix-section-10)


### 9.6. Refining the Model from Results

Development of the framework rests on comparison of the predicted and observed course of events. If a handoff version reduces search time while the capability to explain grounds remains unchanged, the explanation's scope is limited to information accessibility. If reconstruction quality improves at the cost of workload for the sender, cost distribution and trace reusability require refinement. If the result appears only with high baseline experience, experience becomes an applicability condition. Each refinement concerns a particular relationship and preserves the possibility of further testing.

Testing the THM–ATD connection involves comparing episode series with similar load, dependencies between decisions, role distributions, and support access. If decision depth declines persistently while the team independently detects and resolves discrepancies with its previous reliability, the hypothesis is weakened for the observed conditions. If coherence is maintained by moving verification to another role or tool, it is necessary to establish which functions were substituted and how the team performs when this support is restricted. With insufficiently precise observations, the question of the relationship remains open.

A substantive model change may concern a concept, scope of applicability, proposed mechanism, or measurement method. For example, the frequency of repeated requests may prove a poor measure of handoff losses in a team where questions serve regular mutual verification. The distinction between requests for missing information and requests that test an already reconstructed model is then refined. The same observed operation takes on a different role according to its place in the activity.

To compare a calculated trajectory with new observations, the model version, indicator definitions, input series, parameters, and corridor-construction rules are fixed in advance. The result is then tested on data not used for fitting. Recalibration creates a separate calculation version; its quality is compared with the preserved calculation over the same observation interval. Alongside first attainment of sufficiency, the assessment covers its maintenance, reopening of the gap, and recovery after conditions change. [CCM, §5 — calibration and testing of dynamics](#ccm-section-5)


## 10. Development of the Discipline


### 10.1. Expanding the Research Field

The development of cognitive mechanics depends on how precisely transitions between local and distributed processes are described. Across several classes of human activity, it is possible to compare how methods of retention, handoff, verification, and recovery combine with access rules and the distribution of responsibilities. Recurrence of individual mechanisms provides grounds for seeking shared conditions of their operation. Discrepancies help identify which differences in the environment and organization need to be included in the model.

Generalization to new areas of human activity requires accounting for their own units of action and result criteria. Handoff in an engineering shift, learning, and an institutional decision may all involve reconstruction of grounds. The subject matter, authority, consequences of error, and verification methods change in each case. Developing comparable descriptions makes it possible to test where the shared schema actually explains the work and where additional mechanisms are needed.

One strand of the program investigates how local assessments and preserved differences between approaches affect the reserve of solutions available to a system. It compares the cost of maintaining this reserve, its use after conditions change, and subsequent possibilities for work. The outcome may depend on the level of revision: an approach offering no advantage within the previous problem formulation may become useful after its grounds change. Testing traces the availability of alternatives before the transition, the grounds for selection, and application costs. [CCM, §§4–5 — the reserve and changes in conditions](#ccm-section-5)


### 10.2. A Comparative Perspective

The cognitive organization of other forms of life offers a prospect for extension. The question of broader applicability concerns particular mechanisms, such as signal use, changing action through feedback, and coordination. Comparative research needs to define which behavior, relationship, or transformation is observed in each case, how the unit of analysis is specified, and on what grounds the mechanism is considered comparable.

Similar outcomes may arise through different forms of organization. Joint attainment of a state may depend on local interaction rules, stable environmental signals, or distributed use of representations. Selecting an explanation requires data on how the outcome is achieved. When a concept is transferred from the analysis of human activity, separate justification is required for which signs correspond to the distinction being used and which properties depend on specifically human means of organization, including language, records, and the institutional distribution of responsibility.


### 10.3. Training Specialists in Systemic Synthesis

The need for such specialists arises in tasks whose explanation requires connecting an observed operation, the participant's working model, the distribution of functions, and organizational conditions. A specialist needs to be able to identify the unit of analysis, reconstruct the logic of a transition between scales, and show which data can test the proposed mechanism. This need concerns the development of the discipline. The content of training may be defined as research practice, tested comparisons, and analyzed applied cases accumulate.


### 10.4. What the Program Will Help Us Distinguish

If the program produces stable results, we will be able to establish under what conditions a change that speeds up an individual episode also develops a team's capability. It will become clearer how costs are redistributed across roles and which functions remain available when support is restricted. These distinctions will provide grounds for designing an environment in which a person can revise a decision and a team can continue working when the task, membership, or available means change.


## Appendix 1. Core Concepts

| Concept | Working meaning in this text | Where it is developed |
|---|---|---|
| Working model | An organization of relevant relations that a participant can use for action and verification in the task at hand | Sections 2 and 5 |
| Local contour | A particular participant's cycle of work with a model, action, and feedback within an activity | Sections 2 and 5 |
| Cognitive system | A contour delineated for a task and interval, in which participants and means obtain, transform, and verify information for action | Section 2 |
| Distributed cognitive system | A cognitive system in which relevant functions are distributed among connected participants and means | Sections 2 and 6 |
| System of cognition | The organization of roles, conditions, procedures, and means that enables the performance and reproduction of cognitive work | Sections 2 and 7 |
| Working horizon | A mode in which a participant retains relevant model layers and can connect, verify, reconstruct, and transfer the model's structure | Section 5 |
| Actual decision depth | The level of nested connections and grounds reached by verification in a particular episode | Sections 5 and 7 |
| Operational trace | An accessible representation of the work state, grounds, and conditions for continuation | Sections 5 and 6 |
| Systematization debt | The accumulated discrepancy between changing practice and available verifiable models, traces, and rules | Section 7 |
| Orchestration order | The order at which a flow of interdependent decisions of the preceding order is coordinated | Section 7 |
| Decision ownership | The capability available to a participant or contour to reconstruct grounds and control material steps in the decision | Sections 6–8 |
| Recoverability | The capability to resume critical functions and restore a sufficient result after disruption, accounting for time, costs, and available means | Sections 7 and 9 |
| Human agency | A person's capability to originate intention, independent assessment, choice, and redirection; in distributed work, it contributes to detecting conditions and revising decisions | Sections 6 and 7 |
| Reserve of alternatives | An accessible set of differing approaches, partial models, skills, and distinctions whose grounds can be reconstructed and subjected to further verification | Sections 7 and 9 |
| Level of decision revision | The level of formulation at which changes are made to the grounds defining the field of permissible implementations of lower-level decisions | Sections 5 and 7 |
| Decision invariants | Relations and requirements accepted as preserved conditions when selecting implementations at a given level; their grounds may be revised at the parent level | Sections 5 and 7 |
| Transition cost | The costs of preparing, verifying, learning, and implementing a changed decision, accounting for coordination, temporary disruption of work, and subsequent maintenance | Sections 7 and 9 |
| Robustness | The capability to preserve critical functions and result sufficiency under perturbations within a specified range of conditions | Sections 7 and 9 |
| Adaptability | The capability to change a model, course of action, or organization of functions when conditions change materially, achieving a sufficient result while accounting for the full cost of change | Sections 7 and 9 |


## Appendix 2. Model Sources

The [excerpts below](#model-source-excerpts) reproduce passages cited from the corpus editions of 9 December 2026. The DOIs in the table identify the specific editions.

| Source | Version | Edition DOI |
|---|---|---|
| [Think Horizons Model](#thm) | 2.0 | [10.5281/zenodo.24998072](https://doi.org/10.5281/zenodo.24998072) |
| [Adaptation Threshold Dynamics and Systemic Effects of Distributed Cognition](#atd) | 3.0 | [10.5281/zenodo.24998019](https://doi.org/10.5281/zenodo.24998019) |
| [Cross-Scale Cognitive Mechanics (CCM)](#ccm) | 1.0 | [10.5281/zenodo.24990909](https://doi.org/10.5281/zenodo.24990909) |
| [Cognitive Experience (CgX)](#cgx) | 2.0 | [10.5281/zenodo.24998093](https://doi.org/10.5281/zenodo.24998093) |
| [Domain Modeling Framework (DMF)](#dmf) | 2.0 | [10.5281/zenodo.24998102](https://doi.org/10.5281/zenodo.24998102) |

The principal sections for reading and verification are listed below.

| Work | Principal grounds for reading and verification |
|---|---|
| Think Horizons Model (THM) | [THM, §4 — the working model and reconstruction](#thm-section-4), [THM, §10 — horizons and their modes](#thm-section-10), [THM, §11 — the formalized core](#thm-section-11), [THM, Part II — external mediation](#thm-part-ii) |
| ATD | [ATD, §1 — subject and unit of analysis](#atd-section-1), [ATD, §6 — effective dynamics and thresholds](#atd-section-6), [ATD, “Map of Evidential Status”](#atd-evidence-status), [ATD, Evidence and Measurement Appendix, subsection 2 — measurement architecture](#atd-evidence-appendix-section-2) |
| Cognitive Experience (CgX) | [CgX, §2.1 — the discipline's subject](#cgx-section-2-1), [CgX, §4.1 — the unit of analysis](#cgx-section-4-1), [CgX, §7.2 — episode cost](#cgx-section-7-2), [CgX, §16 — the applied cycle](#cgx-section-16) |
| Cross-Scale Cognitive Mechanics (CCM) | [CCM, §2 — levels of description](#ccm-section-2), [§3 — intermodel relationships](#ccm-section-3), [§4 — systemic dynamics](#ccm-section-4), [§5 — testing mechanisms](#ccm-section-5), [§6 — transfer conditions](#ccm-section-6) |

<a id="model-source-excerpts"></a>

### Source excerpts

These excerpts reproduce the cited passages from the corpus editions of 9 December 2026.


<a id="thm"></a>

#### THM

[Think Horizons Model](foundation-thm-full.md). Version 2.0, 9 December 2026. DOI [10.5281/zenodo.24998072](https://doi.org/10.5281/zenodo.24998072).

<a id="thm-section-4"></a>

##### THM, §4. Thinking as the Construction of a Working Model of Reality

###### 4. Thinking as the Construction of a Working Model of Reality

Section 4 introduces the working model of reality as the first internal object in THM. At this stage, the discussion is not yet about the H1–H5 horizons or the full process dynamics of cognition flow, but about a more basic mechanism: from incomplete signals, the human cognitive agent must construct a temporary model of the situation, retain it within a biologically constrained cognitive system, verify it against feedback, and, when necessary, rebuild it without losing overall orientation.


<a id="thm-section-4-1"></a>

##### THM, §4.1. The Working Model as the Central Object of THM

###### 4.1. The Working Model as the Central Object of THM

THM starts from the premise that, within thinking, the human cognitive agent does not act on reality "as such," but on a **working model of reality**. A working model is a temporarily assembled neurocognitive organization of a situation that is sufficient for orientation, interpretation, prediction, action selection, and verification of the result.

The working model is not a static representation and is not identical to long-term knowledge. It is retained as a current configuration of relations among perceived features, memory, linguistic and semantic structures, bodily states, domain schemas, expectations, and goals that are salient to the human cognitive agent. Its quality therefore depends not only on which elements are available, but also on whether the nervous system can maintain their working coherence without breakdown, excessive simplification, or loss of relevant constraints.

The working model does not have to be complete. It must be sufficiently fit for the current unit of intellectual work:

- retain the essential elements of the situation;
- connect them into a causal, semantic, or procedural structure;
- distinguish what is relevant from background noise;
- form expectations about possible consequences;
- support action, inference, verification, or refinement;
- preserve minimal traceability of why the selected assembly is considered workable.

Knowledge in THM therefore matters not as a sum of fragments, but as the quality of relations that can be activated, retained, verified, and, when necessary, reconstructed within the working model.

A working model does not arise by retrieving a ready-made file from memory. It is assembled from previously stabilized relations, traces of decisions, schemas, perceptual distinctions, linguistic markers, and conditions of applicability. In domain work, this reconstruction increasingly relies on previously assembled task models: the human cognitive agent does not construct the object from scratch, but activates and rebuilds a network of relations already formed through external material and personal experience.


<a id="thm-section-4-2"></a>

##### THM, §4.2. From Signal to Model: Reconstruction as a Basic Operation

###### 4.2. From Signal to Model: Reconstruction as a Basic Operation

The human cognitive agent almost never receives reality as a complete whole. What enters a cognitive episode are fragments: features, events, words, other people's formulations, data, errors, bodily states, social signals, and traces of causality. These fragments differ in precision, salience, and relation to prior experience. A working model emerges when the human cognitive agent connects them into a configuration sufficient for action and verification.

This assembly requires **cognitive reconstruction**: completing missing relations, compressing the material, testing assumptions, and selecting what should count as relevant. Neurophysiologically, reconstruction depends on the interaction of attention, working memory, long-term schemas, predictive expectations, and interoceptive and emotionally salient signals. The same external material can therefore lead to different working models in human cognitive agents with different domain preparation, different states of the M-contour, and different degrees to which the retention resource remains intact.

**Figure THM-4.1 — From Fragmentary Input to a Working Model.** The diagram shows that a working model is not received in ready-made form but is assembled through selection, cognitive reconstruction, and feedback-driven updating.

```mermaid
flowchart LR
    SIG["Fragmentary input"] --> ATT["Selection of salient<br/>features"]
    ATT --> REC["Cognitive<br/>reconstruction"]
    REC --> MOD["Working model"]
    MOD --> ACT["Interpretation /
action / verification"]
    ACT --> FB["Feedback"]
    FB --> REC
```

In this subsection, reconstruction is introduced only as the basic transition from fragmentary input to a working model. The full morphology of reconstruction, including its types, phases, and errors, is developed in Section 7. The process organization of inputs, cycles, traces, and competing claims on resources is treated separately in Part III.


<a id="thm-section-4-3"></a>

##### THM, §4.3. Prediction, Error, and Updating

###### 4.3. Prediction, Error, and Updating

The working model is retained as an organization of expectations. The human cognitive agent interprets the situation, acts, or draws a conclusion and then encounters either correspondence or discrepancy between what was expected and what occurs. In this sense, the working model has a predictive function: it specifies not only what the human cognitive agent "thinks about the situation," but also which features they expect to observe, which consequences they consider likely, and which errors they are able to notice.

Error therefore serves a constructive function in THM. It indicates where the working model is incomplete, overly compressed, incorrectly assembled, or applied beyond its domain of applicability. Neurocognitively, this matters because feedback does not simply add a new fact to the previous model; it can change the very way subsequent reconstruction proceeds. Each episode of verification can therefore alter the conditions of the next entry into the task.

The working model is updated when the human cognitive agent can notice a discrepancy, preserve enough of the structure of the current work, and rebuild the model without complete collapse of the working horizon. If the retention resource is reduced, an error may fail to produce refinement: the human cognitive agent may ignore it, substitute a simpler coherent interpretation for verification, or lose the original model and begin assembly again from the start.


<a id="thm-section-5-4"></a>

##### THM, §5.4. Task Switching and the Cost of Model Recovery

###### 5.4. Task Switching and the Cost of Model Recovery

Switching between units of intellectual work disrupts part of the working coherence that has already been assembled. After an interruption, the human cognitive agent must recover not only the "topic" but also the task configuration: what was central, which relations had already been established, which assumptions were being tested, which constraints were active, where the decision point was located, and which completion criterion was being retained.

Neurophysiologically, task switching requires reorienting attention, updating the current task set, suppressing residual activation from the previous task, and reconstructing the relevant context. Task switching is therefore not a neutral change of object. It changes the cost of the work because part of the resource is spent not on solving the problem but on restoring the conditions under which solving it becomes possible again.

Switching cost is especially high when the working model is multilayered. The more elements and relations were being retained, the greater the cost of recovery after an interruption. An environment with constant switching can therefore reduce the actual working horizon even when competence is preserved: the human cognitive agent remains capable of more complex work but does not receive sufficient uninterrupted resources to retain it.

**Figure THM-5.1 — Task Switching as the Cost of Recovering the Working Model.** The diagram shows that after an interruption, working coherence, criteria, and the decision point must be restored; it is not enough merely to remember the topic.

```mermaid
flowchart LR
    A["Working model"] --> B["Interruption / task switching"]
    B --> C["Partial loss of coherence"]
    C --> D["Context recovery"]
    D --> E["Model reassembly"]
    E --> F["Return to the decision"]
```

An unfinished unit of intellectual work continues to make a claim on resources if it has not left a sufficient trace or has not been brought to closure within a working model. When full assembly is not possible, the system may reduce task complexity: simplify the object, lose some constraints, or accept a poorer model as sufficient. Such closure saves resources in the moment, but it can stabilize a weak model and reduce the predictive power of domain knowledge.


<a id="thm-section-6-11"></a>

##### THM, §6.11. M-budget, Task Versions, and Stress Calibration of the M-contour

###### 6.11. M-budget, Task Versions, and Stress Calibration of the M-contour

The M-contour selects not only whole tasks but also **task versions**. The same task frame can be traversed through different strategies: deep reconstruction, a ready-made domain procedure, external support, formal closure, a causal search for relations, or a compressed heuristic route. The input to the M-contour is therefore not a "bare" task but a task version—a combination of frame, strategy, and selection parameters.

TaskVersion\_i = TaskFrame + Strategy\_i + M\_parameters\_i

The **task frame (`TaskFrame`)** specifies the goal, object of action, constraints, completion criterion, cost of error, available supports, and permissible depth. The **solution strategy (`Strategy`)** specifies how the task is traversed: an algorithm, heuristic protocol, domain route, causal assembly, or externally specified procedure. **M-contour parameters (`M_parameters`)** include salience, urgency, risk, cost of error, effort cost, expected N-depth, probability of completion, trace quality, interruption cost, and support requirements.

Strategy\_i = algorithm\_i + N\_depth\_i + checks\_i + supports\_i + stop\_conditions\_i + trace\_requirements\_i

The choice of task version matters when the complexity of the solution decreases. The M-contour does not select a "lower level" as such. It compares task versions by how traversable they are within the current budget of time, retention, verification, switching, risk, and permissible depth.

The **M-budget (`M_budget`)** is the functional state of the M-contour that determines how much time, retention, verification, switching, and depth are available to the current cognitive cycle and its competitors.

M\_budget = {  
Time\_budget,  
Hold\_budget,  
Verify\_budget,  
Switch\_budget,  
Error\_tolerance,  
Risk\_delay\_weight,  
Protective\_closure\_priority,  
N\_depth\_allowed,  
Trace\_quality\_required  
}

**Table THM-6.3 — M-budget Parameters.** The table defines the parameters of the M-budget as a functional state of the M-contour.

| Parameter | Meaning |
| --- | --- |
| `Time_budget` | permissible time for solving the task or closing the cycle; |
| `Hold_budget` | available retention resource for the working model; |
| `Verify_budget` | available resource for verification, feedback, and error detection; |
| `Switch_budget` | permissible switching cost between cycles; |
| `Error_tolerance` | permissible cost of error or incomplete closure; |
| `Risk_delay_weight` | weight assigned to the risk of delay; |
| `Protective_closure_priority` | priority of protective closure under threat, urgency, or stress mobilization; |
| `N_depth_allowed` | depth of recursive descent that is actually permissible; |
| `Trace_quality_required` | trace quality required for sufficient closure, transfer, recovery, and subsequent integration of the result. |

**Stress calibration of the M-contour (`M_stress`)** is a state variable of the M-contour that reflects the extent to which the current configuration of threat, uncertainty, urgency, bodily mobilization, and background unfinished cycles compresses the M-budget.

M\_stress ↑  
→ Time\_budget ↓↓  
→ Hold\_budget ↓  
→ Verify\_budget ↓  
→ Risk\_delay\_weight ↑  
→ Protective\_closure\_priority ↑  
→ N\_depth\_allowed ↓

In THM, stress affects the working horizon through the conditions under which the task is performed. Under severe stress, the ability to retain information in working memory and to exercise flexible control may decline. Both involve the prefrontal cortex (PFC). THM describes this as stress-related calibration of the M-contour: `M_stress` compresses the M-budget, especially the time available for the decision, retention, and verification. Complex strategies become less likely to pass selection because they require more time, retention, verification, and deep N-recursion than the current budget allows.

Studies of stress describe impairments in the retention of information in working memory, including impairments associated with changes in dorsolateral prefrontal cortex function. THM relates these findings to reductions in `Hold_budget`, `Verify_budget`, and the stability of switching. Research on the shift from goal-directed to habitual control under stress supports the hypothesis that compressed, familiar, and faster strategies are more likely to pass the stress filter. Research on anxiety, uncertainty, and unfinished goals informs the account of unfinished background cycles: a salient open cycle can continue to claim attention and control even while another task is in focus.

THM treats the M-contour as a functional relationship among several processes. The neurophysiological layer explains underlying constraints on PFC-dependent retention, control, flexibility, bodily mobilization, and interoceptive appraisal of the current state. At the functional and operational level, THM describes the same effect as a recalibration of `M_budget`: changes in available time, retention, verification, the risk of delay, and the likelihood that a deep strategy will pass selection.

Stress\_state ↑  
→ M\_stress ↑  
→ M\_budget recalibrates  
→ Deep\_strategy\_pass\_probability ↓  
→ Short / habitual / external / protective\_closure strategies pass more easily  
→ N\_depth\_actual ↓

If the cost of error or task salience is sufficiently high, the local task frame can partially compensate for stress-related budget compression and preserve a deeper strategy. The cost of such mobilization, however, increases: the human cognitive agent requires more external supports, recovery time, explicit traces, protection from switching, and subsequent verification.

**Figure THM-6.4 — M-budget and Stress Calibration of the M-contour.** The diagram shows how the task frame, H-operators, task versions, and stress-compressed M-budget jointly determine the actual depth of the solution and the quality of its trace.

```mermaid
flowchart TD
    A["Signal / change in conditions"] --> B["Task frame (TaskFrame)"]
    B --> C["Working-horizon operations: activation, assembly, transfer, and strategy verification (H-operators)"]

    C --> D["Task version A: deep strategy (TaskVersion A)"]
    C --> E["Task version B: compressed strategy (TaskVersion B)"]
    C --> F["Task version C: external or formal strategy (TaskVersion C)"]

    U["Environmental cognitive density, shocks, and uncertainty (CDI)"] --> V["High-salience<br/>unfinished cycles"]
    V --> W["Stress calibration of available resources (M_stress)"]
    W --> X["Available retention, verification, risk, and depth resources (M_budget)"]

    D --> Y["Evaluation of task versions through the salience-and-mobilization contour (M-contour)"]
    E --> Y
    F --> Y
    X --> Y

    Y --> G["Deep strategy<br/>passes the compressed budget less readily"]
    Y --> H["Fast / compressed / protective strategy<br/>passes more readily"]

    G --> I["Actual nesting depth decreases (N_depth_actual ↓)"]
    H --> J["Rapid action<br/>or partial closure"]

    I --> K["Actual trace quality decreases (Trace_quality_actual ↓)"]
    J --> K
    K --> L["Actual trace quality is below required quality (Trace_quality_actual < Trace_quality_required)"]
    L --> M["Systematization debt increases (SysDebt ↑)"]
    M --> N["Effective environmental cognitive density increases (CDI_effective ↑)"]
    N --> O["Available execution resources ↓"]
```

The possibility of revising a solution depends on the available execution budget. Detecting that the current method is insufficient does not yet ensure a transition to another strategy: this requires time, retention of context, verification of alternatives, and the ability to change the course of work. Under increasing pressure, the need for revision may grow while the resources required for it decline. The human cognitive agent continues using an accessible method even when recognizing its limitations. Information about their own state, fatigue, and possibilities for recovery enters the assessment of actual execution conditions; excluding it from the working model may lead to underestimating the cost of the selected strategy.

Assessment of strategy availability distinguishes actual execution constraints, the subjective estimate of required effort, and willingness to exert that effort. These characteristics may change together, but one is not established from another. Reduced independent work may be associated with resource constraints, a change in the expected cost of effort, or the choice of an available external method. A conclusion that ability has been lost requires a separate check of whether the corresponding operations have been preserved.

A participant's regulatory capacities form part of the conditions for selecting and executing a strategy. In the study by Morosanova and Kondratyuk, conscious self-regulation was associated with adaptation and well-being under different conditions. In the description of the M-budget, these relationships concern the organization of effort, retention of the adopted course of action, and its modification when difficulties arise. [Morosanova and Kondratyuk, 2026](https://msupsyj.ru/articles/article/13196/)


<a id="thm-section-8-1"></a>

##### THM, §8.1. Horizon of Thinking

###### 8.1. Horizon of Thinking

A **horizon of thinking** is a mode of cognitive work defined by the number, type, and stability of layers of abstraction that the cognitive agent can retain, recursively traverse, connect, and verify within the working model used to solve a task of a given complexity.

A **layer of abstraction** is a level of task representation at which the cognitive agent retains a particular type of objects and relations: immediate signals, semantic frames, causal chains, operational steps, system contours, temporal consequences, the positions of other actors, or the foundations of the selected model itself.

In this sense, a horizon is not simply “overall depth” or a “field of abstract thinking.” It specifies how many levels of the task actually participate in cognitive work as active working layers between which the cognitive agent can move, return, verify relations, and reconstruct the solution. Neurophysiologically, this means that the horizon depends not only on the concepts available but also on the nervous system’s capacity to maintain working coherence, inhibit competing signals, recover context after interruption, and retain the verification criterion.

A horizon of thinking differs from the required complexity of the task. Required complexity describes how many layers, relations, causal transitions, temporal steps, criteria, and checks the unit of intellectual work itself requires. The horizon of thinking describes which of those layers the cognitive agent can actually incorporate into the working model, retain in active traversal, and connect to a verification action.

The horizon also differs from externally supplied coherence. An external text, expert explanation, team support, or AI output may provide a preassembled structure. But a horizon is attributed not because that structure exists outside the cognitive agent, but because of the agent’s capacity to work with it: understand how the conclusion was produced, retain essential relations, verify assumptions, detect error, and transfer the model to a new context.

The horizon of thinking is therefore the space in which the other THM entities unfold. The cognitive agent acts within a horizon; the unit of intellectual work places demands on it; the working model occupies part of that space; retention resource and competence determine how many layers can be retained; the M-contour determines whether the work receives priority; and verification and transfer show whether the horizon was real rather than merely experienced as clarity.


<a id="thm-section-8-4"></a>

##### THM, §8.4. Working Model W(S,T,t)

###### 8.4. Working Model W(S,T,t)

*Notation — trace update (`Trace_update`).*

A **working model** `W(S,T,t)` is a temporarily stabilized reconstruction of a situation that cognitive agent `S` retains while working on unit of intellectual work `T` at a moment or over a period `t`.

The working model is not equivalent to all memory, all competence, or the entire external body of knowledge. It is what has actually been assembled and is available for the current cycle of understanding, choice, action, and verification.

At the same time, the working model is not a static snapshot. In human cognition, storage, retrieval, processing, and model updating are deeply coupled: each task-solving episode may change the future reconstruction of the same situation, domain, or task class. `W(S,T,t)` should therefore be read as a temporarily stabilized but potentially updateable neurocognitive configuration, not as an immutable archive applied to independent cases.

A working model may include:

- objects and participants in the situation;
- relations and dependencies;
- causal hypotheses;
- temporal structure;
- quality criteria;
- risks and cost of error;
- a model of the agent’s own state;
- a model of other participants’ positions;
- external artifacts on which the cognitive agent relies;
- degree of confidence and boundaries of knowledge.

The quality of a working model is assessed neither by the volume of text nor by subjective clarity, but by its ability to withstand verification, update in response to a new signal, generate adequate actions, and transfer beyond the original situation. This property is linked to `Trace_update` / `ΔW`: the outcome of an episode leaves a trace that can lower the future cost of reconstruction, refine the model, or, under false verification, stabilize an erroneous route.

The working model for the current task usually relies on traces of earlier task models. `W(S,T,t)` is therefore not only assembled in the current episode; it also activates the accessible part of the domain network: previously assembled relations, checks, errors, procedures, and conditions of applicability.


<a id="thm-section-8-6"></a>

##### THM, §8.6. Retention Resource U(S,t)

###### 8.6. Retention Resource U(S,t)

**Retention resource** `U(S,t)` is the cognitive agent’s capacity to keep in active work the elements, relations, criteria, intermediate states, and verification expectations required for the current unit of intellectual work.

Retention resource is neither general intelligence nor domain competence. It depends on the human cognitive agent’s state, fatigue, stress, sleep, overload, number of open contours, external environment, quality of task representation, and current M-contour. Neurophysiologically, retention should be read as active maintenance of working coherence rather than passive storage: it requires attention, working memory, arousal regulation, inhibition of competing signals, and recovery after interruption.

Retention resource is expressed in the capacity to:

- not lose the object of work;
- retain several related elements;
- return after interruption;
- preserve quality criteria;
- retain a causal chain;
- detect a contradiction between the model and a new signal;
- avoid replacing verification with a coherent explanation.

In THM, retention resource is one foundation of the working horizon, but it is not sufficient by itself. Performing the work also requires competence, mobilization, external support, and a verification structure.


<a id="thm-section-8-7"></a>

##### THM, §8.7. Competence Cptn(S,D,t)

###### 8.7. Competence Cptn(S,D,t)

**Competence** `Cptn(S,D,t)` is the domain-specific organization of knowledge, distinctions, schemas, skills, criteria, and experience that reduces the cost of reconstruction and increases verification quality in a particular domain `D` at a moment or over a period `t`. In neurocognitive terms, competence changes not only the amount of information available but also how it is activated: salient features are recognized faster, some relations are assembled as stable schemas, and less working-memory resource is spent on the initial assembly of material.

Competence matters because the same required order of complexity may be practically inaccessible to a novice and workable for a specialist. A specialist does not retain every detail in “raw” form. They rely on schemas, chunks, frames, typical risks, criteria, and prior errors. Part of the complexity is therefore already packaged.

Competence reduces:

- cost of initial entry;
- cost of recognizing a salient signal;
- cost of causal reconstruction;
- cost of verification;
- cost of transfer;
- risk of false confidence based on superficial similarity.

But competence can distort reconstruction when the human cognitive agent transfers an old schema into a new context without verification. In THM, competence is therefore not merely a stock of knowledge but the capacity to use domain schemas together with updating and verification. The working domain index and mode of cognitive operation later develop how this capacity is realized in specific material and where the risk of false attribution arises.

Competence in a domain is expressed not only in the quantity of knowledge but also in the density of the task-model network: the human cognitive agent recognizes relevant relations faster, selects verification operations, retains constraints, and transfers a solution to adjacent cases.


<a id="thm-section-8-9"></a>

##### THM, §8.9. Horizon Cost as Cost_profile(S,T,t | H_req(T))

###### 8.9. Horizon Cost as Cost_profile(S,T,t | H_req(T))

Horizon cost is described through a **cost profile**, because different tasks load different parts of the internal and external contour.

`Cost_profile(S,T,t | H_req(T))` may include:

**Table THM-8.1 — Components of the Horizon Cost Profile.**

| Component | Meaning |
| --- | --- |
| `Cost_enter` | cost of initial entry into the task and recovery of its frame |
| `Cost_hold` | cost of retaining elements, relations, criteria, and intermediate states |
| `Cost_switch` | cost of switching between tasks and returning |
| `Cost_verify` | cost of verifying the model, seeking feedback, and detecting errors |
| `Cost_update` | cost of updating the model after a new signal |
| `Cost_transfer` | cost of transferring the conclusion to another context |
| `Cost_social` | social cost of error, coordination, conflict, public evaluation, or responsibility |

Horizon cost helps explain why more important work may lose to simpler work. High-horizon work often has a high cost of entry and return; low-horizon work closes the contour more quickly and gains priority more easily. Managing intellectual work therefore requires not only “setting the right priorities” but also reducing the cost of entry, retention, verification, and return.


<a id="thm-section-8-10"></a>

##### THM, §8.10. External Support X

###### 8.10. External Support X

*Notation — net support effect (`Support_net(S,T,X)`).*

An **external support `X`** is any external element that participates in assembling, retaining, verifying, or transferring a working model: a note, schema, checklist, interface, document, mentor, team, expert, organizational memory, AI, or another tool.

At the level of basic entities, `X` records the fact of external participation in intellectual work. A support may reduce the cost of reconstruction and retention, increase model stability, assist verification, preserve traces of a decision, and provide access to missing expertise. But an external support does not automatically become the cognitive agent’s own working horizon. The detailed modes of external cognitive mediation, borrowed horizon, IIS contour, false clarity, and the conditions under which an external support can be credited are considered in Part II.

The net effect of a support is determined not only by its usefulness but also by the full cost of using that support in a particular task. An external support should therefore be evaluated by distinguishing the effective gain from the support (`Support_gain_eff`), the cost of using it (`T_use`), and the net support effect (`Support_net`):

Support\_net = Support\_gain\_eff - T\_use

`Support_gain_eff` is the part of the gain from an external support that helps the agent carry out the work under the given conditions, for example by retaining context, checking a conclusion, or transferring a method of solution. `T_use` is the full cost of using the support. One component is the reassembly tax (`T_adapt_pattern`) incurred in adapting the external form to the agent’s leading H-pattern.

The same support can perform different functions:

**Table THM-8.4 — Functions of External Support X.**

| Function of `X` | What changes | Limitation / additional cost |
| --- | --- | --- |
| Memory | the cost of context recovery decreases | the human cognitive agent may not retain the model without the record; part of the gain is spent reconnecting the record to the working H-pattern |
| Schema | the cost of structure decreases | the schema may substitute for understanding; adaptation to the human cognitive agent’s mode of reconstruction is required |
| Checklist | operational stability increases | verification may become formal; a checklist item must be translated into the working model of action |
| Expert | access to a more complex model becomes available | the human cognitive agent may mistake expert coherence for their own; the cost of translating the expert frame into their own H-pattern increases |
| Team | retention is distributed | responsibility and contribution traceability become diffuse; the cost of aligning different reconstructive profiles increases |
| AI | generation of alternatives and relations accelerates | false clarity may arise without internal assembly; the cost of verification and adaptation to one’s own reconstruction increases |

The central THM principle is that an external support is credited not because it is present, but according to which element of working sufficiency it changes—retention, cost, verification, transfer, stability, or reconstruction quality. The net effect compares the effective gain with the full cost of use (`T_use`), including adaptation to the human cognitive agent's dominant reconstruction pattern (`T_adapt_pattern`). Current usefulness and the developmental effect across a series of tasks are assessed separately.


<a id="thm-section-8-14"></a>

##### THM, §8.14. Task Version, Solution Strategy, and Actual Depth

###### 8.14. Task Version, Solution Strategy, and Actual Depth

To describe the actual execution of intellectual work, THM must distinguish the task, the strategy used to traverse the task, and the depth that was actually permitted in the current cycle. The same task can be addressed through different versions: deep domain reconstruction, a ready-made procedure, an external instruction, a suggestion from AI, formal closure, or a causal search for relations. These versions differ in the cost of entry, retention, verification, switching, and subsequent recovery.

**Task version (`TaskVersion`)** is the unit entering the M-contour: the task frame, the solution strategy, and the parameters used to evaluate that strategy.

**Solution strategy (`Strategy`)** is an algorithm, heuristic protocol, trace of a solved case, domain route, external procedure, or causal assembly that specifies how the task is traversed with an assumed depth of N-recursion.

**Allowed depth (`N_depth_allowed`)** is the depth of recursive descent permitted by the current M-budget for the given task version.

**Actual depth (`N_depth_actual`)** is the depth to which the task was actually developed in execution. It may be lower than the cognitive agent's potentially available horizon if the M-budget is compressed by competing cycles, stress calibration, urgency, switching cost, or insufficient external supports.

**Required trace quality (`Trace_quality_required`)** is the minimum quality of result fixation sufficient for recovery, communication to others, verification, and integration of experience.

**Actual trace quality (`Trace_quality_actual`)** is the quality of the trace actually left after execution of the strategy. If `Trace_quality_actual < Trace_quality_required`, a weak-trace risk arises: the result may be closed through action but remain difficult to recover, difficult to transmit, and may increase the cost of future reconstruction.

Trace\_quality\_actual \< Trace\_quality\_required  
→ weak trace  
→ future reconstruction cost ↑  
→ SysDebt risk ↑

These entities do not replace the working horizon. They clarify why a working horizon appears not only as the capacity to retain complexity but also as the capacity to carry the selected strategy through a real budget of time, retention, verification, and trace quality.


<a id="thm-section-9-12"></a>

##### THM, §9.12. Principle of Foundational Horizon Assembly

###### 9.12. Principle of Foundational Horizon Assembly

The neurophysiological meaning of the principle of foundational assembly is that the next horizon cannot be sustained stably by one-time mobilization alone. Lower-level operations must become sufficiently low-cost; otherwise, resource is consumed by maintaining the foundation and the higher-order assembly disintegrates.

Each subsequent domain horizon becomes stably workable only on the foundation of a sufficiently assembled preceding domain horizon and the basic H0 foundation.

For H0, this means formation of the basic object-logical and linguistic foundation: scene, object, action, property, relation, simple causality, sequence, and sign. These components do not form a strict linear ladder. They develop simultaneously: in breadth through experience and in depth through increasingly complex relations.

Pedagogically, it is important to form the mechanism for further building out a component, after which a child can expand an already mastered layer independently within their current readiness. For H1, this means entering a domain on the basis of H0: the human cognitive agent must learn to distinguish domain objects, operations, terms, and immediate criteria.

If the lower layer has not been assembled, a higher layer can appear only as a supported or borrowed episode. Such an episode may be useful for development, but it should not automatically be counted as the human cognitive agent's own working horizon.


<a id="thm-section-9-17"></a>

##### THM, §9.17. Potentially Available Horizon and Actual Strategy Depth

###### 9.17. Potentially Available Horizon and Actual Strategy Depth

THM distinguishes a potentially available horizon, a working horizon, and the actual depth of strategy. A cognitive agent may have access to a higher horizon in a given domain, while a particular cycle is executed at a lower N-depth if the current M-budget does not permit prolonged reconstruction, verification, and retention.

A decrease in actual `N_depth_actual` should therefore not automatically be read as a decrease in the cognitive agent's overall capacity. It may reflect the execution mode: a compressed deadline, competition among cycles, stress calibration of the M-contour, an external formal frame, low-quality supports, or a high cost of delay.

H\_avail high + M\_budget compressed  
→ N\_depth\_allowed ↓  
→ N\_depth\_actual \< N\_depth\_potential

This distinction is especially important for describing the stress mode. Stress does not eliminate the higher horizon as a capacity. It can temporarily make a deep strategy impassable: the strategy no longer fits within the current budget of time, retention, and verification. As a result, the human cognitive agent acts through a shorter, habitual, externally specified, or protective strategy. This may be adaptive under immediate threat, but when repeated it produces weak traces and increases future reconstruction cost.


<a id="thm-section-10"></a>

##### THM, §10. Horizon Modes: Required, Available, Working, Peak, and Regressive

###### 10. Horizon Modes: Required, Available, Working, Peak, and Regressive

After introducing H1–H5 and H5+ as a space of working-model complexity, it is necessary to separate the **task level** from the **cognitive agent's actual mode of work**. The same unit of intellectual work may require one horizon, be potentially available to the cognitive agent at another, actually be performed at a third, and shift into a regressive mode under overload.

From a neurophysiological perspective, this distinction means that a horizon of thinking is not a fixed characteristic of a person. It manifests as a mode of coordinating attention, working memory, executive control, M-mobilization, inhibition of competing signals, reconstructive memory, predictive verification, and context recovery. THM therefore distinguishes several horizon statuses relative to a specific task and a specific state of the human cognitive agent:

H\_req(T)        — required horizon of the task / task/activity contour;  
H\_avail(S,D,t) — available horizon of the cognitive agent in the domain and state;  
H\_work(S,T,t)  — working horizon actually retained;  
H\_peak(S,T,t)  — peak horizon under mobilization and support;  
H\_reg(S,T,t)   — regressive horizon under overload or breakdown of supports.

These statuses cannot be reduced to one another. The required horizon describes the complexity of the work. The available horizon describes the cognitive agent's potential capacity to enter the corresponding mode under favorable conditions. The working horizon describes actual retention of the model in the real task. The peak horizon describes a temporary move above the usual mode. The regressive horizon describes compression of the horizon under load, threat, fatigue, or breakdown of supports.

**Figure THM-10.1 — Horizon Modes and Their Relations.** The diagram distinguishes the required, available, working, peak, and regressive horizons as modes of the working situation.

```mermaid
flowchart TD
    T["Unit of intellectual work (T)"] --> REQ["Required horizon of the task (H_req(T))"]
    S["Cognitive agent S<br/>domain · state · resource"] --> AV["Available horizon of the cognitive agent in the domain (H_avail(S,D,t))"]
    AV --> WORK["Working horizon actually retained (H_work(S,T,t))"]
    AV --> PEAK["Peak available horizon of thinking (H_peak(S,T,t))"]
    WORK --> REG["Regressive horizon under load (H_reg(S,T,t))"]
    X["External supports: artifacts, people, artificial intelligence, and environment (X / AI)"] --> AV
    X --> WORK
    X --> PEAK
    X --> REG
    M["Effective mobilizational salience, priority, and mobilization (M_eff(S,T))"] --> WORK
    M --> PEAK
    REQ --> GAP{"Gap between required and working horizons (H_req / H_work)"}
    WORK --> GAP
    GAP --> Q["quality of performance<br/>verification · transfer · error risk"]
```

The point of the diagram is that THM does not ask, “what horizon does a person have in general?” The model asks which horizon is required for the work, which horizon is available to the cognitive agent, which horizon is actually retained, where the peak zone lies, and to which mode the horizon contracts when the supporting conditions break down.


<a id="thm-section-10-1"></a>

##### THM, §10.1. Why a Single “Horizon” Is Not Enough

###### 10.1. Why a Single “Horizon” Is Not Enough

A statement such as “the human cognitive agent works at H3” or “has H4” creates false precision. In real intellectual work, the horizon depends on the task, domain, state of the nervous system, level of fatigue, M-contour, cost of error, quality of external supports, social situation, and the possibility of verification.

The same human cognitive agent may work stably at H3 in a familiar domain, briefly reach H4 under strong structure and support, regress to H2 under threat or time pressure, use H5-like language without retaining H5 coherence, and competently perform H1/H2 operations when they are embedded in a higher-order contour of responsibility.

THM therefore describes not a permanent number assigned to the human cognitive agent, but a **performance configuration**. Within this configuration, it is important to distinguish:

the required horizon belongs to the task;  
the available horizon belongs to the cognitive agent's potential capacity;  
the working horizon belongs to actual retention of the model;  
the peak horizon belongs to a temporary move above the usual mode;  
the regressive horizon belongs to compression of the model under load.

This distinction protects the model from several errors. The first is mistaking task complexity for cognitive quality. The second is mistaking potential capacity for working mastery. The third is mistaking an external result for an internal horizon. The fourth is failing to notice regression: the human cognitive agent may retain the language of a complex task while no longer actually retaining causal chains, criteria, feedback loops, and alternatives.


<a id="thm-section-10-4"></a>

##### THM, §10.4. Working Horizon `H_work(S,T,t)`

###### 10.4. Working Horizon `H_work(S,T,t)`

The **working horizon** is the horizon that the cognitive agent actually retains while performing a specific unit of intellectual work `T` at a moment or over a period `t`.

The working horizon is the central operational object of THM. It shows the level at which the working model is actually assembled and verified, rather than the level that is claimed, required, or externally supported.

The working horizon must satisfy several conditions:

1. **Retention.** The cognitive agent keeps the active layers of the model available long enough to work with them rather than merely name them.
2. **Binding.** The cognitive agent retains relations among elements, causes, conditions, criteria, and consequences.
3. **Verification.** The cognitive agent can perform verification actions, detect error, and update the model.
4. **Return.** After switching, the cognitive agent can return to the task without complete loss of structure.
5. **Transfer.** The cognitive agent can apply the model at least in a nearby changed situation.
6. **Differentiation of external contribution.** The cognitive agent understands which part of the coherence was assembled internally and which part was supplied by an external support.

From a neurophysiological perspective, the working horizon is an active configuration: attention retains the relevant field, working memory maintains current relations, executive control inhibits competing claims, the M-contour preserves task salience, and verification mechanisms compare the model with error signals and feedback.

Formally, the working horizon can be read as the result of an interaction:

H\_work(S,T,t) = f(  
H\_req(T),  
H\_avail(S,D,t),  
U(S,t),  
Cptn(S,D,t),  
M\_eff(S,T),  
Cost\_profile(S,T,t \| H\_req(T)),  
Env(S,T,t),  
X\_mod(S,T,t),  
Verify(T),  
Transfer(T)  
)

This expression is not a validated measurement formula. It is an operational map: the working horizon emerges not from a single factor but from a configuration of complexity, resource, competence, M-mobilization, cost, external supports, and verification.

The process dynamics of retaining a working horizon—entries into the task, cognitive cycles, competition among cycles, returns, and background leakage—are considered in detail in Part III. Here it is sufficient to establish that a working horizon does not exist without active maintenance over time.


<a id="thm-section-11"></a>

##### THM, §11. Formalized Core of THM

###### 11. Formalized Core of THM

The formalized core of THM is not intended to reduce cognition to a simple numerical formula. Its purpose is different: to provide a compact operational language that links the entities already introduced into a testable working scheme.

The formalized core also establishes the neurophysiological layer of the model as the foundation that sets the fundamental rules governing the logic of the overall model. THM variables denote not abstract mental quantities but functional constraints of neurocognitive organization: selection and maintenance of attention, working memory, executive control, M-mobilization, inhibition of competing signals, reconstructive memory, predictive verification, fatigue, and the cost of context recovery. The formalization does not reduce these mechanisms to localized brain centers; rather, it shows which functional conditions must be assembled for a horizon of thinking to become a working mode.

By this point in Part I, the following have already been introduced:

unit of intellectual work T;  
cognitive agent S;  
working model W(S,T,t);  
required complexity C\_req(T);  
M-contour, M\_eff(S,T), M\_budget(S,T,t), M\_stress(S,t);  
environment Env(S,T,t);  
neurophysiological organization of cognition;  
horizons H1–H5/H5+;  
modes H\_req, H\_avail, H\_work, H\_peak, H\_reg;  
horizon cost and Cost\_profile;  
external support X;  
verification action and transfer.

The formalized core brings these entities into a single framework. It answers the central applied question:

> Under what conditions can a cognitive agent not merely reach the required horizon, but retain it as a working mode, perform the task, verify the result, and transfer it into subsequent action?


<a id="thm-section-11-1"></a>

##### THM, §11.1. Status of the Formalization

###### 11.1. Status of the Formalization

The formulas in THM should be read as **operational expressions**. They help preserve relations among entities but do not constitute a ready-made measurement system.

This implies several limitations.

First, THM variables do not assume that a cognitive agent's “retention resource,” “M-mobilization,” or “horizon cost” can simply be measured on a single universal scale. In actual work, they appear through proxies: time required to enter a task, quality of criterion retention, frequency of context loss, need for external supports, quality of verification, transfer errors, fatigue, collapse into a lower mode, and the cost of recovering the working model after a disruption.

Second, multiplication signs in the formulas should not be read as a strict mathematical model. They express a **limiting condition**: failure to meet one condition can disrupt task performance even when the other contours are strong. High competence does not rescue a task when retention has broken down; high salience does not produce high-quality thinking without resources and supports; a good environment does not compensate for the absence of basic domain competence.

Third, the formalized core does not assign a permanent “level” to a person. It describes the current neurocognitive and functional configuration:

cognitive agent S  
in domain D  
in state t  
while working with unit of intellectual work T  
in a particular environment Env  
with particular external supports X.

The same cognitive agent may therefore retain different working horizons across domains, states, environments, and task types. This is consistent with the basic neurophysiological perspective of THM: the working horizon depends not only on task content but also on how well the nervous system can currently maintain the required coherence, inhibit competing claims, check for error, and restore context after interruption.


<a id="thm-section-11-5"></a>

##### THM, §11.5. Effective Working Capacity `R_eff`

###### 11.5. Effective Working Capacity `R_eff`

*Notation — net support effect (`Support_net(S,T,X)`); external support (`X`).*

Effective working capacity shows what is actually available to the cognitive agent in a particular configuration of environment and external supports.

Working expression:

R\_eff(S,D,T,t) = R\_base(S,D,T,t) × Env(S,T,t) × X\_mod(S,T,t)

Where:

- `Env(S,T,t)` — environmental configuration: noise, time, interruptions, safety, clarity of criteria, quality of feedback, and organizational pressure;
- `X_mod(S,T,t)` — external-support modifier: it represents the net contribution of external memory, a diagram, tool, mentor, expert, team, AI, or another external contour that affects the costs of entry, retention, verification, and transfer after the added adaptation cost has been taken into account.

`X_mod` is not simply a positive multiplier. It depends on the net effect of the support:

Support\_net = Support\_gain\_eff - T\_use

If `Support_net > 0`, the support reduces cost and may increase `R_eff`. If `Support_net ≈ 0`, the support mainly redistributes the form of work without a noticeable gain. If `Support_net < 0`, the support creates additional load: the cognitive agent expends resources entering the support, interacting with it, verifying its output, recovering from errors, overcoming false clarity, and translating the external form into their own working H-pattern.

`X_mod` can operate in three different modes.

**Table THM-11.2 — Modes of External Support in the Formalized Core.**

| External-support mode | What happens | Effect on `R_eff` | Condition for counting it |
|---|---|---|---|
| Supportive external-support mode | the support reduces the cost of reconstruction, retention, and verification | increases actual working capacity | `Support_net > 0`, while verification and transfer are preserved |
| Compensatory external-support mode | the support closes a deficit of the cognitive agent in a specific operation | allows the task to be performed but does not always expand the agent's own `H_work` | the contribution of the support is separated from the agent's own retention |
| Distorting external-support mode | the support creates an appearance of structure without verification and transfer | increases externally supplied coherence but not the working horizon | `Support_gain_eff` does not compensate for `T_use`, or the support creates false clarity |

`R_eff` therefore cannot be read separately from `Verify(T)`, `Transfer(T)`, and `Support_net`. If an external support produced a coherent text, map, or solution but the cognitive agent cannot verify the steps, recover the grounds, and transfer the result, this does not count as a stable working horizon. If the form of the support requires excessive adaptation to the dominant reconstruction pattern, the net effect may be zero or negative even when the artifact appears useful externally.


<a id="thm-section-11-7"></a>

##### THM, §11.7. Condition of Working Sufficiency

###### 11.7. Condition of Working Sufficiency

*Notation — working horizon (`H_work(S,T,t)`).*

The minimal condition of working sufficiency can be written as follows:

R\_eff(S,D,T,t) ≥ Cost\_profile(S,T,t \| H\_req(T))

For THM, however, this is not sufficient. Comparing resource and cost shows only that the task can be retained and brought to an outcome. A working horizon counts only where verification and transfer are present.

Full operational expression:

H\_work(S,T,t) covers H\_req(T)  
if:  
R\_eff(S,D,T,t) ≥ Cost\_profile(S,T,t \| H\_req(T))  
and Verify(T) passes  
and Transfer(T) is possible at least minimally

This means that:

1. the cognitive agent retains the layers needed at the required horizon;
2. the model does not disintegrate under verification;
3. the result can be applied, explained, or recovered outside the original cue;
4. externally supplied coherence does not replace the agent's own working model.

If the first condition is met but `Verify(T)` fails, there is coherence without verification. If `Verify(T)` passes only within a narrow context but `Transfer(T)` is impossible, there is a local solution without a stable horizon. If the result depends entirely on an external support but the cognitive agent cannot recover its grounds, this is not the agent's own `H_work` but externally supported performance.


<a id="thm-section-11-10"></a>

##### THM, §11.10. External Supports in the Formalized Core

###### 11.10. External Supports in the Formalized Core

*Notation — reassembly tax (`T_adapt_pattern`).*

An external support `X(S,T,t)` can affect the formalized core through several pathways.

It can reduce `Cost_enter` by helping the cognitive agent enter the context more quickly. It can reduce `Cost_reconstruct` by preserving relations, history, source data, and the grounds for a decision. It can reduce `Cost_hold` by externalizing some layers into a diagram, table, map, checklist, or model. It can reduce `Cost_verify` by providing tests, criteria, control questions, or external review. It can reduce `Cost_transfer` by packaging the result into a transferable artifact.

At the same time, an external support can increase `T_use`, including through `T_adapt_pattern`—the cost of adaptation to the dominant reconstruction pattern. This occurs when the form of the support does not match the mode of assembly through which the cognitive agent can stably retain and verify the working model. For example, a formal table may be useful for object-logical reconstruction but require additional translation for imagery-affective or social-normative assembly; an interaction scenario may support social-normative reconstruction while leaving object-logical grounds unverified.

The formalized core therefore evaluates not only the presence of a support but also its net effect:

Support\_net = Support\_gain\_eff - T\_use

External supports can also create distortions. They may provide overly smooth coherence in which the cognitive agent does not see missing elements. They may replace verification with confident text. They may provide a model without grounds. They may create dependence in which the result can be reproduced only in the presence of the support and does not transfer to a new situation.

The THM rule is:

An external support counts as strengthening the working horizon  
only when its net effect is positive,  
it improves retention, verification, or transfer,  
and it does not reduce to externally supplied coherence of the result.

This rule is central to Part II, which separately examines non-agentic supports, human co-processors, AI, the borrowed horizon, the reconstructive specificity of supports, and the conditions under which external assistance counts. The risk of false clarity and the false horizon is developed further in Part II, Section 20.


<a id="thm-part-ii"></a>

##### THM, Part II. External Cognitive Mediation

###### PART II. EXTERNAL COGNITIVE MEDIATION


<a id="thm-section-15-4"></a>

##### THM, §15.4. Workflows, States, and Context Handoff

###### 15.4. Workflows, States, and Context Handoff

*Notation — substantive verification (`Verify(T)`), execution budget (`M_budget(S,T,t)`), full cost of using a support (`T_use(S,T,X)`), and net support effect (`Support_net(S,T,X)`); external support (`X`).*

A workflow is an external route through task states. It shows where the task currently is, what has already happened, which transition is possible next, and which conditions are required to move forward.

Three elements are important in a workflow.

**States.** A task may be new, under clarification, in progress, under review, blocked, awaiting an external response, ready for handoff, or closed. A state reduces orientation cost: the human cognitive agent does not have to reconstruct the entire task path each time.

**Transitions.** Conditions should exist between states. If a task can be moved to "done" without verification, the workflow accelerates closure but does not guarantee a result. If a transition requires grounds, a trace, and a criterion, the workflow supports `Verify(T)`.

**Context handoff.** Many tasks move among people, tools, documents, and temporal episodes. During a handoff, the goal, grounds for decisions, attempted approaches, constraints, risks, and open questions may be lost. A workflow supports handoff when it preserves an external model-recovery package: current state, source, version, reasons for previous transitions, next step, and verification criteria.

Such a package reduces the `T_use` of re-entry and preserves more `M_budget` for continuing the task itself. A status without grounds simplifies administrative orientation but does not restore the working model.

A workflow helps preserve and restore the task model through:

- visibility of the current state;
- recording the next action;
- identifying blockers;
- explicit distinction among "waiting," "under review," and "ready";
- preserving the reason for a transition;
- linking the result to the initial task framing;
- recording open questions.

A workflow can, however, become a source of illusory manageability. If statuses exist separately from the actual model, the system gets a tidy board without understanding the real state of work. The task has an orderly trajectory, but the human cognitive agent cannot recover what was decided or why.

Figure THM-15.2 — Workflow as a route through clarification, execution, verification, and handoff.

```mermaid
flowchart LR
    A["Task input"] --> B["Clarify the working model"]
    B --> C{"Are the criteria and available resource sufficient? (M_budget)"}
    C -->|"no"| B
    C -->|"yes"| D["Execution"]
    D --> E["Decision checkpoint: verification, grounds, and risks (Verify)"]
    E --> F{"Is the result sufficient?"}
    F -->|"repeat"| D
    F -->|"refine model"| B
    F -->|"ready"| G["Context handoff between participants"]
    G --> H["Decision trace:<br/>grounds · version · risk · next step"]
```

In THM, a workflow supports the task when it makes task state and grounds recoverable, reduces the `T_use` of re-entry and handoff, preserves `M_budget`, and produces a positive `Support_net`. Moving cards between columns may reduce administrative anxiety, but it does not confirm recoverability of the working model, quality of verification, or actual strategy depth.


<a id="thm-section-16-5"></a>

##### THM, §16.5. Team and the Distribution of Cognitive Labor

###### 16.5. Team and the Distribution of Cognitive Labor

*Notation — time budget (`Time_budget`), holding budget (`Hold_budget`), verification budget (`Verify_budget`), switching budget (`Switch_budget`), working horizon (`H_work(S,T,t)`), and actual nesting depth (`N_depth_actual(S,T,t)`).*

A team is a social support in which the working model is distributed across several participants. One participant may retain technical constraints, another the user situation, a third legal risks, a fourth the economic model, and a fifth the history of decisions. The combined result may be more complex than the model retained by any single participant.

A team can assemble a result more complex than any individual participant's model when the distributed parts are connected by a shared integration contour: visible dependencies, common criteria, procedures for detecting contradictions, decision ownership, and a shared trace. Division of labor frees individual `Hold_budget`, while coordination, model translation, and context handoff consume `Time_budget`, `Switch_budget`, and `Verify_budget`. When integration costs are high, the full `T_use` absorbs the gains from distribution and teamwork turns into distributed fragmentation.

In THM, team co-processing operates through several mechanisms:

1. **Load distribution.** Participants carry different parts of the model and reduce the cost of individual retention.
2. **Cross-verification.** One participant notices another participant's blind spot.
3. **Assembly of a multilevel model.** The team connects domain, technical, social, economic, and temporal constraints.
4. **Stabilization of decision memory.** The history of discussions, decisions, and reasons can become part of organizational memory.
5. **Retention of alternatives.** Different positions help prevent the task from collapsing into a single premature interpretation.

The primary risk of a team is loss of the integration contour in which parts of the model are connected, verified, and turned into a shared decision. It is possible that no single participant retains every domain detail, but dependencies, contradictions, boundaries of applicability, open questions, and responsibility must remain accessible to the shared assembly. Such a contour may include a responsible human cognitive agent, a shared artifact, a decision map, periodic reassembly, and explicit context-handoff routes. Effective group capacity is constrained by bottlenecks in integration, verification, and handoff; the collective result does not establish the individual `H_work` or `N_depth_actual` of each participant.


<a id="thm-section-19-7"></a>

##### THM, §19.7. Near and Far Domain Transfer

###### 19.7. Near and Far Domain Transfer

*Notation — task frame (`TaskFrame`), execution strategy (`Strategy_i`), execution budget (`M_budget(S,T,t)`), verification budget (`Verify_budget`), and full cost of using a support (`T_use(S,T,X)`); external support (`X`).*

The transitional domain horizon depends on the structural proximity of domains.

**Near transfer** relies on substantial overlap in `TaskFrame`, strategy operators, causal dependencies, constraints, and verification criteria. **Far transfer** requires reassembly of a larger share of these components. Surface similarity of objects or language does not confirm structural proximity and can create a superficial analogy.

As structural distance increases, `T_use`, the amount of missing domain graph, requirements on `Verify_budget`, and the probability of selecting `Strategy_i` based on surface similarity all increase. Workable far transfer requires explicit comparison of corresponding and non-corresponding elements: which relations are preserved, which change meaning, and which exceptions break the analogy. When `M_budget` is insufficient, transfer more often ends in rapid confirmation of similarity rather than verification of the grounds.


<a id="thm-section-21-2"></a>

##### THM, §21.2. Basic Modes of External Mediation

###### 21.2. Basic Modes of External Mediation

Part II uses the following modes of external mediation.

**Table THM-21.1 — Basic modes of external mediation and boundaries of capacity attribution.**

| Mode | Distribution of model and control | What is credited to the human cognitive agent | Working conditions | Primary risk |
|---|---|---|---|---|
| Signal / access | the external contour provides data or an event; interpretation and strategy remain with the agent | search, selection, and interpretation of the signal | source, completeness, and boundaries of the signal are distinguishable | availability is mistaken for knowledge |
| Support | the critical task version (`TaskVersion_i`) and execution strategy (`Strategy_i`) remain with the agent; part of retention, sequencing, or verification is externalized | the agent's own model and depth actually retained | positive net support effect (`Support_net`), sufficient execution budget (`M_budget`), and retained control of the next step | the support imperceptibly becomes the carrier of the critical model |
| Co-processing | the model and verification are distributed between the agent and the external contour | the part of the model independently retained and verifiable by the agent | visible integration contour, provenance of contributions, shared substantive verification (`Verify(T)`), and responsibility | quality of the joint result is attributed to every participant |
| Learning mode | the external model is progressively reconstructed and transferred by the agent | confirmed trace update (`Trace_update`), transfer (`Transfer(T)`), and growth of independent capacity | a series of modified tasks, substantive verification, and reduction of the required external model | repetition of the external route is mistaken for learning |
| Managed delegation | the model for a bounded operation remains with the external executor; the agent retains the frame, acceptance criteria, risk, and stopping authority | task formulation, control, and decision within the boundaries actually retained | explicit criteria, sufficiency check, escalation, responsibility, and context handoff | responsibility is retained without a sufficient control model |
| Workable borrowed horizon | the critical higher-complexity model remains in the external contour and is used transparently | capacity to localize, verify, and correctly apply the external model | external status, domain boundaries, trace, and responsibility are explicit | externally borrowed coherence is experienced as the agent's own horizon |
| Cognitive substitution | the critical frame or strategy is assembled by the external contour and is not reconstructed by the agent | only the criteria, verification, and decision actually retained | the mode is explicitly marked; risk matches available verification; the agent's own horizon is not inflated | formal participation or acceptance of the result is presented as the agent's own solution |
| False horizon — diagnostic failure | an external, partial, or simplified model is systematically attributed to the agent | the agent's own capacity is not confirmed | the mode, verification, and reinforcement system must be reassembled | persistent inflation of the working horizon (`H_work`), actual nesting depth (`N_depth_actual`), and domain competence (`Cptn`) |

This map classifies the actual work configuration, not the object or profession of the external carrier. A single contour can change modes within one task. A false horizon is a diagnostic attribution failure and is not assigned as a working mode.

A learning mode is confirmed by a change in subsequent independent work, not by the intention to use the external contour for learning. The human cognitive agent reconstructs the grounds, performs substantive verification (`Verify(T)`), transfers the method to a modified task, and gradually requires a smaller amount of the critical external model. If the external contribution improves only the current result, the mode remains support, co-processing, delegation, or workable borrowing depending on the actual distribution of the model.


<a id="thm-section-25"></a>

##### THM, §25. Basic Cognitive Cycle

###### 25. Basic Cognitive Cycle

A **cognitive cycle** is a bounded move of cognitive work that begins with activation of a signal or task state and ends with a change in the state available to the system: an update of the working model, opening of a subtask, recording of a trace, suspension, completion, or handoff. The task content may remain incomplete; what is complete is the current move and its transition into the next state.

A cycle is not equivalent to a single internal operation or a single external action. Comparison, recording, a request, or verification becomes part of a cycle only in relation to the current working model, the expected change, and feedback. One cycle may include several operations, while one complex operation may open a child cognitive cycle.

At the neurocognitive level, a cycle includes selection of a salient signal, maintenance of relevant activation, action selection, discrepancy monitoring, and updating of the available model. At the operational level, it is described through the task version, selected strategy, expenditure of the execution budget, operation, verification result, trace state, and next step. The formal scheme does not replace the neurocognitive mechanism; it makes its function distinguishable within the task flow.

The **M-contour** prioritizes available task versions and strategies within a limited execution budget (`M_budget`). Priority is influenced by salience, risk, urgency, cost of interruption, expected cost, and the stress configuration. A cycle may therefore gain focus, remain in the background, be embedded in a larger cascade, be suspended, or be displaced by a competing signal. The full mechanics of competition and capture are examined in Section 27.

**Figure THM-25.1 — Basic Cognitive Cycle and Possible Outcomes of the Current Move.**

```mermaid id="cgflow25a"
flowchart LR
    A["External or internal signal"] --> B["Linking to the current task"]
    B --> C["Prioritization in the M-contour"]
    C --> D["Current working model"]
    D --> E["Operation or action"]
    E --> F["Feedback"]
    F --> G["Verification and model update"]

    G --> H{"Outcome of the current move"}
    H -->|"continue"| I["Next cycle of the same task"]
    H -->|"open subtask"| J["Child cognitive cycle"]
    H -->|"suspend"| K["Trace for recovery"]
    H -->|"hand off"| L["Handoff"]
    H -->|"complete"| M["Closure of the current task"]
```

**Table THM-25.1 — Components of the Basic Cognitive Cycle.**

| Component | Function in the cycle | Minimum result |
|---|---|---|
| Signal | introduces a change potentially related to the current or a new task | material for prioritization |
| Linking to the task | determines which task version the signal belongs to | an activated or new cognitive task |
| M-contour | selects priority and an admissible strategy within the execution budget | focus, background status, suspension, or non-initiation |
| Working model | retains the goal, constraints, data, criteria, and open questions | a state sufficient for the next operation |
| Operation or action | changes the model or the environment | an observable or internal change |
| Feedback | compares the expected and obtained states | confirmation, error, exception, or new uncertainty |
| Verification and update | changes the model and task status | refinement, opening of a subtask, stopping, or completion |
| Trace and transition | preserves continuity between cycles or participants | next step, unresolved remainder, return conditions, or handoff |

The **working model** is a temporary organization of the current task version (`TaskVersion_i`). It retains the goal, context, constraints, available data, expected result, verification criteria, open questions, and relations among elements. During the cycle, the model may be refined, opened into subtasks, partially passed to an external contour, or preserved as a trace for later recovery.

**Feedback** provides the distinction between the expected and obtained states. It may confirm the current move, reveal an error, introduce an exception, change the risk assessment, or show that the operation did not affect the critical part of the task.

**Verification and model update** determine what this difference means. An update may change the task version, strategy, completion criterion, confidence, boundaries of applicability, or status of an open question. A sequence of actions without verification and updating remains a flow of activity, but it does not produce an accumulated cognitive result.

The **cg-flow trace** records the state necessary for continuation or handoff: the current task version, already verified result, unresolved remainder, next possible move, required support, open risk, and return conditions. It may be internal, external, or distributed between the human cognitive agent's memory and artifacts.

The cg-flow trace is not equivalent to an internal model update (`Trace_update / ΔW`). The former preserves continuity of work; the latter changes the subsequent capacity to reconstruct and solve tasks. A good handoff may preserve the flow without forming new capacity, while internal learning may occur even with minimal external recording.

Within the current flow, a cycle may perform a **focal role**: retaining the active object, nearest operation, and expected result. Another cycle may perform a **control role**: tracking correspondence to the original task, allocating switches, checking sufficiency, recovering context, and deciding whether to stop or hand off. These are functional roles in a particular configuration, not separate permanent systems. The same cycle may change roles, and work in the control role also consumes the execution budget.

Focal and control roles describe the function of a cycle in the current flow. Section 26 uses the terms parent cognitive cycle, child cognitive cycle, and cognitive microcycle to describe levels of nesting within a cascade. These classifications do not replace one another.

**Figure THM-25.2 — Content of the Cg-Flow Trace and Re-entry into the Flow.**

```mermaid id="cgflow25b"
flowchart TD
    A["Cg-flow trace"] --> B["Current task version"]
    A --> C["Verified result"]
    A --> D["Unresolved remainder"]
    A --> E["Next possible move"]
    A --> F["Open risks and constraints"]
    A --> G["Return or handoff conditions"]

    H["New relevant signal<br/>or decision to continue"] --> I["Trace activation"]
    B --> I
    C --> I
    D --> I
    E --> I
    F --> I
    G --> I

    I --> J["New cognitive cycle"]
```

A cognitive cycle is local to the current input and operation, but its result changes the conditions of subsequent work. Continuity of the flow arises not from endless continuation of a single cycle, but from carrying the updated model, trace, and next step across cycles.

A complex task rarely unfolds in a single move. Checking a premise, searching for data, handling an exception, and preparing an action open nested cycles whose results must return to the overall model. Section 26 describes this organization as a cascade of cognitive cycles.


<a id="thm-section-31"></a>

##### THM, §31. Distributed Cognition Flow

###### 31. Distributed Cognition Flow

Section 30 showed that cg-flow ownership requires temporal stabilization: entry, retention, interruption, return, and completion must have a sufficiently predictable form. In real intellectual work, however, the flow rarely remains entirely individual. Some operations may be performed by another person, a group, a document, an interface, a tool, a task-management system, or AI.

In THM, **distributed cognition flow** denotes an organization of cognitive work in which incoming signals, the working model, operations, verification, traces, and decisions are partly distributed among the human cognitive agent, other participants, external artifacts, and digital systems. Distribution of the flow arises when no single carrier retains the entire cycle in full and individual phases are supported by different elements of the overall configuration.

A distributed flow preserves cognitive integrity when local moves by different participants and supports remain connected to the shared working model. If this connection is preserved, distribution reduces retention cost, expands the accessible material, improves verification, and supports complex cascades of cycles. If the connection is lost, distribution turns into fragmentation: local actions continue, but the common parent cycle is no longer retained as a single task.

The network of task models may be partly externalized into artifacts: documents, code, diagrams, decision logs, interfaces, AI models, and team practices. Ownership of the network belongs to the carrier—an individual human cognitive agent or a distributed cognitive system—that can reconstruct the course of assembly, verify constraints, understand conditions of applicability, and determine the next meaningful move.

**Figure THM-31.1 — Basic Structure of Distributed Cognition Flow.**

```mermaid
flowchart TD
    A["Shared working model"] --> B["Human cognitive agent<br/>focal carrier of the flow"]
    A --> C["Other participants<br/>co-processing and verification"]
    A --> D["External supports<br/>documents, diagrams, tasks"]
    A --> E["Artificial intelligence (AI) systems and other digital systems: drafts, search, and options"]

    B --> F["Focal and control cycles"]
    C --> G["Participants' local cycles"]
    D --> H["Traces, states,<br/>and return criteria"]
    E --> I["Generated fragments<br/>and verification options"]

    F --> J["Return to the shared model"]
    G --> J
    H --> J
    I --> J

    J --> K["Center of decision"]
    K --> L["Next meaningful move"]
    L --> A
```

Distribution can affect different aspects of cognition flow. Retention of material can be distributed: part of the context resides in the human cognitive agent's memory, part in a document, part with another participant, and part in a digital system. Operations can be distributed: one participant formulates the task, another checks the data, a third assembles the solution, while AI proposes options or reconstructs a relation. Control can also be distributed: completion, verification, and return criteria may be externalized into protocols, checkpoints, diagrams, or agreed roles.

The most important condition of a distributed flow is the presence of a **shared state of the working model**. Shared state does not mean identical knowledge across all participants. It means sufficient synchronization of what currently counts as the task, what has already been assembled, what remains open, which constraints apply, what result is expected, and by what signs it will be recognized as sufficient.

**Table THM-31.1 — Main Forms of Distribution.**

| Form of distribution | What is distributed | What supports the flow | Risk of disruption |
|---|---|---|---|
| Distribution of material | Context, data, documents, domain fragments | Increases material accessibility and reduces retention cost | Material is accessible but not integrated into the working model |
| Distribution of operations | Analysis, verification, search, generation, presentation | Enables execution of a more complex cascade of cycles | Local operations do not return to the parent cycle |
| Distribution of control | Criteria, verification rules, roles, checkpoints, protocols | Stabilizes completion and passing onward | Control becomes an external formal ritual |
| Distribution of traces | Records, diagrams, cards, versions, context handoff | Reduces the cost of return and switching | The trace records the task title but not the state of the model |
| Distribution of verification | Review, expert assessment, AI-based checking, constraint cross-checking | Improves assembly quality and reveals blind spots | Verification is not linked to the source model and task criteria |

A distributed flow requires a synchronization mechanism. **Cognition-flow synchronization** is the updating of the shared state of the working model across participants and supports. It includes alignment of the current object, task level, unresolved questions, completion criteria, boundaries of responsibility, and the next move.

It is necessary to distinguish **passing on a result** from **context handoff**. Passing on a result communicates what was obtained. Context handoff preserves the state of the cycle required for continuation: what the parent task is, why the current move was chosen, which constraints apply, what remains open, who is the next-step owner, and where a new decision will be required.

A complete context handoff should preserve the working model in a form that allows another human cognitive agent, an external contour, or the future self of the same agent to continue the flow without full reconstruction.

**Figure THM-31.2 — Handoff of the Cognitive-Cycle State.**

```mermaid
flowchart TD
    A["Active cycle"] --> B["Context handoff"]

    B --> C["Parent task"]
    B --> D["What has already been assembled"]
    B --> E["What remains open"]
    B --> F["Next meaningful move"]
    B --> G["Next-step owner"]
    B --> H["Constraints and criteria"]
    B --> I["Open risks"]
    B --> J["Point of the next decision"]

    C --> K["Flow recovery"]
    D --> K
    E --> K
    F --> K
    G --> K
    H --> K
    I --> K
    J --> K
```

Context handoff is especially important in distributed flow because a break may occur not only over time but also between carriers. A human cognitive agent may pass a task to another person, a group may record its state in a document, the document may be read by AI, AI may return a fragment, and then the human cognitive agent must integrate that fragment back into the working model. At each transition, part of the coherence may be lost.

The **next-step owner** is the carrier of the operational obligation to continue the cycle. This carrier may differ from the author of the previous result or from the center of decision, but must receive enough of the model state to continue correctly.

The **center of decision** is the human cognitive agent, role, group, or agreed contour that integrates local results and records a choice that changes the parent model. It does not necessarily perform all local operations, but must have access to the critical model, verification, and open risks.

Responsibility for open risks is recorded separately. A risk must not dissolve among participants after a result is passed onward. It must be clear who returns the risk to the active cycle when conditions change and who has the right to stop or reassemble the decision.

Within distributed cognition flow, AI can help recover context, maintain a trace, propose an alternative assembly, identify a contradiction, compress material, or expand a verification question. It can also co-process a local cycle. An AI result, however, becomes part of cognition flow only after it returns to the working model and its relation to the task, domain index, constraints, and completion criterion has been verified.

This is precisely where distributed flow connects to the false horizon. An external system may provide a coherent fragment, but the coherence of that fragment does not yet mean that an individual human cognitive agent or the overall configuration owns the assembly of the solution. If the fragment is not integrated into the domain model and cannot be reconstructed, verified, and transferred, it increases external coherence without confirming the corresponding `H_work`.

**Figure THM-31.3 — Supportive Distribution and Flow Fragmentation.**

```mermaid
flowchart TD
    A["External or joint move"] --> B{"Has the result returned<br/>to the shared working model?"}

    B -->|"yes"| C["Supportive distribution"]
    C --> D["Model updated"]
    C --> E["Trace preserved"]
    C --> F["Verification criterion refined"]
    C --> G["Next step and risk assigned"]

    B -->|"no"| H["Flow fragmentation"]
    H --> I["Local result exists"]
    H --> J["Parent meaning weakened"]
    H --> K["Integration cost rises"]
```

Several typical disruptions of distributed cognition flow can be distinguished.

The first disruption is **loss of the parent cycle**. Participants or tools continue to perform local operations, but the common object of work is no longer retained.

The second disruption is **false continuity**. Documents, cards, comments, and versions create an impression that context has been preserved, while they lack the model state, unresolved question, reason for the choice, return criterion, or current task level.

The third disruption is **verification break**. A local result is accepted as useful but has not returned to the domain layer, has not been checked against constraints, and has not been linked to the task conditions.

The fourth disruption is **synchronization overload**. The more participants, supports, and digital contours are included in the flow, the greater the cost of maintaining shared state. If synchronization becomes more expensive than substantive work, distribution begins to reduce the actually available working capacity.

The fifth disruption is **blurred attribution of ownership**. The configuration obtains a coherent result, but it remains unclear who retains the critical model, who performs substantive verification, who makes the decision, and who determines the next move.

**Table THM-31.2 — Conditions for Preserving Distributed Flow and Attributing Ownership.**

| Condition | What must be preserved | Sign of sufficiency |
|---|---|---|
| Shared object | Understanding of what the configuration is working on | Participants can identify the parent task and current level of work |
| Model state | What has already been assembled, what remains open, and what is being verified | Return is possible without full context reconstruction |
| Passed result | Local product, conclusion, or verification | It is clear what exactly changed in the shared model |
| Completion criteria | Signs by which the result is considered sufficient | A local result can be accepted, rejected, or returned for revision |
| Context handoff | Reasons for the choice, constraints, next move, and return conditions | Another carrier can continue the flow without loss of meaning |
| Next-step ownership | Who must initiate continuation | The next cycle has a defined carrier |
| Center of decision | Who integrates results and records the choice | The decision does not dissolve among local recommendations |
| Open risks | Who retains a risk after a decision or handoff | A change in conditions returns the risk to the active cycle |
| Return of local cycles | Connection of local results to the parent model | A local result changes the shared model rather than remaining a separate fragment |
| Verification of the assembly | Reconstruction, substantive verification, and transfer | The specified carrier can unfold the critical structure of the solution |

Distributed flow expands the configuration within which a high order of complexity can be realized. Before using the designation `H_work`, however, its carrier must be specified.

When an individual human cognitive agent is being assessed, only the part of the model, flow, and verification that the agent actually owns belongs to the agent's working horizon. A team or external result counts toward individual `H_work` only to the extent of that owned part.

If the current configuration of a distributed cognitive system is being assessed, ownership may be joint and distributed across levels. In that case, the test is not whether all participants have identical knowledge, but whether the shared working model, integration contour, substantive verification, center of decision, passing onward of the next step, and responsibility for open risks are preserved.

This distinction preserves the key idea of Section 29: the working horizon is determined not by the isolated quality of the result, but by whether the actually retained cognition flow belongs to the specified carrier.

In distributed cognition, a participant's agency has a functional role. Here, human agency means the capacity to be a source of intention, choice, redirection, and responsibility for a decision. Its contribution to the shared flow also depends on the actual conditions of participation: access to relevant information, the opportunity to propose another course of action, and the ability to influence the adopted formulation.

A participant perceives working conditions from a particular position: through their own actions, domain experience, interactions with other people, and resource state. This enables them to detect significant constraints that are not yet represented in the shared working model. A personal perspective remains partial and may contain errors. Its functional role is to allow additional conditions and assessments to enter substantive verification and change the decision.

Participants' independent assessments also sustain differences in their selection of methods, indicators of sufficiency, and conditions of applicability. These differences may persist alongside a shared goal and coordinated work. They are one source of the reserve of alternatives described in §28.6. Competition among methods allows their results to be compared, but selection based on current returns may reduce access to approaches whose value will emerge after environmental change.

Such a reserve becomes particularly important during shifts in the level at which a decision is revised. When adjustments within the current formulation cease to produce a sufficient result, retained experience and alternative models may provide material for revising the parent task. Agency supports both detection of the need for such a transition and the ability to initiate it. The proposed mechanism links local perception of conditions, independent assessment, preservation of differences, and updating of the shared model.

Reduced agency creates a functional risk if these functions are lost and are not compensated for by other participants or by the design of the system. Local signals may cease to influence task formulation, verification may be reduced to confirming a prescribed result, and search may become confined to alternatives within a familiar frame. Current output may nevertheless be maintained. The loss becomes apparent when changed conditions require a different solution method.

Delegation may preserve or strengthen agency by freeing resources for formulation, verification, and redirection of work. The distribution of critical functions and access to their carriers matter. In a distributed system, these functions may be jointly retained; individual ownership of the entire cycle is not assumed.

The functional role of agency also appears in the choice of delegation boundaries. A participant assesses which operations they can perform, where external assistance is needed, and which results require additional verification. The sufficiency of this assessment is established by comparing expectations with actual performance. Confidence in one's competence and formal confirmation of an external result do not determine the accuracy of that assessment.

In experiments involving a choice between one's own memory and external reminders, feedback improved self-assessment and the selection of an execution method. Checking self-assessment against actual performance supports a better-grounded allocation of operations between a person and an external support. [Ngai and Gilbert, 2026](https://pubmed.ncbi.nlm.nih.gov/41817942/)

Delegation encompasses substantive operations as well as planning, monitoring, and evaluation. These functions may be transferred in different combinations. The SYNC conceptual model organizes analysis of human–AI collaboration by distinguishing cognitive and metacognitive functions and their distribution among participants in the interaction. [Fan et al., 2026](https://www.nature.com/articles/s44271-026-00548-y)

In education, the ability to detect the limits of a proposed model and justify one's own decision is considered a manifestation of agency. In distributed work, this appears in detecting a mismatch between the model and task conditions, bringing the detected constraint into shared verification, and being able to change the decision. [Gromyko and Pudenko, 2026](https://psyjournals.ru/journals/chp/archive/2026_n3/Gromyko_Pudenko)

Research on automation provides grounds for distinguishing current result accuracy, understanding of the situation, and the ability to regain control. Research on collective search shows that the organization of independent work and exchange affects the available diversity of solutions ([Endsley and Kiris, 1995](https://doi.org/10.1518/001872095779064555); [Bernstein, Shore, and Lazer, 2018](https://doi.org/10.1073/pnas.1802407115)). The relationship of these mechanisms to maintaining a reserve for shifts in the level at which a decision is revised remains a working hypothesis of THM. Testing it requires observing changes in conditions, access to alternatives, actual revision of the formulation, and the outcomes of the transition.

This leads to Section 32. Operational next-step ownership, the center of decision, and responsibility still do not fully answer the question of cognitive authorship. Section 32 separately addresses who owns the semantic assembly of the result, can reconstruct its provenance, and can explain its conditions of applicability.


<a id="atd"></a>

#### ATD

[Adaptation Threshold Dynamics and Systemic Effects of Distributed Cognition](foundation-adt-full.md). Version 3.0, 9 December 2026. DOI [10.5281/zenodo.24998019](https://doi.org/10.5281/zenodo.24998019).

<a id="atd-evidence-status"></a>

##### ATD, Map of Evidentiary Status

###### Map of Evidentiary Status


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


<a id="atd-abbreviations"></a>

##### ATD, Abbreviations and Variables

###### Abbreviations and Variables

D\_cog = W\_task + W\_adapt + W\_coord + W\_recovery + W\_debt  

This formula is a heuristic architecture of total cognitive demand; it does not assert that the channels are directly measurable and additive.


<a id="atd-section-1"></a>

##### ATD, §1. Unit of Analysis and the System of Cognition

###### 1. Unit of Analysis and the System of Cognition


<a id="atd-section-1-1"></a>

##### ATD, §1.1. Primary Unit of Analysis

###### 1.1. Primary Unit of Analysis

The primary unit is a working episode of a specific cognitive node within a comparable window, linked to a task version, a position in the distributed flow, available supports, and the systemic consequences of the outcome.


<a id="atd-section-1-2"></a>

##### ATD, §1.2. Cognitive System and System of Cognition

###### 1.2. Cognitive System and System of Cognition

A **cognitive system** is the execution contour: a cognitive agent or a distributed cognitive system that performs intellectual work, retains a working model, verifies the result, and produces a trace. A **distributed cognitive system** denotes a stable carrier of joint cognitive work distributed among people, IIS-based supports, roles, and artifacts. A **system of cognition** enables that work through people, roles, procedures, interfaces, documents, environmental memory, verification protocols, and IIS-based supports.

The threshold is a property of the system of cognition. Including an external element in that system does not imply that humans retain decision ownership: the external contour may be a tool, a joint participant, or the actual functional owner of orchestration.

Bounded rationality and cognitive load theory explain why local resources for processing information and constructing schemas are finite. The theory of organizations as information-processing systems and research on organizational memory support extending this reasoning to a distributed system of cognition. Its effective capacity depends on individual capabilities, the structure of coordination, access to a shared trace, and the cost of recovering context.


<a id="atd-section-1-3"></a>

##### ATD, §1.3. Local Adaptation Vector and System-Level Resultant

###### 1.3. Local Adaptation Vector and System-Level Resultant

Adaptation to complexity is a neutral general process. Each local episode may have:

- an expanding vector: the available range of modes, ability to sustain them, and recoverability increase;
- an eroding vector: practice, ownership, or the available range decreases;
- a mixed vector: local function improves while another property is lost;
- an indeterminate vector: the data are insufficient for classification.

The system-level resultant is not a simple average. It is determined by the distribution of local vectors, taking into account node criticality, systemic weight, dependencies, duration, reversibility, and the ability to propagate consequences. ATD's empirical curves observe environmental pressure and the aggregate trace of the response, rather than directly observing the direction of each local episode.


<a id="atd-section-2"></a>

##### ATD, §2. Nested Cycles, External Support, and the Trace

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


<a id="atd-section-3"></a>

##### ATD, §3. Distributed Flow, Context Handoff, and Ownership

###### 3. Distributed Flow, Context Handoff, and Ownership

What is handed off in a distributed system is a model at a particular stage of assembly: its goal, dependencies, constraints, grounds for verification, risks, and potential for further modification.

Actual ownership is manifested in the ability to:

1. formulate the problem;
2. construct a working model;
3. develop alternatives;
4. choose a trajectory;
5. substantively reject or redirect a decision;
6. accept its consequences;
7. independently reconstruct its grounds.


<a id="atd-section-5"></a>

##### ATD, §5. Systematization Debt

###### 5. Systematization Debt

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

ΔSysDebt(t) =  
UnstructuredChange(t)  
\+ HandoffLoss(t)  
\+ ReconstructionCost(t)  
\+ Rework(t)  
\- EffectiveSystematization(t)

This is a map of flows, not a ready-made additive metric. Effective systematization should reduce the future cost of search, handoff, recovery, and revision.


<a id="atd-section-6"></a>

##### ATD, §6. Adaptation Threshold, Effective Dynamics, and Orchestration Order

###### 6. Adaptation Threshold, Effective Dynamics, and Orchestration Order


<a id="atd-section-6-1"></a>

##### ATD, §6.1. Resource Architecture

###### 6.1. Resource Architecture

`D_cog` specifies total demand, while `K_cog` specifies available capacity. Adaptation work consumes the same resource as substantive activity. The threshold takes the form of a gradient: as demand approaches capacity, the costs of errors, recovery, and coordination increase.


<a id="atd-section-6-2"></a>

##### ATD, §6.2. DigitalFlow and Baseline Pressure

###### 6.2. DigitalFlow and Baseline Pressure

Recent reviews describe information overload as a multilevel phenomenon: workload is shaped not only by the volume of messages reaching an individual but also by platform architecture, interruption frequency, delivery modes, and the organization of the digital environment. In ATD, this supports interpreting `DigitalFlow` as a producer of additional work across the full cycle, rather than a neutral information-delivery channel.

DigitalFlow(t) =  
NativeCreation(t)  
\+ LegacyMigration(t)  
\+ Replication(t)  
\+ MachineGeneration(t)

CDI\_base(t) =  
w1·NativeCreation(t)  
\+ w2·LegacyMigration(t)  
\+ w3·ActiveConnectivity(t)  
\+ w4·UpdateVelocity(t)  
\+ w5·CoordinationDemand(t)  

w2 \< w1

Flow is not equivalent to pressure. Active connectivity, update velocity, and coordination demand matter more than passive storage. `Replication` and `MachineGeneration` need not enter `CDI_base` as separate linear terms: their effects may operate through active connectivity, update velocity, coordination demand, and verification cost. Machine generation creates not only output but also a workload of selection, correction, and integration. Exact weights and channels are calibrated by domain.


<a id="atd-section-6-4"></a>

##### ATD, §6.4. Effective Pressure

###### 6.4. Effective Pressure

CDI\_effective(t) =  
F\_CDI(  
CDI\_base,  
SysDebt,  
CoordinationTax,  
VerificationCost,  
ExternalDependency,  
RegressionEffects,  
ValidOrchestrationCompression  
)

Baseline pressure, debt, the coordination tax, verification, dependency, and the consequences of regression increase `CDI_effective`. Valid orchestration compression reduces the recurring cost of coordination.

Dependency, regression, and valid transfer may operate simultaneously through pressure and capacity. These are two distinct mechanical channels, not permission to count the same observed loss twice automatically. Every numerical implementation must include an explicit overlap map and controls against double counting.


<a id="atd-section-6-5"></a>

##### ATD, §6.5. Effective Available Capacity

###### 6.5. Effective Available Capacity

Tainter's work and more recent dynamic models of social complexity show that maintaining growing complexity may require an increasing share of resources and yield diminishing marginal returns. ATD considers a possible mechanism for this decline. As the costs of coordination, verification, context recovery, and servicing systematization debt rise, they reduce the effective available capacity of the system of cognition (`K_effective`).

K\_effective(t) =  
F\_K(  
K\_cog,  
ValidTransfer,  
Ownership,  
Agency,  
SysDebt,  
ExternalDependency,  
Regression,  
VerificationCost  
)

Effective available capacity (`K_effective`) characterizes the actually available portion of the resource capacity of the system of cognition (`K_cog`). Ownership and human agency affect this capacity through the functions of maintaining practice, detecting material conditions, carrying out independent reconstruction, checking applicability, and redirecting decisions. These functions may be distributed among participants and external supports.

Their importance becomes apparent both in continued work and when conditions change. A system can maintain output through external ownership while reducing access to independent verification and methods of revision. If lost functions are not compensated for, environmental change may reveal a limitation that was invisible in current results.

Assessment of effective available capacity applies to specified tasks, conditions, and time intervals. Opportunities for future restructuring are considered separately in terms of access to the relevant functions and ways of acting. Describing them does not create a second independent resource or imply that they can be added numerically to current capacity.

Assessing changes in available capacity requires identifying who or what carries that capacity. A distributed configuration may perform better even when individuals do not acquire the corresponding ability. Failure to acquire that ability does not establish a loss of previously mastered operations. Assessment of change distinguishes joint performance, individual learning, and preservation of baseline abilities. The same functional effect is not counted again as an independent change in capacity, ownership, and agency.


<a id="atd-section-6-6"></a>

##### ATD, §6.6. Two Forms of Threshold Diagnostics

###### 6.6. Two Forms of Threshold Diagnostics

Research on critical transitions supports nonlinearity and the possibility of a gradual loss of recoverability before a regime shift. This bridge does not automatically make ATD indicators universal early-warning signals; it supports a narrower proposition: the adaptation threshold should be modeled as a gradient region of changing stability rather than a single fixed boundary.

rho\_ATD(t) = E\_CDI\_norm(t) / K\_cog\_norm(t)

Gap\_effective(t) = CDI\_effective(t) - K\_effective(t)

- `Gap_effective > 0`: capacity is insufficient;
- `Gap_effective ≈ 0`: the gradient region;
- `Gap_effective ≤ 0`: the functional gap is closed.

`rho_ATD` provides relative diagnostics of the basic resource position; `Gap_effective` describes difference dynamics in the effective layer. There is no automatic algebraic conversion between them because the denominator of `rho_ATD` refers to normalized `K_cog`, whereas `Gap_effective` uses `K_effective`. Closing the gap does not imply preservation of human agency.


<a id="atd-section-6-7"></a>

##### ATD, §6.7. A Narrow Bridge to THM

###### 6.7. A Narrow Bridge to THM

N\_depth\_actual ≠ OrchestrationOrder(N)

`N_depth_actual` describes the actual depth of a particular solution in THM. In ATD, `N` describes the system-level order of coordination of a flow of decisions.

The permissible bridge is:

A sustained decline in N\_depth\_actual  
→ reduces the likelihood of independently assembling,  
verifying, and retaining orchestration of order N


<a id="atd-section-6-8"></a>

##### ATD, §6.8. Orchestration Order `N`

###### 6.8. Orchestration Order `N`

N is the order of coordinated orchestration  
of a flow of interdependent N−1 decisions.

A model of order `N` must cover dependencies, maintain coherence, enable predictable implementation, reduce rework, and decompose the outcome back into a flow of `N−1` decisions.

Σ Decisions(N) ≠ Decision(N+1)


<a id="atd-section-6-9"></a>

##### ATD, §6.9. Valid Order Transfer

###### 6.9. Valid Order Transfer

ValidTransfer\_N→N+1 =  
F\_T(  
DependencyCoverage,  
InternalCoherence,  
ImplementationPredictability,  
DecompositionQuality,  
ReworkReduction,  
IndependentReconstruction  
)

Valid transfer differs from coherent text, a quick answer, imitation of an expert form, scaling up operations of the current order `N`, and approving a completed result without reconstruction.


<a id="atd-section-6-10"></a>

##### ATD, §6.10. Ownership and Human Agency

###### 6.10. Ownership and Human Agency

**Ownership of the decision process** (`ownership`) characterizes which participant or contour actually retains the dependency model, execution process, and verification of the outcome. **Human agency** (`agency`) describes the human capacity to be a source of intention, choice, redirection, and responsibility.

Functional external ownership may be implemented by an information-intellectual system. This description concerns the organization of execution and does not attribute human, moral, or legal agency to an IIS. Ownership and agency are analytically distinct; changes in them may be interrelated.

**Agency preservation** (`AgencyPreservation`) is considered through access to problem framing, alternative generation, redirection, independent reconstruction, and responsibility for consequences. The formal expression brings these functions together to describe the preservation of human participation in decisions.

AgencyPreservation(t) =  
F\_A(  
ProblemFraming,  
AlternativeGeneration,  
RedirectionCapacity,  
IndependentReconstruction,  
ConsequenceOwnership  
)

The functional contribution of human agency depends on a participant's ability to recognize material conditions, develop and compare options, return constraints to the shared model, and initiate revision of a decision. The interaction structure may limit this contribution even when individual competence is preserved. Access to information, resources for participation, authority, and actual consideration of proposed changes all matter.

The quality of participation includes well-founded delegation. It appears in the ability to compare one's own and external capabilities with task requirements, check those assessments against results, and revise the allocation of operations. Formal authority to approve a decision or a participant's subjective confidence does not establish that these functions are preserved. Their performance is assessed within the participant's role and available resources.

Descriptions of delegation distinguish substantive operations from the functions of planning, monitoring, and evaluation. Different combinations of these functions may produce similar current output while preserving different opportunities for verification and subsequent restructuring. The mechanisms underlying this distinction are developed in THM §31.

One proposed channel of this influence is the preservation of a reserve of alternatives. In the bridge from THM, this term denotes available ways of solving a problem and grounds for constructing them that may become useful when conditions change. The reserve includes different approaches and partial models; their degree of verification and readiness for use are established separately.

Its systemic value depends on whether it expands the responses available to change and can be used at an acceptable transition cost. The number of options alone does not determine this value. Several solutions may depend on the same implicit assumption and lose applicability simultaneously. Human agency is considered one source of alternative generation and preservation; work organization and external supports may also support their production and verification.

Within the reserve, a distinction is made between the diversity of developed options, access to methods for reconstructing and verifying them, and their usefulness under changed conditions. Its adaptive value depends on differences in the grounds of the approaches, access to their carriers, and the feasibility of a transition accounting for the full cost of change. Agency contributes to forming the initial differences, substantively checking them, and bringing suitable alternatives into use.


<a id="atd-section-6-11"></a>

##### ATD, §6.11. Expanding and Eroding Loops

###### 6.11. Expanding and Eroding Loops


<a id="atd-section-6-12"></a>

##### ATD, §6.12. Hysteresis and Recoverability

###### 6.12. Hysteresis and Recoverability

Hysteresis expresses the dependence of recovery on the preceding trajectory of losses in abilities, their carriers, and organizational conditions. In the regime considered here, recovery takes longer than loss: practice, the allocation of roles, and conditions for independent performance must be reestablished. The corresponding intervals are determined for a specific ability and baseline. Recovery from a short-term performance change and recovery of a lost ability are considered separately.

RecoveryTime(capability, roles, reference norm)  
\>  
LossTime(capability, roles, reference norm)

The same `Gap_effective` may correspond to different states. Here, the reference norm means the system's retained expectation of what level of independent framing, verification, ownership, and reconstruction is ordinary and expected. Technical closure after prolonged substitution does not automatically restore independent carriers, roles, this norm, or recoverability without the external contour.


<a id="atd-section-7"></a>

##### ATD, §7. Domain Projections of the Mechanism

###### 7. Domain Projections of the Mechanism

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


<a id="atd-section-8-1"></a>

##### ATD, §8.1. What Counts as a Signal

###### 8.1. What Counts as a Signal

ATD distinguishes four levels.

- An **event** is a single episode that does not, by itself, reveal the system's regime.
- A **symptom** is a recurring manifestation across several cycles, nodes, domains, or time windows.
- An **indicator** is a symptom that can be compared and is linked to a specific component of the mechanism.
- An **ATD signal** is a set of indicators that change coherently, exhibit a temporal structure, and allow alternative explanations to be tested.

The dramatic character of an individual fact does not increase its evidentiary strength. A broad macroindex likewise does not replace the local unit of observation.


<a id="atd-section-8-2"></a>

##### ATD, §8.2. Map of Diagnostic Channels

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

###### 8.3. Connecting a Signal to the Mechanism

Each signal must answer six questions:

1. Which model component does it approximate?
2. What is the unit of observation?
3. Over what time window was it collected?
4. Does it concern the average or the high-load contour?
5. Which alternative explanations remain?
6. Which indicator should change next if the interpretation is correct?


<a id="atd-section-8-3"></a>

##### ATD, §8.3. Connecting a Signal to the Mechanism

###### 8.3. Connecting a Signal to the Mechanism

Each signal must answer six questions:

1. Which model component does it approximate?
2. What is the unit of observation?
3. Over what time window was it collected?
4. Does it concern the average or the high-load contour?
5. Which alternative explanations remain?
6. Which indicator should change next if the interpretation is correct?


<a id="atd-section-9-2"></a>

##### ATD, §9.2. P04: The Heavy Tail of Event Load

###### 9.2. P04: The Heavy Tail of Event Load

A bounded email telemetry dataset covered 986 nodes over 504 days: 18 complete 28-day windows. The top decile, identified separately in each window, accounted on average for 51.6% of recorded email touchpoints; its members' average load was approximately 5.14 times the average across nodes. When the full 504-day core was aggregated, the top decile accounted for 46.9% of touchpoints, with a corresponding multiplier of 4.67. A separately identified group of 89 persistent tail participants accounted for 43.7% of touchpoints in the full core.

The network average understates the number of email interactions among the busiest participants. The size of that difference depends on the observation window and how the top decile is selected. Estimating the total coordination load at decision centers also requires observations from other work channels.


<a id="atd-evidence-appendix-section-2"></a>

##### ATD, evidence and measurement appendix, subsection 2. General Measurement Architecture

###### P11g8.2. General Measurement Architecture


<a id="atd-evidence-appendix-section-5"></a>

##### ATD, evidence and measurement appendix, subsection 5. Independent Reconstruction Test

###### P11g8.5. Independent Reconstruction Test

The test is conducted after the main task has been completed and, where possible, after a delay. The original AI dialogue, prepared diagram, and final artifact are temporarily unavailable.


<a id="atd-evidence-appendix-section-6"></a>

##### ATD, evidence and measurement appendix, subsection 6. Recoverability and External Dependency

###### P11g8.6. Recoverability and External Dependency

Recoverability is the ability to continue, restore, or safely degrade work when a particular IIS-based support, provider, model, dialogue memory, or external orchestration contour disappears.

Three modes are recommended:

1. **Fallback:** the task is performed without the original IIS-based support.
2. **Degraded support:** a less capable system or one without the history is available.
3. **Transfer:** work is handed off to another person or team using retained traces.


<a id="atd-evidence-appendix-section-8"></a>

##### ATD, evidence and measurement appendix, subsection 8. Minimum Pilot Design

###### P11g8.8. Minimum Pilot Design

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


<a id="atd-evidence-appendix-section-9"></a>

##### ATD, evidence and measurement appendix, subsection 9. Matrix of Evidentiary Roles in the Current Corpus

###### P11g8.9. Matrix of Evidentiary Roles in the Current Corpus


<a id="atd-evidence-appendix-section-10"></a>

##### ATD, evidence and measurement appendix, subsection 10. Causal Discipline and Limitations

###### P11g8.10. Causal Discipline and Limitations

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

Change in the mechanism  
→ change in the proximal process  
→ change in rework / quality / handoff  
→ change in reconstruction and recoverability  
→ sustained outcome

If only output changes, without improved dependency coverage, reconstruction, or downstream outcomes, this is insufficient to infer valid order transfer.

Interpretation must stop if:

- there is no comparable baseline;
- the task or criteria changed materially;
- data on downstream errors are unavailable;
- reconstruction was tested with access to the original answer;
- fallback does not distinguish loss of the tool from loss of the model;
- one proxy is used to confirm several independent constructs;
- the status of data or missingness cannot be reconstructed.


<a id="atd-section-6-14"></a>

##### ATD, §6.14. System Outcome Profile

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

###### 6.15. Full and Fragmental Reactivity

**Full reactivity** arises when a reactive mode takes over the overall flow: framing, selection, coordination, verification, and handoff. **Fragmental reactivity** is localized in particular segments, roles, or time windows and may be compensated for by the rest of the system.

This distinction matters diagnostically: the same proportion of rapid decisions has a different meaning when a higher-order control loop is preserved than when reactivity has become the general norm of the flow.


<a id="cgx"></a>

#### CgX


<a id="cgx-section-2-1"></a>

##### CgX, §2.1. The subject of CgX

###### 2.1. The subject of CgX

**CgX studies cognitive quality over time in the relation among human cognitive agent, task, environment, and external support.**

The definition identifies four necessary elements:

- **Human cognitive agent.** A person or group who understands, chooses, and bears responsibility.
- **Task.** What requires a working model and an action.
- **Environment.** Representations, interfaces, processes, rules, constraints, and context in which work takes place.
- **External support.** Documents, tools, other people, automation, AI, IIS, and other means of distributing cognitive work.

The time dimension matters. The same tool can improve immediate performance while making it harder to return to a task or to work independently later. CgX therefore examines both the interaction itself and **how capability changes**.


<a id="cgx-section-4-1"></a>

##### CgX, §4.1. Definition

###### 4.1. Definition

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


<a id="cgx-section-6-3"></a>

##### CgX, §6.3. Mechanism 3. External support, ownership, and control

###### 6.3. Mechanism 3. External support, ownership, and control

Support can offload memory, supply a stable model, accelerate search, and increase verifiability while preserving human agency. The same support can obscure the grounds, blur the decision criterion, and reduce a person's action to formal approval.

Support quality depends on how functions are allocated. The practitioner checks:

- Whether the person can see the grounds.
- Whether they understand the result's limits.
- Whether they can challenge the recommendation.
- Whether they can change the criterion.
- Whether they can verify the result.
- Whether a safe operational fallback exists.


<a id="cgx-section-7-2"></a>

##### CgX, §7.2. What cognitive cost did the complete cycle require?

###### 7.2. What cognitive cost did the complete cycle require?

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


<a id="cgx-section-9-4"></a>

##### CgX, §9.4. Family D — handoff and coordination

###### 9.4. Family D — handoff and coordination

**Question.** Can the working model survive a change of role, time, channel, or participant?

Possible indicators:

- Share of handoffs after which context must be reconstructed almost from the beginning.
- Loss of causes and constraints.
- Number of clarification exchanges.
- Share of work spent on coordinating work.
- Hidden points of routing and coordination.


<a id="cgx-section-10"></a>

##### CgX, §10. Time as a separate dimension: T0, T1, and T2

###### 10. Time as a separate dimension: T0, T1, and T2

CgX uses three observation windows to assess whether a good first result extends along the trajectory.


<a id="cgx-section-10-t1"></a>

##### CgX, §10, T1 — return, repetition, and handoff

###### T1 — return, repetition, and handoff

Observe after a pause, repeated use, or a change of participant:

- Cost of recovering context.
- Preservation of the working model.
- Amount of rework.
- Quality of handoff.
- Cost of verifying earlier decisions.


<a id="cgx-section-10-t2"></a>

##### CgX, §10, T2 — transfer, independence, and dependence

###### T2 — transfer, independence, and dependence

Observe change in future capability:

- Transfer of the model to a new case.
- Performance with reduced support.
- Change in future cost.
- Change in dependence on the tool.
- Expansion or contraction of the independently reproducible repertoire.

The scope of an audit depends on risk. Effects on learning, consequential decisions, or lasting reliance on automation require T1 and T2 evidence in addition to T0.

The answers indicate which model the participant used in this case and which relationships required external support.

* * *


<a id="cgx-section-12-2"></a>

##### CgX, §12.2. Education

###### 12.2. Education

Key questions:

- Can the learner distinguish recognition from ownership of a model?
- Can they explain the grounds?
- Can they transfer the model to a new context?
- What happens when supporting structures are withdrawn?
- Does external help develop capability or improve only the current result?

A minimum pilot can include calibration of confidence against performance, a transfer task, delayed reproduction, and performance with reduced support.


<a id="cgx-section-12-3"></a>

##### CgX, §12.3. Service and organizational settings

###### 12.3. Service and organizational settings

Key questions:

- Where does context get lost between roles?
- How much work is needed to coordinate the work itself?
- Which decisions cannot be reconstructed from the available trace?
- What is the cost of context handoff?
- Where does local efficiency create a system-wide burden?

A minimum pilot can include clarification counts after a handoff, context recovery costs, the share of coordination work, and late rework arising from lost grounds.


<a id="cgx-section-13"></a>

##### CgX, §13. Selecting the next field of work after research or audit

###### 13. Selecting the next field of work after research or audit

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


<a id="cgx-section-16"></a>

##### CgX, §16. Conducting a CgX audit

###### 16. Conducting a CgX audit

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

* * *


<a id="dmf"></a>

#### DMF

[Domain Modeling Framework](methodology-dmf-full.md). Version 2.0, 9 December 2026. DOI [10.5281/zenodo.24998102](https://doi.org/10.5281/zenodo.24998102).

<a id="dmf-section-28"></a>

##### DMF, Appendix B (quality checklist), item C. Transfer and applicability

###### C. Transfer and applicability

- [ ] There are five typical tasks and at least one canonical case.
- [ ] There is a counterexample showing a mistaken interpretation or inappropriate transfer.
- [ ] There are diagnostic questions for use in new conditions.
- [ ] Knowledge formats are specified, such as terms, metrics, procedures, and maps.
- [ ] The model shows what to transfer, to whom, and how to route it without unnecessary reconstruction.
- [ ] Another participant can use the case record to explain the previous choice, detect a changed condition, and identify which level needs revision.
- [ ] Another participant has tested an alternative in the changed case and justified accepting or rejecting it.
- [ ] After revision of a shared assumption, dependent decisions were checked. Expected and actual costs were compared.


<a id="ccm"></a>

#### CCM

[Cross-Scale Cognitive Mechanics](foundation-ccm-full.md). Version 1.0, 9 December 2026. DOI [10.5281/zenodo.24990909](https://doi.org/10.5281/zenodo.24990909).

<a id="ccm-section-2"></a>

##### CCM, §2. Cognitive Organization and Its Scales of Description

###### 2. Cognitive Organization and Its Scales of Description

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


<a id="ccm-section-3"></a>

##### CCM, §3. Intermodel Relationships Between THM and ATD

###### 3. Intermodel Relationships Between THM and ATD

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


<a id="ccm-section-4"></a>

##### CCM, §4. Interaction of Mechanisms and Systemic Dynamics

###### 4. Interaction of Mechanisms and Systemic Dynamics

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


<a id="ccm-section-5"></a>

##### CCM, §5. Testing Cross-Scale Explanations

###### 5. Testing Cross-Scale Explanations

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


<a id="ccm-section-6"></a>

##### CCM, §6. Conditions for Transferring Cognitive Explanations

###### 6. Conditions for Transferring Cognitive Explanations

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

## Appendix 3. Comparison of Handoff Versions in the Running Example

| Element of analysis | Status card | Free-form text | Structured trace |
|---|---|---|---|
| Initial state | Two observations under elevated load. The symptom appeared in one case. The configuration version is being clarified | The same state | The same state |
| Sources and conditions | The original log; comparable time, authority, and access conditions | The same | The same |
| What the shift receives | The hypothesis's status and a log link | Observations, the hypothesis's grounds, a comparability limitation, and the next discriminating test in connected prose | The same information and semantic connections in explicit fields |
| Outgoing shift's work | Record the status and identify the source | Identify material relations, the open condition, and the verification method; describe them in text | Represent the same relations and conditions in fields |
| Incoming shift's work | Find observations, reconstruct grounds, and select a check | Check whether the stated grounds remain current, reconstruct connections, and refine the check | Perform the same operations using the trace's fields |
| Comparison indicators | Time to search and justified action, preservation of constraints, reconstruction errors, and transfer when a condition changes | The same | The same |

The table defines conditions for a thought comparison. The first and third versions enable comparison of complete handoff methods. The second and third enable testing of the structural contribution with identical content. Effect magnitude and stability are established through the observations described in §9.2.


## Appendix 4. Map of Explanations and Evidential Status

| Relationship | Grounds in the present account | Condition or method for further testing |
|---|---|---|
| Cue availability is associated with resumption of a deferred goal | Experimental and modeling work on memory for goals and task interruption | Distinguish goal accessibility, search costs, and reconstruction of relations in the particular activity |
| The working model connects selected features, action, and verification | The author's synthesis in THM, drawing on research into individual mechanisms · [THM, §4.1 — the working model](#thm-section-4-1) | Observe which connection a participant can reproduce and change after feedback |
| Joint work is reproduced through transformations of information between holders | Hutchins's account of distributed memory and the explanation of grounding in communication | For each transfer, show the actual transformation and feedback in the system under consideration |
| Repeated reconstruction consumes capacity and may change the robustness of distributed work | ATD's working hypothesis about debt, pressure, and available capacity · [ATD, §5 — systematization debt](#atd-section-5) | Establish temporal sequence, calibrate indicators, and compare alternative causes |
| Explicitly handed-over grounds and constraints may facilitate reconstruction | The design hypothesis in the running example | Compare the status card with detailed versions on reconstruction cost and quality |
| Placing semantic connections in explicit fields may have an additional effect | The design hypothesis about representation format | Compare free-form text and a structured trace with identical content and access |
| A sustained decline in the depth of individual checks may hinder independent coordination of dependent decisions | [ATD, §6.7 — the THM–ATD intermodel hypothesis](#atd-section-6-7) | Assess verification depth and coordination stability separately, accounting for function distribution and support access |
| A change in support may change capability or recoverability | A relationship proposed in THM, ATD, and CgX · [CgX, §10, T2 — transfer](#cgx-section-10-t2) | Test transfer at the participant level and continuation of work at the system level separately |
| Human agency supports detection of local conditions and revision of the shared decision | A working intermodel hypothesis in THM, ATD, and CCM | Trace detection, independent assessment, and decision change; account for transfers of functions between roles |
| An accessible reserve of alternatives may support adaptability when conditions change | CCM's working hypothesis about the relationship between the reserve and transitions | Record the reserve before the change; test accessibility of grounds and the full application cost |
| Revising the grounds opens a new field of lower-level decisions | CCM's model distinction between levels of revision | Distinguish local corrections from changes in the problem formulation; compare the outcome with transition costs |
| First gap closure, maintenance of sufficiency, and recovery may diverge | A dynamic distinction in ATD and CCM | Observe the episode sequence, recurrent disruptions, and recovery time and cost |

Findings about resumption of a deferred goal and distributed memory pertain to particular studies. The other rows describe definitions, the author's models, and testable hypotheses. The final column identifies the observations needed to test each particular relationship.
