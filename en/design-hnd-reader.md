---
version: "2.0"
---

# Human-Native Design. Reader

This reader introduces Human-Native Design (HND). The framework helps design an environment in which people can understand the state of a task, act, and recover the course of their work when conditions change.

## Why usability can be insufficient

An interface with a clear button and a fast response may pass a usability test. A harder question arises after an interruption or a handoff. Suppose a dispatcher opens a repair request, finds the date of the previous service, and asks a contractor for confirmation. An hour later a colleague opens the same request. If the screen only shows “in progress,” the colleague has to find out again what is known, what question is open, and who owns the next action.

Established design methods help make an action intelligible, reduce unnecessary effort, and compare the result with the task. HND observes a complete work episode and how it continues. In the repair example, the new interface is useful if the findings of one participant can be used by another, resumption is affordable, and someone can notice a confirmation that refers to the wrong version of the request.

## From cognitive work to the design of the environment

Diagnosis begins with the result the participant needs to achieve and the relations they need to keep track of along the way. Where are they in the task? How do they distinguish evidence from supposition? What tells them the action is permissible? What changes if an operation is interrupted, information is incomplete, or someone else has the right to decide?

Next, choose the level of change. Sometimes presenting information differently is sufficient. Sometimes the problem lies in a missing action, poorly coordinated roles, or loss of state between systems. In those cases, a new screen only moves the difficulty elsewhere. A requirement sets a testable condition. The team then compares possible solutions and tests the chosen one against that condition.

The environment performs connected functions:

- **Representation and orientation.** Objects, state, decision history, and significant distinctions are visible where people use them.
- **Action and verification.** Feedback shows what happened, how it follows from the action, and what can be corrected.
- **Continuity.** A pause preserves the goal, known information, the open question, the trace of verification, and the next action.
- **Learning and transfer.** Supports make a first attempt possible and show which part of the work someone has learned.
- **Joint activity.** Roles, permissions, and responsibilities are visible at transitions. Anyone who finds an exception can report it and route it to the appropriate owner.

For a repair system, this might mean a status card that shows the exact question sent to the contractor, the source of the date, and the applicable version of the terms. The next person can see what action is justified. On a new type of repair, they can return to the relevant condition, work out its limits, and challenge an automatic recommendation.

## Testing a design

The engineering cycle connects observation, requirements, prototyping, and testing in use. Before building, record the initial procedure, participants, costs of error, and criteria for a good outcome. Compare time, accuracy, and distribution of work. Test recovery after interruption, a handoff, and reaction to a changed condition separately. Transfer to another group or field calls for its own test.

With AI, the delegated role matters. Search, interpretation, recommendation, and execution call for different levels of scrutiny. In each case, participants need the grounds and status of an answer, a way to flag doubt, and a clear boundary for action. For demanding tasks, compare the first gain with subsequent rework, independent checking, and changes in the support people need.

## Passing on the result

When the cause remains uncertain, turn it into a research question. When requirements are sufficient, pass them to implementation with acceptance criteria and rollback conditions. When change affects several owners, a program coordinates dependencies and checks consequences at the new scale. The receiving team should be able to recover the grounds for the decision and take the next step.

Sections 3–5 of the full HND cover diagnosis and choosing what to design. Sections 6–10 describe the functions of the environment. Sections 11–17 connect engineering, handoffs, AI, and assessment. The appendices provide forms for diagnosis, specification, acceptance, and revision. [Full Human-Native Design text](design-hnd-full.md)
