---
version: "1.0"
---

# HND Domain Projection: Digital Applications and Interfaces

*Applying Human-Native Design (HND) to interfaces, screens, scenarios, product modules, digital documents, dashboards, task management systems, knowledge bases, and AI-mediated applications.*

## 0. Status and Relationship to the Main HND Framework

This projection shows how the HND framework works in a digital environment. An application provides an architecture for action in which a person enters a task, recovers context, understands the goal, builds a working model, acts, verifies the outcome, records the state, and hands it off or returns after a pause.

The main HND framework establishes a general principle. Design participates functionally in thinking and must support the person’s full cognitive cycle. The digital projection specifies this principle for interfaces, where cognitive cost is often hidden behind visual simplicity, quick clicks, automation, notifications, search, AI summaries, and workflows that appear convenient.

The unit of work in this projection is the full path of digital action across UI elements:

```text
enter → recover context → understand the goal → build a working model → act → verify → record → hand off or exit → return → continue
```

Assess a digital solution by the outcome and cost of the full path and whether work can continue when conditions change. The design team specifies requirements for quality, permissible load, verification, handoff, and participant independence. Assess acceleration of an individual action together with its subsequent consequences.

Scope of the document:

| What the projection provides | Related scope |
|---|---|
| Applies HND to the digital domain | The main HND document provides the overall framework |
| Describes the digital cognitive cycle | General user experience (UX) practice has a broader remit |
| Specifies domain supports, risks, and measures | CgX is the broader discipline of cognitive experience |
| Relates interface decisions to cognitive cost | CEF provides its own framework for measurement |
| Provides a basis for a digital HND audit | Product requirements specific to a sector retain their own scope |

## 1. Scope of the Digital Projection

The projection applies to digital products and interfaces that affect understanding, maintenance of context, verification, error, resumption, handoff, or process ownership.

The inclusion criterion is whether the digital environment affects how people understand the task and continue working after using the interface.

Main classes of digital products:

| Class of digital product | Examples | What makes HND critical |
|---|---|---|
| Productivity tools | Task trackers, calendars, editors, and workspaces | Switching, context recovery, state preservation, and transfer of context and state between participants (handoff) |
| Enterprise systems | CRM, ERP, BI, internal dashboards, and administration interfaces | Complex domain logic, high cost of error, routing, and verification |
| Knowledge bases and digital documents | Wikis, documentation, procedures, reports, and long-form reading interfaces | Structure for understanding, search, provenance, and updates to working models |
| Learning platforms | LMS, simulations, courses, and interactive assignments | Progressive disclosure of complexity, transfer of understanding to a changed task, and alignment of confidence with actual results |
| AI tools | Chat assistants, copilot systems, agent interfaces, and AI-first workflows | False clarity, verifiability of grounds, alignment of confidence with answer quality, ability to challenge a decision, and preservation of process ownership |
| Social and media interfaces | Feeds, recommender systems, and publishing platforms | Lack of pauses, attention capture, attention residue, and session boundaries |
| Health and well-being services | Trackers, diaries, recommendations, and patient portals | Calibration of state, trust, privacy, and cost of error |
| Government and service portals | Personal accounts, forms, applications, and request statuses | Legal cost of error, unclear status, repeat submissions, and trust in the process |
| Development and analytics environments | IDEs, dashboards, notebooks, and incident tools | Complex state, causal chains, versions, and recovery after interruptions |

Priority matrix:

| Product type | HND/CEF/CgX priority | Main driver of cognitive cost | What to check first |
|---|---|---|---|
| Productivity tools | Critical | Switching and lost context | Time to recover after a pause |
| Enterprise dashboards | High | Turning data into meaning | Relationship between data and decisions |
| AI interfaces | Critical | Trust calibration and verification | Provenance, confidence, and ability to verify |
| Learning platforms | High | Complexity and context | Transfer of understanding beyond task completion |
| Social media | Critical | Lack of pauses and loss of calibration | Cognitive cost of the session and attention residue |
| Health applications | Moderate to high | Risk of inaccurate self-assessment | Accuracy of self-assessment and clarity of limitations |
| Service portals | High | Cost of error and uncertainty about status | Clarity of state, next step, and reversibility |
| Games | Depends on genre | Control over pauses and engagement | Voluntary participation, session boundaries, and attention recovery |

The matrix specifies how thoroughly to apply the requirements. A product can have a different priority depending on its audience, frequency of use, domain complexity, regulatory risk, cost of error, and user competence.

## 2. The Cognitive Cycle in a Digital Application

People rarely start with a clean slate in a digital application. They arrive from an ongoing flow of tasks, with a partial working model, earlier decisions, external messages, time constraints, expectations, mistakes, fatigue, and competing goals.

The interface must support action throughout the cycle: entering the task, building a working model, verifying, stopping, handing off, returning, and continuing.

<!-- visual-id: VIS-GLOBAL-EE8A2EBE2C -->
```mermaid
flowchart TD
    A["Enter the digital task"] --> B["Recover context"]
    B --> C["Understand the goal and constraints"]
    C --> D["Build a working model"]
    D --> E["Act in the interface"]
    E --> F["Verify the outcome"]
    F --> J{"Is revision necessary?"}
    J -->|no| G["Record the state"]
    J -->|yes| K{"Which premises must change?"}
    K -->|the approach| D
    K -->|the goal or constraints| C
    G --> H["Pause, exit, or hand off"]
    H --> I["Return and continue"]
    I --> B
```

In HND, a digital scenario works well when a person can:

- quickly understand their location and the purpose of the current screen
- see what is complete, what changed, and what requires a decision
- distinguish data, assumptions, inferences, recommendations, and actions
- check the result before an irreversible step
- stop without losing the state of the work
- return after a pause without reconstructing the entire context
- hand off a task with sufficient information about its state
- continue independently while retaining process ownership

**A screen must provide a point for recovering the working model as well as a surface for action.**

The digital cycle can be expressed as design requirements:

