---
version: "2.0"
---

# Domain Modeling Framework (DMF)

## A framework for building domain models and representing knowledge

## Definition

**DMF (Domain Modeling Framework)** is a framework for systematizing and representing knowledge by domain. It provides a minimal architecture for turning a fragmented, overloaded, or poorly structured problem into a **domain model**, a working representation of knowledge that supports thinking, communication, learning, and the design of solutions.

When knowledge about a task is dispersed, people have to reconstruct the context repeatedly. These recurring costs constitute systematization debt (SysDebt).

---

## 1. Why use DMF

DMF provides a way to build a domain model from which a participant can recover the grounds for a decision, check where the decision applies, and pass the knowledge onward.

It helps people:

- quickly assemble a minimally sufficient model of the domain.
- reduce the cost of entering a task and getting oriented.
- reduce the cost of **re-entry** into the domain after a pause.
- reduce losses when **handing off context** between people, roles, and stages.
- make routes through the domain shorter and more predictable.
- lower the cost of late checks and repeated verification of decisions.
- integrate new fragments of knowledge into a known structure.
- distinguish causal connections, constraints, and conditions of applicability.
- reduce the risk of knowledge being detached from its context of use.
- lower the cost of moving from `data → meaning → decision`.

A domain model should show what information is needed when entering a task, what to pass to the next participant, and how to verify the decision when conditions change.

---

## 2. What DMF does

```mermaid
flowchart TD
    G1["Gap in assembling knowledge"] --> DMF["DMF"]
    G2["Gap in retrieving context"] --> DMF
    G3["Gap in conveying meaning"] --> DMF
    G4["Gap in scaling the model"] --> DMF
```

Figure 1. Four gaps addressed by DMF. The diagram shows the recurring gaps in assembling knowledge and retrieving context that a domain model addresses.

The basic function of `DMF` is to organize knowledge so a new fragment has:

1. **A place** on the domain map.
2. **An explanation of the mechanism** and how and why it works.
3. **Limits of applicability**.
4. **Connections to tasks, risks, and examples**.
5. **A usable route into action and back into it**, so users can recover the basic frame each time the task recurs.
6. The minimum support needed to **hand off, route, and verify decisions** when a team or institution uses the model.

Teams use DMF to build a compact working **domain model** and coordinate decisions. They can assess its usefulness by tracking how much effort participants spend explaining concepts again and agreeing on dependencies.

---

## 3. Minimal structure of a domain model

```mermaid
flowchart TD
    L0["L0
quick entry"] --> L1["L1
domain structure"] --> L2["L2
detail and connections"] --> L3["L3
academic core"]
```

Figure 2. DMF access levels L0 / L1 / L2 / L3. The diagram gives a minimal multilevel route for entry, re-entry, and further study.

L0–L3 indicate the level of detail presented to the reader. The level of revision depends on what changes in the task. Adjusting a single parameter may require consulting a detailed justification at L3.

After authority changes in the example in §4.1, the staff member receiving the case needs to determine who can now approve the next step. L0 gives a quick way into that question. L1 shows the roles and approval rule. L2 helps identify which operations are affected by the transfer of authority. L3 gives access to the grounds for the rule and the conditions under which it applies. For an ordinary handover, finding the right role can be sufficient. Revising the approval process may require both a map of dependencies and the detailed rationale.

### 3.1. Domain brief

- Name of the domain.
- Intended users.
- Decisions the model improves.
- What counts as sufficient at the basic level.

The brief states which decisions a participant has authority to revise and who should receive an observation that calls the shared rule into question.

### 3.2. Boundaries

- What falls within scope.
- What falls outside scope.
- Typical risks of misapplication.
- Key assumptions and simplifications.

For each significant assumption, specify the signs by which participants can recognize a change in conditions. This allows information available at the point of action to affect the domain model.

### 3.3. Primitives

- Main entities.
- States and parameters.
- Units of assessment, where applicable.

### 3.4. Relations

- Cause → effect.
- Constraint / condition.
- Part → whole.
- Input → transformation → output.
- Feedback.

### 3.5. Basic mechanisms

For each mechanism, state:

- How it works.
- What strengthens or weakens it.
- What observable signs it produces.
- Where it applies.

When results deviate, first test the adjustments available within the decision itself. If these have been exhausted or cost more than revising a shared assumption, examine the level at which that assumption was set. Revising it opens another set of solutions. Compare search, verification, implementation, training, and coordination costs, along with the expected cost of continuing the previous practice.

