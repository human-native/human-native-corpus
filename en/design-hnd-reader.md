# Human-Native Design. Reader

This reader presents Human-Native Design (HND), a framework for determining what work an environment must support, turning that understanding into design requirements, and checking the outcome under conditions of use.

## Why usability can be insufficient

A maintenance service moves shift handovers into a digital log. An engineer can quickly mark an inspection as complete. The receiving shift sees the status, and still has to work out what information the engineer used, which part of the equipment it concerns, and what remains to be checked. The form saves time when one person closes an entry and can increase the cost for the next person resuming the task.

Usability helps people find features and carry out familiar actions. Ergonomics and process research reveal what work requires in actual conditions. HND connects these observations to the design of the activity as a whole. Start by identifying what participants need to understand, do, check, or pass on. Use that work to choose how the environment is organized, assign functions, and define criteria for verification.

Several causes can produce the same problem in the log. Information may be missing, unavailable to the receiving shift, or presented without a link to the equipment and the decision. There may also be an issue of authority, when an engineer can see the grounds and another specialist must approve an action. Each cause calls for a different change. The team examines actual handovers before selecting the function and the scope of the design.

A project can start from a complaint, a new technology, or the findings of a previous test. The entry stage establishes the design problem and intended outcome. Diagnosis examines the mechanism. Architecture connects functions and components. The project cycle takes a chosen option through a prototype to a decision. Evaluation, integration, and handover accompany the work. New findings can take the team back to the scope or requirements.

## From cognitive work to the design of the environment

The system boundary includes everything on which the outcome materially depends. For the log, this includes the working record, documents, roles across both shifts, and the approval process. The designer specifies a function and its requirements. For example, the receiving shift must be able to identify which inspection has been completed, on what grounds, and who should take the next action. The team compares ways of meeting this requirement against a common criterion.

**Representation, orientation, and understanding.** The record groups the current status, the grounds for decisions, and open issues so a person can build a working model of the case. The decision stays linked to the object, conditions, and evidence. A quick overview helps people find the right record, while direct access to detail supports review and the handling of exceptions.

**Action, feedback, and verification.** The engineer can see what action their role permits and what changes when it is confirmed. If a relevant property changes, the system helps reveal the discrepancy before a decision is made. The way to correct an error depends on its cost and on whether the action can be reversed safely.

**Continuity, recovery, and transfer.** After a pause, a person reconstructs the state of the work from the information that has been retained. In a new situation, they recognize which parts still apply and which need to be checked again. This capability calls for a separate test from the ease of completing the form on first use.

**Collaborative work, roles, and accountability.** Each participant needs the information and authority necessary for their part of the work. A handover retains the grounds for the decision, open issues, the responsible role, and the next check. If AI produces a preliminary summary, the design preserves data provenance, the means to verify the result, and the person's authority to change the course of the work.

These design choices need to fit together. A shorter record saves effort for the first shift, and losing a relevant detail can delay the next shift. The severity of consequences, the range of conditions, and the needs of different groups affect where the design can be simplified and where a reliable check is needed. Cross-cutting checks cover safety, privacy, the limits of personalization, and reversibility. For example, the receiving shift needs access to the grounds for a decision, and personal information is available only to roles that need it for their work.

## Testing a design

Derive requirements from the problem, compare concepts, create a testable representation of the design, and try it in useful work. Use the original procedure as the baseline. A test of the log includes typical handovers, incomplete entries, recovery after an interruption, and a change to an important condition. When the cost of error is high, limit the test and provide a safe way to stop.

Different requirements need different observations. Time spent entering a record describes the cost of one operation. Asking someone to reconstruct the grounds for a decision and choose the next action tests understanding. The number of cases that require renewed review after a handover shows part of the cost across the entire process. To assess dependence on an automated summary, observe how people continue when it is unavailable and whether they detect an error in an ordinary record.

The findings support a choice. Accept a prototype under specified conditions, revisit the requirements, revise the design, restrict its use, or stop. If two designs speed up data entry equally and one enables the receiving shift to explain decisions and continue when conditions change, the test identifies an additional design benefit.

## Passing on the result

Pass development a goal, testable requirements, a system boundary, design alternatives, and acceptance criteria. State uncertainty about the mechanism as a research question. When a change to the log also depends on staff training and procedures across several departments, pass those dependencies and the conditions for joint evaluation to the program. Acceptance includes whether the next party can reconstruct the logic of the design and perform its part of the work.

The same design process can be used to allocate rooms in an education center. After a booking is canceled, a coordinator checks available times, constraints of scheduled sessions, and the basis of the earlier decision, then agrees on a replacement. The design is evaluated on how it supports that action when conditions change.

In the [full HND document](design-hnd-full.md), §§3–5 explain problem definition and requirements. §§6–10 describe the four architectures for activity and how they fit together. §§11–17 cover testing, acceptance, and handover. The appendices show how to trace an observation through a requirement and a design choice to a finding. This matters when an operation becomes easier and the quality of the overall work changes in a different way.