| Cycle phase | User’s main question | Design requirement | Typical measure |
|---|---|---|---|
| Entry | Where am I, and why? | Clear connection between the screen, task, role, and source of the transition | Time to orient |
| Recovery | What has already happened? | Current state, history, changes, and last meaningful action | Time to recover context |
| Understanding | What needs to be decided? | Goal, constraints, criteria, and risks | Number of clarifications or interpretation errors |
| Model building | How are the objects and actions related? | Structure, hierarchy, process map, and domain explanations | Number of transitions needed to understand |
| Action | What can I do now? | Priority actions, reversibility, and limits on unnecessary choices | Extra clicks or choices |
| Verification | Did I understand and act correctly? | Preview, diff, validation, warnings, and criteria | Error rate before and after verification |
| Recording | What was saved, and what changed? | Save, version, log, owner, and status | State errors or repeated checks |
| Exit or handoff | Can I stop or hand this off? | Resumption marker, handoff package, and summary | Quality of context transfer or handoff loss |
| Return | Where do I resume? | Recovery point, next step, and what has changed since the last visit | Reentry time |

The table provides a basis for a digital HND audit. Relate each improvement to a phase of the cycle, a kind of cost, and a measurable outcome.

The interface must let people help clarify task conditions, verify grounds, and revise decisions. Users must be able to supply material local observations, propose another approach, and hand off a question to someone authorized to change the task definition. This requires access to context, time, verification tools, and a workable review procedure.

Declining human agency creates a functional risk when the system loses necessary sources of observation, verification, or revision, and other participants or tools fail to compensate. The current outcome can persist. Verification must establish whether the system can detect a change of conditions and move to a suitable way of acting.

## 3. Context Recovery as a Central Digital Mechanism

Context recovery is central to the digital HND projection. People repeatedly leave applications, switch channels, return to tasks after a pause, open screens from notifications, follow links from someone else, continue after an AI summary, or enter a process already underway.

When an interface does not support context recovery, the cognitive cost shifts to the user. They must recall the goal, find grounds, check versions, recover the logic of other people’s actions, and see whether the state has changed.

HND treats this as hidden digital debt. It may be invisible in click and conversion metrics while appearing in rework, errors, anxiety, stalled decisions, weak handoffs, and poorer results.

### 3.1. Components of Context

Context in a digital application has several layers:

| Context layer | What the user must be able to see | Consequence of loss |
|---|---|---|
| Navigation | Where I am in the product structure | Getting lost and unnecessary transitions |
| Task | What work I am doing | Acting without understanding the goal |
| Object | Which object, case, document, or task I am working on | Object or version errors |
| History | What was done, by whom, and why | Reconstructing the reasons again |
| State | What is saved, changed, or awaiting action | Anxiety and repeated checks |
| Domain | Which rules, terms, and restrictions matter here | Misinterpretation of domain logic |
| Social | Who owns it, who approved it, and who is waiting for the result | Failures of context and responsibility transfer |
| Provenance | Where data, conclusions, and recommendations came from | False clarity and poor verifiability |
| Time | What changed since the last entry | Loss of currency and the next step |

### 3.2. Minimum Resumption Flow

The purpose of a resume flow is low-cost context invocation. The user must be able to recover the meaning and state of the task without rebuilding the entire context. In HND, a resumption flow must provide all of the following.

1. the last meaningful point of work
2. a brief summary of the state
3. what has changed since the last visit
4. open decisions and risks
5. the next reasonable step
6. links to sources, history, and previous versions
7. a way to close or hand off the task with its grounds intact

<!-- visual-id: VIS-GLOBAL-31E3B06380 -->
```mermaid
flowchart LR
    A["Pause or switch"] --> B["Record the state"]
    B --> C["Resume marker"]
    C --> D["What changed"]
    D --> G{"Does the previous decision still apply?"}
    G -->|yes| E["Next step"]
    G -->|no| H["Revise the approach or task definition"]
    H --> E
    E --> F["Verify or continue"]
```

### 3.3. Handoff of Context and State as a Case of Context Recovery

A handoff is a return to a task through another person, role, channel, or group. A free-form comment can lose a material part of the context. A structured state package spares the next participant from reconstructing the entire meaning.

Minimum handoff package:

| Field | Meaning |
|---|---|
| Goal | Why the task is being done |
| Current status | What is done and where work stopped |
| Grounds | Why the current option was selected |
| Sources | Where data and conclusions came from |
| Risks | What remains unchecked or disputed |
| Next step | What the next participant should do |
| Completion criterion | How to tell when the task is complete |
| Change history | What is different from the previous version |

A handoff package is especially important in enterprise systems, AI tools, development environments, analytics, learning, and services with a high cost of error.

For decisions that may need later revision, the state handed off includes retained alternatives and important local observations. For each approach, record its premises, grounds, verification status, the reason it was selected or set aside, and the conditions for reconsideration. Specify its storage location, responsible participant, and access conditions.

Verify that an alternative can be found, its grounds recovered, its applicability assessed, and the approach used in the current situation. Assess the cost of maintaining the reserve, recovering context, verification, and application.

## 4. Screens, Cards, Routes, and Interface Layers

Screens, cards, routes, and interface layers are units for designing a digital cognitive environment. For each unit, define the function supported, required state, and means of verifying the outcome.

### 4.1. The Screen as a Point for Recovering the Working Model

A screen must make actions available and answer these questions.

- Where am I in the task?
- Why does this screen matter?
- What has already happened?
- What changed?
- What requires a decision?
- Which grounds are visible?
- What happens after I act?
- How can I verify and return?

Minimum HND screen profile:

| Screen component | Cognitive function |
|---|---|
| Heading and kicker | Orientation in the task and domain |
| Context summary | Recovery of state without reading the entire source |
| Status and next step | Understanding the current position and next action |
| Grouping of objects | Building a working model |
| History or changes | Reconstructing what led to the current state |
| Verification block | Reducing errors before irreversible action |
| Sources and versions | Calibrating trust |
| Exit, pause, or handoff | Preserving the ability to continue |

A screen that looks clean while leaving these questions unanswered is an anti-pattern. In that case, visual simplicity can conceal the high cost of restoring meaning.

### 4.2. The Card as a Unit of Portable Meaning

A card is a compact working model of an object. It retains the information the next participant needs to reconstruct the object’s state and identify which action they can take.

An HND card usually contains:

- the object
- status
- the key basis
- a risk or open question
- next step
- owner or role
- date of change
- a source or trace link
- an indication of confidence or verification for a conclusion or AI output