Identify the assumption that limits a local adjustment. If it implies that no local adjustment can restore the required result, the assumption itself can be tested directly. Before moving to a different level, identify the affected classes of decisions and expected costs. After applying the change, check those decisions and compare actual and expected costs.

The reader’s question and the decision they should be able to make determine how deeply the document needs to cover its subject. Assess proportionate coverage across the model. For aspects that play similar roles, compare the depth of explanation, the number and variety of examples, the evidence available and the conditions that change the conclusion. If it matters when one mechanism ceases to operate, ask the same question about other mechanisms involved in the decision.

Three examples for one aspect and nine for another produce a noticeable asymmetry. The difference is justified when the additional cases reveal important conditions, exceptions or consequences. If six examples repeat the same conclusion, their volume can give one aspect undue prominence while the adjacent aspect is still missing a decisive case. Explain what distinction each type of example helps the reader make. Assess the frequency of a phenomenon using evidence about its prevalence.

### 3.6. Canonical tasks and cases

- Typical tasks.
- A canonical case.
- A counterexample showing a mistaken interpretation.

When documenting a case, record the grounds for an alternative, the conditions for returning to it, and what a successor needs to reconstruct the reasoning. Another participant applies the approach to a changed case and explains why it should be accepted or rejected. The outcome shows which difference in the grounds affected the choice.

### 3.7. Routes to further detail

Keep material that exceeds the basic level available through:

- Sources.
- More detailed treatments.
- Tools.
- Separate appendices.

When knowledge is incomplete, state what is established, which relationship remains open and why it cannot yet be reconstructed. For substantive hypotheses, give the grounds for each and, where possible, identify an observation on which the explanations would differ. If a relationship is understood but a full account goes beyond the document’s purpose, give readers the part of the explanation they need for their immediate inference and direct them to the fuller treatment. The reason for a difference in depth should be clear at the point where readers need to compare the aspects.

### 3.8. Minimal domain-model template

Use this minimal form for the first pass.

- **Name of the problem or domain**
- **Decisions the model supports**
- **What falls within or outside scope**
- **5–12 basic entities**
- **3–7 basic mechanisms**
- **Typical risks of misapplication**
- **Canonical case**
- **Routes to further detail** in external sources and appendices
- **Sign that conditions have changed and who can notice it**
- **Alternative and conditions for returning to it**

- **Comparable aspects, a condition that matters, and examples that help readers recognize it**

When revising a shared assumption, briefly record the grounds for moving to that level, the decisions affected, and the result of retesting.

See the appendices for the full working template and extended checklist.

---

## 4. Quality checklist

A good **domain model** built using `DMF` answers four questions:

1. **Is it clear which decisions it supports?**
2. **Is its scope clear?**
3. **Does it explain mechanisms behind the facts?**
4. **Can a new fragment of knowledge be added without damaging the basic structure?**

Until it can answer all four, further systematization is needed.

### 4.1. Short example

**Problem.** A team keeps reconstructing context on the same topic and repeating explanations.

**Applying DMF:**

- Set the boundaries of the problem.
- List the key entities and roles.
- Identify 3–5 basic mechanisms.
- Specify one canonical case and one counterexample.
- Link to detailed accounts and keep the main model compact.

The knowledge becomes available as a working model that can be passed on and used elsewhere.

The team introduced a short task-handoff card. While the next shift lacked information about progress, the card reduced repeated explanations. Returns resumed when the shift's authority changed. The receiving employee understood the task and could state the next step, but a different role now had the right to approve it. Clarifying the card helped in the first situation. The second called for revising how approvals were made. The team retained both analyses and the features that distinguished them.

To test the new arrangement, the team selects comparable handoffs with the same quality requirement. It tracks whether each request reached a role with the necessary authority, how long approval took, and how much work each shift repeated. It then tests other tasks that had depended on the same rule. This shows where the change works and where a separate decision is needed.

---

## 5. Relation to systematization debt

A domain model helps reduce the recurring cost of reconstructing knowledge that has already been assembled. Its effects can be checked by asking whether it:

- Lowers the initial cost of entering a task and getting oriented.
- Reduces the cost of **re-entry** after a pause.
- Lowers the cost of retrieving context.
- Makes knowledge transferable.
- Reduces losses in interpretation.
- Reduces reconstruction of what has already been understood.
- Lowers the cost of transferring context between people, roles, shifts, and stages.
- Reduces routing costs when a question, case, or signal needs a destination.
- Lowers the load of late verification by making the domain frame testable earlier.
- Makes it easier to keep the problem in a working frame under conditions that would otherwise fragment it.

A particular value of `DMF` is making the **domain frame available at the point of action**. When its structure, transitions, and distinctions already support someone's work, they can start the next iteration at lower cognitive cost. In practice, the domain model is infrastructure for reducing hidden losses of coordination and context.

Test the model at re-entry, handoff, and a change in conditions. Participants need access to the grounds for the previous decision so they can determine which parts still hold and which need revision. A reduction in systematization debt is visible across observations of context reconstruction, handoff, and subsequent verification costs. When testing hypotheses during development, these observations can clarify which part of the domain model needs revision.

Compare repeated cases of the same class before and after using the model, at comparable conditions and the same required quality. Record time and rework for both parties separately, including late verification. A reduction in the cost of preparing the handoff card, paired with higher costs for the incoming shift, transfers the workload. A durable reduction in reconstruction and verification along the whole chain is evidence of lower debt.

---

## 6. Scope of this document

This document covers:

- The basic logic of `DMF`.
- The basic template.
- The general procedure for structuring a problem.
- A quality checklist.
- Examples.

Work beyond this scope may include:

- Extensions for particular industries.
- Facilitation methods.
- Consulting and workshop procedures.
- Context-specific routes to implementation.

---

## 7. Short formulation

**DMF** is a basic instrument for systematizing knowledge. It converts a fragmented problem into a domain model and makes entry into the task less costly, helping reduce systematization debt as a major component of cognitive overload in the environment.

---

## Acknowledgments

The author thanks Andrey A. Shirokov, a YuLab analyst, for helping verify the bibliography, and Nikolai A. Lukyanov, YuLab academic coordinator, for assistance with final proofreading, academic presentation, and editing. The author also thanks Polina S. Yudina, general director of CoLaba42 LLC, and Oleg A. Kovalenko, director of the autonomous nonprofit Digital Region. Lipetsk, for providing infrastructure support during the work.

Consultation, editing, and infrastructure support do not confer coauthorship or imply agreement with every claim in the document.

---

# Appendices

- **Part A. Fillable domain-model template** provides a working form for assembling a single domain model.
- **Part B. Quality checklist** provides a practical review in five areas.

---

## Part A. Fillable domain-model template

Complete the form for one domain model.

### Domain-model template (one page)

> Keep it brief, causal, and applicable.
> Put detail that exceeds the core into sources, appendices, and external material.

#### 1.1. Domain brief

- **Domain name:**
- **Intended users** (roles or profiles):
- **Decisions it improves** (types of decision or error):
- **Typical entry and re-entry points:**
- **Depth:** basic literacy / applied / advanced
- **What counts as sufficient at the basic level:** what the participant should be able to do afterwards

#### 1.2. Boundaries and assumptions (to prevent unwarranted generalization)

- **Within scope:**
- **Outside scope:**
- **Typical risks of misapplication:**
- **Key assumptions and simplifications** provisionally assumed for this practice:
- **Sign of changed conditions:** …
- **Who can detect the change and who has authority to revise the decision:** …

#### 1.3. Primitives (what exists in the domain model)

Name 5–12 basic entities or variables:

- **Entities** (objects or processes):
- **States and parameters** (what changes):
- **Units of measurement or assessment**, where applicable:

#### 1.4. Relations and basic causal vocabulary

Specify the types of relation so new fragments can be integrated consistently:

- Cause → effect
- Constraint or condition
- Part ↔ whole
- Input → transformation → output (flow)
- Feedback
- Context → activation, where applicable

#### 1.5. Basic mechanisms (the core of the model)

Use this format for **3–7 mechanisms**:

- **Mechanism** (name):
- **How it works (2–4 sentences):**
- **What strengthens or weakens it:**
- **Typical symptoms or observable effects:**
- **Limits of applicability** (when it breaks down):
- **Which assumption needs to change, and why is a local adjustment insufficient?**
- **Which other decisions depend on it?** Expected transition costs, actual costs, and retest results.

| Reader’s question and comparable aspects | Condition that changes the conclusion | What the examples for each aspect explain | Reason for a difference in depth or a gap | New case for testing |
|---|---|---|---|---|
| … | … | … | … | … |

#### 1.6. Invariants and principles (what rarely changes)

- State 3–10 principles in “if … then …” or “always/usually …” form.