A card with only a title, image, and call to action (CTA) can add noise if it fails to communicate why the object matters, what to do with it, and how much to trust it.

### 4.3. The Route as an Architecture of Action

An HND route supports progression, pausing, return, undo, rechecking, handoff, and continuation. A linear sequence of screens serves only part of that function.

| Route requirement | Purpose |
|---|---|
| Explicit stage boundaries | The person understands their location |
| Reversibility of decisions | Lower anxiety and cost of trying an action |
| Preview before an irreversible step | Verification before an error |
| State preservation | Ability to exit without losing work |
| Resume marker | Ability to continue after a pause |
| Handoff mode | Ability to pass the route to another participant once the logic of handoff is clear |
| Diff between versions | Ability to understand what changed |
| Decision log | Ability to recover decision grounds |

Assess the route by completion rate, outcome quality, errors, cost of returning, and whether users can explain what they did and why.

A route must support returning to the approach, requirements, and initial task definition. The screen, card, and interface layer describe the presentation. The level of revision depends on the premises that must change.

### 4.4. Interface Layers

Digital HND architecture usually requires several layers. They can be implemented in different ways, with visible functions in the product.

| Layer | Function | Implementation examples |
|---|---|---|
| Task layer | Shows the work the user is doing | Task header, goal banner, scenario label |
| Context layer | Explains the source, goal, state, and constraints | Summary, breadcrumbs, source context |
| Action layer | Lets the user take the next step | Primary actions, forms, commands |
| Verification layer | Shows criteria, risks, diff, preview, and validation | Validation panel, preview, compare |
| History layer | Records changes, decisions, versions, and sources | Audit log, version history, decision log |
| Recovery layer | Helps users return after a pause and continue | Resume marker, changes since last visit |
| Handoff layer | Assembles a package for the team or the next participant | Handoff summary, owner and status, approvals |
| Attention regulation layer | Manages notifications, pauses, and depth of disclosure | Digest, quiet mode, progressive disclosure |
| Provenance layer | Makes sources, assumptions, and confidence visible | Citations, confidence, trace, assumptions |

Keep the layers distinguishable to prevent an overloaded panel. The same screen can show different layers according to task state, user role, cost of error, and level of detail.

## 5. Typical Cognitive Risks in Interfaces

A primary risk in digital interfaces is cost shifting. A product can appear quick and convenient while moving costs to later verification, reentry, manual recovery of context, handoff within a team, or error correction.

| Risk | How it appears | Consequence |
|---|---|---|
| Broken context | The screen omits where the user came from, what happened, or the next meaningful step | Rebuilding meaning, mistakes, and lost time |
| Hidden grounds | The interface shows an outcome without reasons, conditions, sources, or assumptions | False clarity, difficult verification, and dependence on outside control |
| Lost state | It is unclear what was saved, what changed, and what requires action | Anxiety, repeated checks, and version errors |
| Unnecessary switching | Notifications, modal windows, channels, and statuses repeatedly demand a shift in focus | Higher recovery costs and fragmented work |
| Noisy surface | Many equally prominent elements, metrics, CTAs, banners, and hints | Competition for attention, fatigue, and weak prioritization |
| Costly exit | It is easy to start and hard to stop, undo, export, hand off, or verify | Hidden cognitive debt and user resistance |
| Costly return | The point where the task stopped is unclear after a pause | High reentry cost |
| False observability | Much data and no structure for deciding | A sense of control without understanding |
| False clarity from AI | A summary or answer sounds confident without showing provenance or scope | Miscalibration of understanding |
| Personalization without trust | The system adapts opaquely and collects unnecessary data | Resistance, anxiety, and risk of manipulation |

These common application design errors raise the cost of cognitive work. When the added cost recurs from one session to the next, it becomes a cognitive tax: the person repeatedly has to do work that the interface could support.

| Anti-pattern | What appears helpful | Cost that rises | Design response |
|---|---|---|---|
| Infinite scrolling | Seamless consumption | Lack of pauses and blurred cycle boundaries | Clear stopping points, bounded sessions, and resume markers |
| Notifications on by default | Staying informed at all times | Switching cost | Off by default, digests, and user-defined thresholds |
| Overloaded dashboard | More data appears to offer more control | Cost of turning data into meaning | Task-oriented views, levels of detail, and a decision view |
| Search without context | Fast answer | Lost context | Domain, time, author, and purpose markers for search results |
| AI summaries without provenance | Low-cost entry | Miscalibrated understanding | Sources, assumptions, confidence, and conditions of applicability |
| Easy entry and costly exit | Fast start | Deferred cognitive debt | Reversible choices, previews, diffs, clear export, and a handoff package |
| Personalization without explanation | A seemingly intelligent interface | Distrust and perceived manipulation | Visible adaptation rules and settings the user can change |
| Automation without oversight | Less manual work | Disuse, misuse, and loss of process ownership | Automation levels, review checkpoint, and fallback mode |

An HND audit identifies an anti-pattern through an observable increase in the cost of the full digital cycle. The check includes work the user has to do outside the interface.

## 6. Design Supports in Digital Products

Build design supports into the interface path itself. Users must be able to recover meaning there without searching separately for instructions.

| Type of support | Possible interface expression | What it supports |
|---|---|---|
| Contextual | Kicker, breadcrumb, link to task, scenario status, or short screen summary | Understanding location and purpose |
| Structural | Grouping, hierarchy, tabs, tree, process map, or stepper | Building a working model |
| Domain-specific | Terms, rules, examples, constraints, or a glossary in context | Understanding the domain logic |
| Verification | Criteria, preview, diff, history, warnings, or validation states | Checking results and reducing error |
| Temporal | Drafts, autosave, log, return points, or resumption flow | Returning after a pause |
| Regulatory | Priorities, quiet mode, digest, limits on choice, or disclosure when ready | Managing attention and load |
| Social | Roles, comments, approvals, decision log, owner and status, or handoff package | Context transfer and continued work by the team |
| Provenance | Sources, date, author, version, confidence, or trace | Trust calibration and verifiability |

Place the support where the cognitive work occurs. If the user has to consult instructions, a chat, a wiki, or a colleague’s memory to understand the current screen, the interface shifts the cost to external reconstruction.

<!-- visual-id: VIS-GLOBAL-3D79557357 -->
```mermaid
flowchart TD
    A["Digital task"] --> B["Contextual supports"]
    A --> C["Structural supports"]
    A --> D["Verification supports"]
    A --> E["Temporal supports"]
    A --> F["Social and handoff supports"]
    A --> G["Provenance supports"]
    B --> H["Less repeated reconstruction"]
    C --> H
    D --> I["Fewer late errors"]
    E --> J["Lower cost of return"]
    F --> K["Lower handoff cost"]
    G --> L["Better trust calibration"]
```

## 7. Patterns, Anti-Patterns, and Compensating Patterns

An HND pattern in a digital application is a repeatable design configuration that lowers the cost of the full digital cognitive cycle: entering a task, understanding its state, choosing an action, checking consequences, pausing, returning, handing off, and carrying out the next iteration independently.

An anti-pattern is a recurring interface or process configuration that shifts cost from the system to people. It makes someone reconstruct context manually, remember the state, guess consequences, recheck hidden changes, or find the task again through search.

Use a compensating pattern when a product has constraints, such as legacy architecture, external SaaS, complex domain regulations, different roles, weak observability, or high cost of redesign. Compensation reduces the costliest cognitive loss within the remaining constraints.

Appendix B groups sources for verifying patterns: interaction design, workload, external memory aids, manipulative interfaces, interruptions, navigation, accessibility, and trust in automation.

### 7.1. Digital HND Pattern Worksheet

Use the same minimum description for each pattern in the digital projection.

| Field | What it records | Purpose |
|---|---|---|
| Cognitive function | The part of the cycle the pattern supports | Identify the work the pattern supports beyond its UI form |
| Where to apply | The types of screens, tasks, roles, and processes | Bound the pattern’s scope |
| How to implement | Minimum interface elements or states | Translate the principle into a design |
| Anti-pattern | A typical form of misuse | Reveal hidden cost |
| False improvement | What appears convenient while worsening the cycle | Distinguish subjective ease from outcomes |
| Compensation | What can be added without redesigning the whole product | Work with legacy systems and external SaaS |
| Measure | How to verify the effect | Connect design and measurement |
| Sources | Grounds for the pattern | Check applicability and limits |
| Alternatives | Premises, grounds, verification status, reasons for choosing, and reconsideration conditions | Support decision revision |
| Access and responsibility | Storage location, responsible participant, and access conditions | Make the reserve usable |
| Full cost | Maintaining the reserve, recovering context, verification, and application | Assess feasibility of a transition |

A proposal stays a user experience (UX) hypothesis until it can be linked to at least one phase of the cycle and one verifiable measure.

### 7.2. Core Pattern Catalog

| Pattern | Cognitive function | Where to apply | How to implement | Anti-pattern or false improvement | Minimum measure |
|---|---|---|---|---|---|
| Context before action | Lowers the cost of entering a task | Forms, requests, analytics, administration interfaces, AI tools | A brief task summary stating the goal, object, current state, and consequences | Starting with a blank form or a call to action without explaining the consequences | Time to first correct action and number of clarifications |
| Working-state header | Keeps the person oriented to location and state | Complex screens, editors, CRM, project boards | State header with object, status, role, mode, and last meaningful step | Clean screen with no state or a visually polished hero with no working context | State errors, backtracking, and questions about what is happening |
| Resume marker | Supports return after a pause | Long routes, learning, analytics, and tasks involving switches | Last working point, unfinished actions, and next appropriate step | Return to the home page or beginning of the route | Recovery time after a pause and share of tasks resumed |
| Card of portable meaning | Reduces loss during handoff and comparison | Cards for tasks, customers, documents, hypotheses, or decisions | A meaningful unit with summary, status, grounds, risks, and next step | Decorative card without a decision or state | Quality of context handoff, repeated questions, and rework |
| Action route | Preserves order and causality | Onboarding, applications, complex settings, and checks | Steps, transition criteria, progress, and a way to go back safely | A wizard with no rationale or a progress bar with no causal structure | Drop-off by step, transition errors, and time to complete |
| Preview, diff, and consequences | Supports verification before irreversible action | Publishing, settings, payments, mass changes, and AI generation | Preview, diff, affected objects, and rollback | A “Save” action with hidden consequences | Errors after action, reversals, and support requests |
| Decision view | Reduces analytics overload | Dashboards, reports, monitoring, and management panels | View organized for the decision with signal, deviation, cause, and options | Panel of metrics without decision support | Time to decide, misinterpretations, and unused metrics |
| Progressive disclosure by competence | Supports learning and model development | Professional tools, settings, developer tools, and analytics | Basic mode, access to details, and expert mode | Oversimplification or immediate exposure to full complexity | Novice errors and time to independent work |
| Handoff package | Preserves state across people and sessions | Teamwork, support, development, and legal or medical workflows | What was done, why, what remains unchecked, risks, and next step | Comment without status or grounds | Repeated clarifications and quality of continuation |
| Provenance strip | Helps calibrate trust | AI answers, reports, recommendations, and automated summaries | Sources, assumptions, confidence, date, and scope of use | A confident summary without grounds | Trust errors and proportion of recommendations verified |
| Recovery path | Lowers the cost of mistakes and fear of acting | Settings, mass operations, AI editing, and publishing | Undo, history, draft, safe mode, and a recovery point | Warnings with no real means of recovery | Share of safe rollbacks and reduction in abandoned actions |
| Controllable personalization | Preserves predictability of an adaptive interface | AI interfaces, recommenders, roles, and dashboards | Explanation of adaptation, manual settings, reset, and change log | Hidden changes to rules and priorities | Complaints about unpredictability and disabling personalization |
| Preserving accessible alternatives | Supports revision when conditions change | Long-lived decisions, handoff, and AI recommendations | Premises, grounds, verification status, return conditions, responsibility, and access | List of options with no way to recover their grounds and apply them | Recovery of grounds and application after conditions change, time, and full cost |

### 7.3. Anti-Pattern Catalog for Digital HND

Identify an anti-pattern by the cost it creates across the full cycle.