For each, identify the class of decisions and the conditions under which it applies. Specify what can change under those conditions and the observable change that would call for reviewing the constraint itself.

Example formats:

- “If X increases, Y increases without compensation.”
- “Interventions of type A work only under condition B.”

#### 1.7. Canonical tasks and cases

- **Five most typical tasks** this domain solves:
- **Canonical cases (1–2):** short input → process → output
- **Counterexample (1):** a mistaken interpretation or inappropriate transfer
- **Alternative and conditions for returning to it:** …
- **Where to recover the grounds for the choice:** …
- **Check by another participant.** The material change to the case, how the alternative's grounds differ, the test result, and the reason for accepting or rejecting it.

#### 1.8. Representations and formats of knowledge

Use these formats so each fragment can be translated from one representation to another:

- Terms and concepts
- Formulas and metrics
- Procedures and protocols
- Checklists and rules
- Maps and diagrams
- Handoff artifacts specifying what is conveyed and in what form
- Data models and artifacts for a technical domain

#### 1.9. Errors, pitfalls, and diagnosis

- **Seven most typical errors or distortions** in the domain:
- **Diagnostic questions (5–10):** what to check before applying the model
- **Signs that a different model is needed:**

#### 1.10. Routes to further detail (links only)

- **Key sources (3–10):**
- **Further treatment of mechanism no. …:** link or note
- **Tools, practices, or courses:** if needed
- **Glossary:** link if separate

#### 1.11. Learning and extending the model

- **Adding a new fragment of knowledge** in 1–2 paragraphs:
  1) Where to put it (primitive, mechanism, principle, or error).
  2) What it changes (conditions, boundaries, or parameters).
  3) Which case supports it.
  4) Which check protects against misapplication.

---

## Part B. Quality checklist

Use the checklist to review a particular domain model.

### 2) Domain-model quality checklist (quick review)

#### A. Clarity and scope

- [ ] The decisions or errors addressed by the model are specified.
- [ ] It is clear what falls **within** and **outside** its scope.
- [ ] Typical risks of inappropriate transfer are listed.
- [ ] Terms remain stable and the model provides basic definitions, a glossary, or a link.

#### B. Structure and causality

- [ ] The model names 5–12 primitives (entities or parameters) essential to explaining the domain.
- [ ] It specifies types of relations, including causation, constraints, and feedback.
- [ ] It has 3–7 mechanisms that explain why the observed outcomes arise.
- [ ] The mechanisms show what strengthens or weakens them and where they apply.
- [ ] Each material constraint specifies the class of decisions, the permissible local adjustment, and what would justify revising the constraint itself.

- [ ] Readers can reach the needed conclusion for each comparable aspect. Where depth of coverage differs materially, they can see why before they need to compare the aspects.

#### C. Transfer and applicability

- [ ] There are five typical tasks and at least one canonical case.
- [ ] There is a counterexample showing a mistaken interpretation or inappropriate transfer.
- [ ] There are diagnostic questions for use in new conditions.
- [ ] Knowledge formats are specified, such as terms, metrics, procedures, and maps.
- [ ] The model shows what to transfer, to whom, and how to route it without unnecessary reconstruction.
- [ ] Another participant can use the case record to explain the previous choice, detect a changed condition, and identify which level needs revision.
- [ ] Another participant has tested an alternative in the changed case and justified accepting or rejecting it.
- [ ] After revision of a shared assumption, dependent decisions were checked. Expected and actual costs were compared.

#### D. Cognitive ergonomics (the model should be easy to carry into work)

- [ ] The model fits in 1–2 pages, with further detail available through links.
- [ ] A reader can explain the core in 3–5 minutes.
- [ ] The amount of detail fits the level of use.
- [ ] The route to further detail shows where to go and why.
- [ ] The model lowers the cost of entering a task and keeps the basic frame available on repeated use.
- [ ] After a break, participants can return to the model, reconstruct the basis for their choice and check the decision. Re-entry and subsequent verification costs have fallen.
- [ ] In repeated cases of the same class at the same required quality, both parties' costs were compared before and after using the model, including late verification.

#### E. Validity and support

- [ ] Each mechanism has at least one source or supporting ground under the routes to further detail.
- [ ] Well-supported statements are identifiable alongside hypotheses or heuristics.
- [ ] Observational anchors, proxy signals, and interpretation can be distinguished where needed.
- [ ] There is a learning process for updating the model while preserving its foundation.
- [ ] An owner or curator and a review interval are named, such as once a quarter.

---

---