| Anti-pattern | How it appears | Hidden cognitive cost | Typical misleading rationale | Compensation |
|---|---|---|---|---|
| Clean but uninformative screen | Visually simple screen without state, reasons, or a next step | The user remembers the context or reconstructs the task | “It reduces noise” | State header, task brief, and next step |
| Forest of CTAs | Many equally prominent buttons and routes | Choosing becomes a separate task | “We give users freedom” | Set priorities, distinguish primary and secondary actions, and disclose by role |
| Hidden consequence | An action appears local and changes a wider part of the system | Late verification and rework | “It’s faster” | Preview, differences, affected objects, and rollback |
| Endless stream | Feed, notifications, or tasks without stopping points | Loss of closure and difficulty resuming | “Users are always up to date” | Digest, stopping points, and resume marker |
| Dashboard overload | Many metrics without a decision | The person looks for meaning instead of making a decision | “More data means more transparency” | Decision and role views, threshold signals |
| Maze of modals | A chain of popups, modals, or overlays without a stable map | Route and state are lost | “They’re quick clarifications” | Inline state, route map, and return point |
| Comment as handoff | Handoff through a free-form comment | The next participant reconstructs the grounds again | “The team will understand” | Handoff package with status, grounds, and risks |
| Confident AI summary | AI produces a polished answer without grounds | Greater false clarity and automation bias | “It’s shorter and clearer” | Sources, uncertainty, and verification tools |
| Silent personalization | Interface changes without explaining why | Lower predictability and trust | “We adapt to users” | Visible adaptation, settings, reset, and explanation of why an item appears |
| Decorative structure | Cards, tabs, or steps without state | The structure looks clear while failing to support action | “The interface is already structured” | Meaningful card fields, criteria, and next step |
| Notification fragmentation | Important signals scattered across channels | Context must be assembled from search and memory | “Push notifications speed up response” | Notification hierarchy, digest, and task-linked alerts |
| Validation after harm | The error appears after submission, saving, or publishing | Correction costs more than prevention | “The system still checks” | Pre-check, inline validation, and dry run |

### 7.4. Compensating Patterns for Legacy Systems and External SaaS

When the existing product has constraints, compare local compensation, a change in the way of working, and revision of the original requirements. Assess each option’s expected outcome, full cost, available resources, and required authority. Specify conditions for using and revising the compensation. If new information shows that original premises no longer apply, the team can revisit those premises before trying every local fix.

| Situation | Compensating pattern | What it adds | What to measure |
|---|---|---|---|
| Main screen cannot be changed | Context header or side note | Task status, goal, and next step | State errors and recovery time |
| SaaS route cannot be changed | External task checklist | Sequence of actions and completion criteria | Skipped steps and rework |
| Back-end logic is inaccessible | Handoff template | Grounds and risks of the handoff | Repeated clarifications |
| Data are scattered across systems | Consolidated object card | A shared representation of the object | Search time and number of transitions |
| AI is integrated as a black box | Provenance wrapper | Sources, assumptions, and confidence | Trust errors and proportion rechecked |
| Too many notifications | Digest layer | Priorities and periodic summary | Interruption rate and missed critical signals |
| Users have different skill levels | Role or skill presets | Different depths of disclosure | Novice errors and features disabled |
| High fear of mistakes | Safe mode and recovery point | Trial action and rollback | Share of completed actions and reversals |

Keep systemic defects visible when using a compensating pattern. Distinguish temporary compensation, a sufficient local measure, and a requirement for full redesign in the audit report.

### 7.5. Pattern Selection Matrix by Phase of the Digital Cycle

| Cycle phase | Main cost | Priority patterns | Anti-patterns to check |
|---|---|---|---|
| Entry | Understand the goal, object, and consequences | Context before action, state header | Clean but uninformative screen, forest of CTAs |
| Orientation | Recover state and route | Resume marker, route map, card of portable meaning | Maze of modals, decorative structure |
| Action | Execute without unnecessary switching | Action route, progressive disclosure | Notification fragmentation, dashboard overload |
| Verification | See consequences before committing | Preview and diff, pre-check, recovery path | Hidden consequence, validation after harm |
| Pause | Keep the working model recoverable | Pause point, digest, resume marker | Endless stream, no stopping point |
| Return | Resume quickly | Resume marker, state header, next step | Return to home page, loss of last state |
| Handoff | Preserve grounds and risks | Handoff package, card of portable meaning | Comment as handoff, scattered messages |
| AI-assisted work | Calibrate trust | Sources and verification tools | Confident AI summary, silent personalization |

### 7.6. Requirements for Including a Pattern in an HND Audit

To include a pattern in a digital application audit, answer four questions:

1. **Cycle phase.** Which phase of the digital cognitive cycle does it support?
2. **Cost reduction.** Which cost does it lower: entry, orientation, maintenance, verification, return, handoff, or rework?
3. **Risk of misuse.** When can it create an impression of convenience without producing the result?
4. **Measure.** Which immediate or delayed indicator should change after implementation?

Answers to only the first two questions make it a design hypothesis. Answers to all four make it a working HND pattern in the digital projection.

## 8. AI Supports in Digital Applications

Artificial intelligence (AI) can serve as a cognitive support when it reduces the cost of understanding, verification, context recovery, handoff, and decision-making. In digital HND, AI is part of the interface environment. Its outputs are objects of design and must have a status, source, scope of applicability, verification route, and means of rollback.

An AI support is useful if it helps people maintain their working model and act more responsibly. It becomes an anti-pattern if it accelerates generation while shifting costs to late verification, creating false clarity, concealing uncertainty, or encouraging automatic agreement with the system. One risk is a false horizon. The user feels ready to decide even though they have yet to assemble the grounds, establish applicability, and perform the check.

### 8.1. Functions of AI Supports in a Digital Product

| AI support function | What it does | Risk of poor design | Required interface support |
|---|---|---|---|
| Structuring | Groups data, topics, tasks, documents, and routes | Hides alternative groupings and grounds | Show the grouping criterion and let people reorganize |
| Calibration | Shows confidence, sources, limits, and assumptions | Creates false clarity | Distinguish fact, inference, assumption, and unknown |
| Verification | Helps find errors, contradictions, omissions, and risks | Substitutes an authoritative answer for a check | Provide verification tools, version comparison, and open questions |
| Recovery | Summarizes state, history, and next step | Simplifies until causal relationships are lost | Link the summary to original events and versions |
| Handoff | Assembles a package for another participant or later return | Conceals open risks | Include grounds, decisions, doubts, sources, and open questions |
| Action preparation | Drafts a message, change, request, command, or plan | Silently turns a recommendation into an action | Separate proposal, preview, approval, and execution |

### 8.2. AI Roles and Verification Requirements

The designations L1–L5 describe roles for AI: providing information, interpreting, supporting a choice, preparing an action, and executing it. Verification requirements depend on consequences of error, reversibility, scale, observability, and ability to intervene. The design team selects an oversight regime for each role. An information function can also require stronger verification if its output informs a consequential decision.

| AI role | Interface function | Examples | Verification supports |
|---|---|---|---|
| L1. Information support | Helps find, group, or summarize material | Search, summary, grouping by subject | Provenance strip, source link, and marker for incomplete information |
| L2. Interpretive support | Proposes meaning, priority, explanation, or a next step | Analytical summary, risk classification, route recommendation | Fact, inference, or hypothesis label, assumptions, alternatives, and confidence note |
| L3. Decision support | Influences user choice | Decision recommendation, scoring, triage, answer selection | Required verification, reasons for the recommendation, and comparison of options |
| L4. Action preparation | Drafts an action in the world | Email, request, change to settings, or instruction for an agent | Preview, version comparison, confirmation, change log, and rollback |
| L5. Execution or autonomous action | Acts for a user or organization | Automated sending, agent action, data change, or a financial or legal operation | Dedicated high-risk protocol, human approval, policy boundary, audit trail, and emergency stop |

For preparation and execution, also specify limits of authority, confirmation requirements, monitoring of consequences, and recovery procedures.

### 8.3. Trust and the Risk of Automatic Agreement

HND aims for calibrated trust in AI. Users must be able to tell when AI can accelerate work, when they need to verify the result themselves, and when they need an outside expert or should decline automation.

Main trust failures:

| Error | How it appears in the interface | HND compensation |
|---|---|---|
| Overtrust | A user accepts a confident answer without checking | Show grounds, unknowns, and alternatives. Require verification for costly actions. |
| Undertrust or disuse | The user ignores a useful AI support because it is opaque | Explain what AI does, the quality of sources, and its record of correct and incorrect outputs. |
| Automation bias | The AI recommendation becomes a hidden default decision | Remove automatic acceptance. Require active choice and verification of consequences. |
| Deskilling | The user loses the skill of verifying independently | Preserve learning prompts, explanations of criteria, and a “show how to check” mode. |
| Silent personalization | The system adapts outputs to the user without a visible trace | Indicate personalization, data used, and how to turn it off. |
| Appearance of authority | The interface presents a probabilistic inference as settled knowledge | Mark inference status and degree of uncertainty. |

As the cost of error rises, the interface must make verifiable grounds more visible. Apparent confidence has less weight in the decision.

### 8.4. Provenance, Explainability, and Scope of Applicability

In the digital HND projection, provenance lets users recover the path from source material to conclusion and see where the system moved from data to interpretation.

An AI interface needs to distinguish three layers of grounds:

| Layer of grounds | Meaning | Risk of conflation |
|---|---|---|
| Factual anchors | Source passages, data, documents, events, or observations that can be revisited | A conclusion appears to be a fact |
| Proxy signals | Indirect indicators used to assess state, risk, or effect | Proxies are read as direct evidence |
| Model synthesis | An interpretation, generalization, or conclusion assembled from facts, proxies, and assumptions | Fluent synthesis conceals uncertainty |

Minimum provenance strip for an AI output:

| Element | What it shows | Purpose |
|---|---|---|
| Source package | Documents, data, messages, and events underlying the output | Access to the primary material |
| Output status | Draft, hypothesis, recommendation, verified conclusion, or action | Reduces the risk of conflating statuses |
| Assumptions | Premises on which the output may depend | Exposes the underlying reasoning model |
| Uncertainty note | What is unknown, where the data are incomplete, and where an expert is needed | Protects against false clarity |
| Currency | Source dates and time of generation | Prevents reliance on a stale output |
| Version and diff | Changes since the previous version | Supports verification and rollback |
| Personalization marker | User data or settings that influenced the response | Makes adaptation transparent |
| Action boundary | What AI can suggest, prepare, or carry out | Preserves human agency and user responsibility |

Design explainability for the task. A quick search can be served by identifying the source and ranking criterion. A consequential decision requires key factors, alternatives, weaknesses, and a route to verification.

### 8.5. Verification, Rollback, and Error Handling

Design the AI interface on the assumption that errors will occur. Build in verification, correction, and rollback before deploying an AI feature.

Minimum verification tools:

1. **Compare against the source.** Open source passages, data, or messages.
2. **Show a diff.** See what AI changed, shortened, added, or removed.
3. **Flag an error.** Classify it by fact, inference, tone, omission, risk, or relevance.
4. **Request an alternative.** Obtain another grouping, route, explanation, or decision.
5. **Escalate.** Hand the case to a person, expert, or process owner.
6. **Roll back.** Restore a prior version, state, setting, or action.
7. **Retain the correction.** Record it as a rule if it is stable and safe to reuse.

Users must oversee how corrections are retained to prevent covert personalization. Users must be able to see which corrections became persistent behavior rules for the interface.

### 8.6. AI in Context Recovery and State Handoff

A particularly valuable AI function in HND is helping people recover a working model. AI can assemble task state, decision history, open questions, risks, and next steps. A summary is useful when it preserves the relationships that explain the state.

Structure of an AI-prepared handoff package:

| Handoff block | Content | Quality check |
|---|---|---|
| Current state | Where the task stands now | Can the recipient continue without rereading the entire history? |
| Decision trail | Which decisions were made and why | Are the grounds, authors, and versions visible? |
| Open questions | What is still open | Are uncertainties still identifiable as open? |
| Risk list | Where errors, conflicts, or context losses can arise | Is someone responsible for verification? |
| Source anchors | Links to source passages | Can the summary be verified? |
| Next action | Immediate next step and completion criterion | Are action, recommendation, and assumption distinct? |

A fluent handoff summary that loses grounds and branches increases the risk of later error. Preserving state, decisions, uncertainties, and sources lowers the cost of resumption and handoff.

### 8.7. Measures for Verifying an AI Interface

AI-interface verification is complete only when supported by metrics. Immediate subjective usefulness is insufficient on its own.

| Measure | What it measures | Risk it reveals |
|---|---|---|
| AI verification time | Time spent checking an AI output | Late cost of a convenient answer |
| Source return rate | How often users revisit the source | Incomplete provenance or expensive trust calibration |
| Correction rate | How many AI outputs are corrected | Quality of calibration and verification tools |
| Override rate | How often users reject a recommendation | Overtrust, undertrust, or poor relevance |
| False clarity incidents | Cases in which users thought they understood a conclusion and made a mistake | False clarity and the appearance of authority |
| AI-induced rework | Repeated work due to an AI summary, recommendation, or action | Cost shifted to a later stage |
| Provenance completeness | Share of AI outputs with sources, status, assumptions, and currency | Maturity of interface provenance |
| Review completion | Share of outputs with a high cost of error that passed mandatory review | Compliance with the specified verification regime for each AI role |
| Rollback success | Whether the earlier state can be restored after an error | Ability to manage consequences |
| Calibration accuracy | How accurately users judge reliability of an AI output | Appropriately calibrated trust |

### 8.8. Checking an AI Feature Before Its Inclusion in a Product

To check whether an AI feature is compatible with the digital HND projection, answer eight questions:

1. **Role.** Does AI inform, interpret, recommend, prepare an action, or execute it?
2. **Cost of error.** What happens if someone trusts a wrong conclusion?
3. **Provenance.** Are sources, currency, output status, assumptions, and scope visible?
4. **Verification.** Is there a route to check, reject, correct, and escalate?
5. **Rollback.** Can people return to the previous version, state, or decision?
6. **Calibration.** Does the interface help people trust AI to the extent warranted by the task?
7. **Measures.** Which immediate and delayed measures will show the effect?
8. **Human agency.** Can participants check grounds, contribute their own observations, propose alternatives, and initiate revision? Do they have the necessary access, time, and authority?

If only the role of AI and the cost of error have been established, the feature remains an experimental support. Once it has been checked against all eight questions, it can be included in the HND audit as a working design pattern for an AI interface.

## 9. Metrics and Effect Verification

Clicks, time to action, conversion, completion rate, and satisfaction indicate local convenience. Check additional measures to see whether costs shift to later stages.

Minimum domain measures:

| Measure | What it measures | Purpose |
|---|---|---|
| Context recovery cost | Time and effort of returning after an interruption | Reveals the actual cost of switching |
| Reentry time | Time to productive continuation | Checks resumption |
| Number of acts of interpretation | Frequency of interpretation operations in a given scenario | Identifies repeated processing |
| Number of meaningful choices | Decisions required for one meaningful outcome | Assess load and fatigue separately |
| Calibration accuracy | How accurately users judge their understanding and an answer’s status | Guards against false clarity |
| Handoff package quality | How readily work continues when role, channel, or executor changes | Makes the cost of context transfer visible |
| Burden of late verification | Effort needed to check a convenient answer | Reveals when costs move downstream |
| Data-to-decision ratio | Number of actions required to use data as grounds for a decision | Useful for dashboards and analytics |
| Amount of rework | Actions repeated due to misunderstanding or loss of state | Connects UX with performance |
| Attention residue | How much attention the product retains after exit | Important for media and social interfaces |
| Cost of revision | Detecting a change, recovering grounds, comparing, learning, and switching | Allows comparison of ways to make a change |
| Availability of alternatives | Whether an approach can be found, verified, and applied with existing resources and authority | Shows whether the reserve is usable |

Assess the effect by attainment of the required quality and full cost over a defined horizon. Account separately for preparation, learning, execution, verification, correction, handoff, maintenance, and transition to another approach. Set acceptable time costs and unacceptable deteriorations before the test.

Longer verification times or a higher number of detected errors may accompany better oversight. Assess these changes alongside the quality of the outcome, missed errors, and subsequent work. Keep the distribution of costs across participants visible.

### 9.1. Immediate and Delayed Effects

| Type of effect | What is apparent early | What to verify later |
|---|---|---|
| Task entry | Faster start | Whether errors of understanding increased |
| Resumption | Faster return | Whether the quality of continuation declined |
| AI summary | Less reading time | Outcome quality, missed errors, verification, correction, and rework |
| Dashboard | Faster review of metrics | Whether making the decision became easier |
| Context handoff | Fewer messages | Whether another participant can continue without clarification |
| Notifications | More responses | Whether switching cost increased |

Minimum verification sequence:

```text
before the change → pilot → immediate proxy signals → delayed effects → scaling decision
```

Immediate proxy signals include recovery time, number of switches, number of clarifications, and state errors. Delayed effects include rework, decision quality, durability of independent iteration, reduced overload, and improved performance.

| Verification stage | What is recorded |
|---|---|
| First attainment of sufficiency | Whether the result meets predefined requirements in the initial conditions |
| Sustained maintenance | Whether the requirements are met over the stated period and range of conditions |
| Recovery | Detection of changed conditions and application of a suitable approach |

Test failure of external support separately from loss of applicability of the prior decision while support remains operational. For the latter case, record detection of the change, availability of alternatives, level of revision selected, transition time, full costs, and quality of the recovered outcome.

## 10. Short HND Audit Protocol for a Digital Application

A digital HND audit checks interface usability and the cost of the full digital cycle.

1. Describe the user, role, domain, task, cost of error, frequency of use, and competence.
2. Map screens and scenarios across the cycle: entry, recovery, understanding, action, verification, recording, pausing, handoff, and return.
3. Locate losses of context, including where the user rebuilds meaning, state, grounds, or the route.
4. Check contextual, structural, domain, verification, temporal, regulatory, social, and provenance supports.
5. Distinguish the screen, card, route, and interface layers. Identify where costs arise and which level requires change.
6. Identify anti-patterns: extra switching, hidden grounds, noise, endless streams, costly exit, false observability, and AI summaries without provenance.
7. Check AI supports against the AI-interface requirements: AI role, risk, source, output status, assumptions, verification, rollback, applicability, risk of false clarity, and human agency.
8. Map the improvements: cost to reduce, pattern to use, and measure to verify.
9. Design before-and-after verification using immediate proxies, delayed effects, outcome quality, load, and rework.
10. Check whether a participant’s material local observation can influence the decision and whether the necessary grounds, time, and authority are available.
11. Recover the grounds of an approach previously set aside and assess its applicability and transition feasibility.
12. Test support failure separately from changed conditions with support still operational. Record attainment of sufficiency, sustained maintenance, and recovery.

Minimum audit outputs:

| Audit output | Content |
|---|---|
| Cognitive cycle map | Where the user enters, acts, verifies, pauses, and returns |
| Context recovery map | Where goal, state, grounds, history, and the next step are lost |
| Cost map | Where switching, recovery, conversion of data into meaning, and late verification become more expensive |
| Support map | Which supports exist and which are missing |
| Anti-pattern map | Which decisions create hidden cost |
| Map of interface levels | Screen, card, route, layers, state, and context handoff |
| Improvement map | What to change, the reason, and expected effect |
| Verification plan | First attainment of sufficiency, maintenance, and recovery, with human agency, quality, time, and full cost |

Choose two similar cases that require different decisions. Check whether the user can see the condition that distinguishes them before confirming an action and can recover it when returning to the task.

## Appendix A. Map of Design Requirements

| Design task | Sections |
|---|---|
| Full cost of the digital cycle | 0–2, 9 |
| Context recovery and handoff | 3 |
| Screen, card, route, and interface layers | 4 |
| Supports, patterns, and conditions for compensation | 5–7 |
| AI roles, grounds, and verification | 8 |
| Effect verification and recovery of outcomes | 9 |
| Audit of a digital solution | 10, Appendix C |

## Appendix B. Map of Supporting References

References are grouped by design function. For each use, verify what the source supports, its fit with the task, and limits on transfer.

| Design function | References | Role in verification |
|---|---|---|
| Usability, quality, and accessibility | ISO 9241-11:2018 · ISO/IEC 25010:2023 · W3C WCAG 2.2 · Brooke (1996), SUS · Lewis et al. (2013), UMUX-LITE | Quality concepts, requirements, and measurement instruments |
| Workload | ISO 10075-2:2024 · ISO 10075-3:2004 · NASA Task Load Index | Principles for designing and assessing workload |
| Context recovery and interruptions | Mark, González & Harris (2005) · Czerwinski, Horvitz & Wilhite (2004) · Trafton & Monk (2007) · Mark, Gudith & Klocke (2008) · Nielsen Norman Group materials on information foraging | Mechanisms of switching and recovery, and conditions of navigation |
| Manipulative interfaces | Mathur et al. (2019) · Mathur, Mayer & Kshirsagar (2021) · FTC (2022) · EDPB Guidelines 03/2022 | Signs and risks of manipulative design |
| External memory supports and processing fluency | Alter & Oppenheimer (2009) · Reber, Schwarz & Winkielman (2004) · Risko & Gilbert (2016) | Mechanisms of offloading, perceived ease, and metacognitive assessment |
| AI interaction and trust | Parasuraman & Riley (1997) · Lee & See (2004) · Endsley (2017) · Amershi et al. (2019) · Microsoft HAX Toolkit · Google People + AI Guidebook · EU HLEG (2019) | Roles of automation, conditions for appropriate trust, and design guidance |
| AI risk | NIST AI RMF 1.0 · ISO/IEC 23894:2023 · NIST AI 600-1 (2024) | Assessment of consequences, verification regimes, and recovery |
| Explainability and verifiability | Hoffman et al., work on metrics for explainable AI · Doshi-Velez & Kim (2017) · Ribeiro, Singh & Guestrin (2016) | Recovering grounds, interpreting outputs, and verifying conclusions |

For an AI interface, consider consequences of error, trust calibration, output provenance, verification, rollback, and delayed effects together.

## Appendix C. Short Digital HND Checklist

| Question | Area to verify |
|---|---|
| Can users tell where they are and why the current screen is needed? | Context |
| Can they recover what was done and why? | State and history |
| Can they see what changed since the last entry? | Resumption |
| Are verification criteria available before irreversible action? | Verification |
| Can users return after a pause without fully reconstructing the task? | Context recovery |
| Can a task be handed off with its grounds intact? | Context handoff |
| Are screen, card, route, and verification layer distinct? | Interface architecture |
| Does the product avoid unnecessary switching by default? | Attention regulation |
| Is any late verification made visible alongside a convenient answer? | Verification burden |
| Does AI show sources, assumptions, and scope? | Provenance and calibration |
| Does the full cost of the cycle fall beyond the first click? | HND performance |
| Does each pattern specify its cycle phase, cost reduced, risk of misuse, and measure? | Conditions for admitting a pattern |
| Are a complete HND pattern, a temporary compensation, and the need for full redesign distinguished? | Improvement decision |
| Can a participant’s local observation change a decision or receive a reasoned response? | Functional human agency |
| Can people find an alternative, recover its grounds, and use it when conditions change? | Availability of the reserve |
| Are the resources and authority sufficient for the selected level of revision? | Transition feasibility |
| Is a sufficient outcome recovered after conditions change while support still works? | Stability and adaptability |
| Is the distinguishing condition visible before the user confirms an action? Can the user recover it after opening the details or returning to the task? | Visibility of the condition before the choice and after a return |

## Appendix D. Applying the Digital Projection

The digital projection connects HND design requirements to the interface, digital workflow, and verification of the result. In a local application, the team chooses a scenario, specifies conditions and constraints, compares options, and checks full cost, human agency, sustained maintenance, and recovery of the outcome.

## Appendix E. Digital Design Terms

| Term | Meaning in the digital projection |
|---|---|
| Full cognitive cycle | Path from entering a task through verification, handoff, and continuation |
| Cognitive cost | Cost of cognitive work across the full cycle |
| Handoff of context and state | Transfer of the grounds, current state, and conditions for continuing |
| Resumption | Recovery of context and verification of the earlier decision’s applicability |
| Review | Examination of grounds, consequences, and conformance to requirements |
| Rollback | Return to an earlier state after a change |
| Checkpoint (gate) | Verification of conditions for a decision about further action |
| Provenance | Origin of data, interpretations, and decisions |
