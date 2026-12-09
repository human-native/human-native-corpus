---
version: "1.0"
---

# CgX Schema

## 1. Subject, Purpose, and Scope

CgX Schema (CgXS) defines a general model of the entities in an information context, the cognitive functions they serve, and the relationships among them. It makes it possible to establish what is presented, what the element refers to, what work it supports in the current episode, and what relationships are required for understanding or action. The same distinctions are represented explicitly in a machine-readable form.

An information context includes content, specific presentations of that content, references to subject objects, functional groups, conditions, states, and available next steps. The context is considered in relation to a person and their task. The same phrase can serve as the main answer, a reminder, a condition for a decision, or a report of an outcome. The function is determined from the content and relationships in the situation and then assigned to a specific occurrence.

### 1.1. The General Model and Its Applications

| Area of description | Main question | Outcome |
| --- | --- | --- |
| Entities | What is presented, and what retains its identity? | The subject object, content, occurrence, element type, and presentation are distinguished |
| Cognitive functions | What human work does the element support? | The function is linked to the task, the intended recipient, and the conditions |
| Relationships | What does the element refer to, and what does its meaning depend on? | Composition, membership, clarification, condition, action, and state are made explicit |
| Machine-readable record | How can the distinctions be retained for analysis and transformation? | Addressable entities, function assignments, and typed relationships |

Functional composition is part of the model. It specifies the constituent elements and their relationships, including what makes up a whole, what has priority in the task, and what must be available before a decision that depends on it. Applied systems determine how to express these relationships in specific media. They can use the common language of functions to develop their own methodologies for presentation, visual conventions, and identity.

For example, a context label before a heading identifies the subject domain and helps the reader recover the expected reading context. Consistent use also helps readers orient themselves in a stream of materials. These functions hold across differences in typography, placement, or spoken delivery. The applied system determines the specific visual expression.

### 1.2. Explanatory Foundations

Think Horizons Model: Integrated Operational Model of Thinking (THM) treats thinking in terms of building, maintaining, testing, and updating a working model. External signs help people select relevant features, recover context, coordinate, and carry the state of their work forward. CgXS uses these explanations to distinguish the functions of information elements. See THM, §§4–6, 14.8, and 17.4.

Domain Modeling Framework (DMF) provides a basis for modeling a domain and making its relationships recoverable. CgXS preserves the distinction between domain content and its specific presentation. A change in wording, channel, or scale should preserve the source, conditions of applicability, and status of a claim unless a change is made explicit.

A function assignment is a testable description. The label “help recall” records the work the element is expected to support. Determining whether the element helps recover meaning requires testing it in the relevant task. Likewise, making a record accessible to AI enables a comparative test of interpretation accuracy. Any increase in accuracy must be established by the test.

### 1.3. Scope of Responsibility

Information architecture (IA) defines the questions addressed by a body of information, the coverage and depth of their treatment, the boundaries of units of meaning, and the routes between them. CgXS takes this context and describes the entities, functions, and relationships within a unit, including explicit references to other units.

Domain sources are responsible for the facts reported. The executing system or the person performing a manual operation determines its actual outcome. The presentation communicates the known state, identifies the object, and gives the basis for treating the state as current.

```mermaid
flowchart TD
    F["Cognitive and domain foundations"] --> S["CgXS: entities, functions, and relationships"]
    I["IA: question, content, and route"] --> C["Description of the specific context"]
    S --> C
    C --> P["Applied presentation system"]
    C --> M["Machine-readable record"]
    P --> H["Presentation to a person"]
    M --> A["Analysis and transformation"]
```

The model applies to documents, books, posters, event posters, business cards, signs, billboards, presentations, and digital interfaces. The unit of application is a functionally connected context. A page can contain several such contexts, and a context can have several presentations.

### 1.4. Document Structure

§2 defines the entities and §3 defines the cognitive functions. §§4–5 explain context, relationships, and functional composition. §6 connects the concepts with element names. §§7–8 cover actions, states, and the preservation of functions across presentations. §9 defines the machine-readable model and §10 covers application and verification. The appendices contain a worked example and the formal grammar.

## 2. Core Entities

CgXS distinguishes the subject of the work, the content about it, and the specific presentation of that content. The identity of a subject object makes it possible to associate several messages with the same object. The identity of a content unit makes it possible to preserve its source and condition on reuse. An occurrence records the position, task, and function of a specific presentation.

### 2.1. Components of the Model

| Entity | Definition | Example |
| --- | --- | --- |
| Subject object | What is reported on, selected, changed, or verified | A repair request, a file version, an event |
| Content unit | An addressable fact, rule, claim, question, or explanation with provenance and status | The condition under which the price is confirmed after diagnosis |
| Element type | A defined way of presenting something to serve a function | Kicker, Caption, Step, Button |
| Occurrence | A specific use of an element in a task and context | A condition next to the entry point for a service request |
| Function assignment | The link between an occurrence and the human work it supports | Help check whether an offer applies |
| Functional group | A set of parts with a shared subject or joint task | A parameter value and its explanation |
| Composite element | A functional unit with a defined set of parts and relationships | A field comprising a label, the current value, a means of editing it, and an explanation |
| Presentation | An expression of entities and relationships in a medium under specified conditions | A page, a printed guide, or a spoken description |
| Evidence | An addressable basis for what is known about content, a state, or the result of a check | The source of a rule or acknowledgment that a version has been received |

An element type belongs to the vocabulary. An occurrence belongs to a specific piece of material. A type can serve several functions, and several types can support the same function. Heading can name a topic or present a conclusion. An image of a subject can support initial recognition in one task and provide a basis for comparison in another.

### 2.2. Content and Its Uses

The rule “the price is confirmed after diagnosis” can appear in a short answer, a service description, and a guide that people read before contacting the service. The rule has a common source. Each occurrence has its own position, intended recipient, and function. Changing the rule requires reviewing the domain content and dependent occurrences. Changing the function of a specific presentation requires checking its context and relationships.

```mermaid
flowchart LR
    O["Subject object"] --> C["Content with a source"]
    C --> A["Occurrence in a short answer"]
    C --> B["Occurrence in a guide"]
    T["Task and intended recipient"] --> A
    T --> B
    A --> R["Function assignment"]
    A --> G["Group and relationships"]
    A --> P["Presentation"]
```

A matching number, identical wording, or visual similarity is insufficient to establish identity. The same date can refer to different events. The same “done” label can mean that data entry is complete or that an operation has been performed. Matching requires the subject, meaning, and scope of applicability.

### 2.3. Groups and Composite Elements

A group records membership or a shared function. A composite element also has a defined set of functional parts. A field label identifies the parameter, the value presents its known state, the input control allows changes, and the explanation specifies conditions or format. Together they make it possible to understand what has been set and how it can be changed.

Each part keeps its own function. A primary action inside a supporting group still serves as an action. An additional technical wrapper has no independent cognitive function. The record distinguishes functional parts from structures required by a particular implementation.

A label can sit outside the visual boundary of the object it labels and still refer explicitly to that object. Conversely, two parts that are close together may simply be adjacent in the layout. Definition and relationship establish membership. The presentation is where the expression of that membership is checked.

### 2.4. Value, State, and Message

A value is associated with a property of an object and has a source. A state characterizes the object at a specified time or in a specified version. A state indicator communicates what is known to the intended recipient. A message about a change links an event to the object and the operation.

For a request, the entered phone number, the “submitted” state, the text label for that state, and the acknowledgment of receipt are distinct. Each entity can be recorded separately. A message reporting an outcome represents that outcome. Its currency depends on the source and on whether the evidence still applies.

### 2.5. Status of a Definition and Scope of an Inference

An entity definition establishes how to recognize the entity in the model. A function assignment records the work it is expected to support. Evidence from a check applies to a specific scenario. Content, a hypothesis about the effect, and an observation are therefore stored separately. This distinction still holds when all three are expressed in similar language.

## 3. Cognitive Functions of Elements

A cognitive role describes the work an element helps a person complete in a specific task. An occurrence can have several roles if each has a separately testable outcome. For example, a kicker helps interpret a heading and find the relevant subject area when scanning a stream of material. The element’s form, position, and mode of interaction are described separately. The mechanism and actual effect each require verification.

#### Entry, Context, and Attention

| Role | Scope and testable outcome | Print or physical practice | Digital practice |
| --- | --- | --- | --- |
| **1. Recognize the subject** | Establish which object, event, person, or option is meant and distinguish it from similar ones. | An event name and portrait on a poster, or a name and title on a business card. | GOV.UK [Heading](https://design-system.service.gov.uk/styles/headings/), or the heading and image in a USWDS [Card](https://designsystem.digital.gov/components/card/). |
| **2. Activate context** | Bring to mind the relevant knowledge or expectations needed to interpret the next element. | A “Diagnosis” kicker establishes the domain for the heading “What affects turnaround time.” The date on a poster brings schedules and plans to mind. | The Guardian’s [Kicker](https://design.theguardian.com/) and Visa’s [Overline / Eyebrow](https://design.visa.com/base-elements/typography/usage/). |
| **3. Find one’s bearings** | Locate oneself in a structure, topic, place, time, or process, distinguish nearby areas, and find the relevant one. | Recurring kickers, a table of contents, running heads, a “You are here” map, or dates in a program. | EPUB [Table of contents and Page list](https://www.w3.org/TR/epub-33/#sec-nav), or USWDS [Step indicator](https://designsystem.digital.gov/components/step-indicator/). |
| **4. Direct attention** | Notice the relevant feature, change, or condition among nearby signals. | A billboard’s main image, a pointer to a detail in a diagram, or a highlighted warning on a poster. | Apple Books [Line Guide](https://support.apple.com/en-asia/guide/iphone/iphc1af7c57/ios), or USWDS [Alert](https://designsystem.digital.gov/components/alert/). |
| **5. Show why to continue** | Relate the next passage or step to one’s goal and understand what it offers. | A chapter preview or a poster describing the benefits of taking part. | [Standfirst](https://design.theguardian.com/), [Lead](https://designsystem.digital.gov/documentation/settings/), or Short description when they communicate a benefit or outcome. |

#### Content and the Working Model

| Role | Scope and testable outcome | Print or physical practice | Digital practice |
| --- | --- | --- | --- |
| **6. Present the main answer** | Obtain a claim or a direct answer to the question addressed by the unit. | A declarative heading or a highlighted claim on a scientific poster. | [Headline](https://design.theguardian.com/) or [Summary box](https://designsystem.digital.gov/components/summary-box/) when it states the answer. |
| **7. Condense content** | Recover the central point and an essential condition from a shorter version of fuller material. | A chapter summary, an abstract, or the conclusions of a scientific poster. | Summary box or [Short description](https://docs.oasis-open.org/dita/dita/v1.3/csd01/part2-tech-content/dita-v1.3-csd01-part2-tech-content.pdf) when it preserves the meaning of the full version. |
| **8. Show structure and relationships** | See what belongs together, which parts make up the whole, and the order in which they are connected. | Section labels, a legend, pointers on a diagram, or the grouping of materials on an exhibition poster. | GOV.UK [Summary card](https://design-system.service.gov.uk/components/summary-list/) or USWDS [Process list](https://designsystem.digital.gov/components/process-list/). |
| **9. Explain** | State how a phenomenon works, why an outcome occurs, or what changes under a different condition. | An explanatory diagram, a caption for a detail, or a worked example in a book. | DITA [Example](https://docs.oasis-open.org/dita/dita/v1.3/csd01/part2-tech-content/dita-v1.3-csd01-part2-tech-content.pdf) or an explanation in GOV.UK [Details](https://design-system.service.gov.uk/components/details/). |
| **10. Compare** | Compare objects on a common basis and identify the difference. | A specifications table in a catalog or a grid of dates and venues in a festival program. | USWDS [Table](https://designsystem.digital.gov/components/table/) and [Data visualizations](https://designsystem.digital.gov/components/data-visualizations/), or configuration columns in [Apple Compare](https://www.apple.com/mac/compare/). |
| **11. Present the basis** | Establish which source, observation, measurement, or version supports a particular conclusion. | A bibliographic citation with a page number beside a claim, the data source below a chart, or the number of the edition used. | A source reference in a [DITA](https://docs.oasis-open.org/dita/dita/v1.3/csd01/part2-tech-content/dita-v1.3-csd01-part2-tech-content.pdf) note, a [cross-reference](https://learn.microsoft.com/en-us/office/vba/api/word.range.insertcrossreference) in Word, or a link to the source of a visualization. |

#### Checking, Choosing, and Acting

| Role | Scope and testable outcome | Print or physical practice | Digital practice |
| --- | --- | --- | --- |
| **12. Provide a way to verify** | Enable someone to check a source, applicability, entered data, or their own understanding. Specify what to check. | A cross-reference, a checklist, or a question with an answer key. | GOV.UK [Check answers](https://design-system.service.gov.uk/patterns/check-answers/), Moodle [Check](https://docs.moodle.org/405/en/Question_behaviours), or an interactive link to a source. |
| **13. Support a decision** | Show the criterion, prerequisite, consequences, and how to change the choice before committing. | A condition of participation on a poster, a warning in instructions, or an eligibility table. | Prerequisite in DITA, and GOV.UK [Warning text](https://design-system.service.gov.uk/components/warning-text/) and [Check a service is suitable](https://design-system.service.gov.uk/patterns/check-a-service-is-suitable/). |
| **14. Enable action** | Offer an accessible way to initiate a transition or operation with a clear purpose. | A page number, an exit sign, a QR code on a poster, a phone number on a business card, or a short address on a billboard. | [Link](https://www.w3.org/WAI/ARIA/apg/patterns/link/), [Button](https://www.w3.org/WAI/ARIA/apg/patterns/button/), or Filter chip or Assist chip in [Material 3](https://developer.android.com/develop/ui/compose/components/chip). |
| **15. Communicate a state or outcome** | Help establish what is happening or has happened to a specific object. Distinguish waiting, partial completion, completion, and error. | A platform sign confirms a location. A ticket or receipt records the outcome of an operation. | [Status message](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html), GOV.UK [Confirmation page](https://design-system.service.gov.uk/patterns/confirmation-pages/), or USWDS Success alert. |
| **16. Help correct an error** | Identify where a failure occurred, what to change, and how to retry. | An explanation of a common error with a corrected example, or a branch in instructions for handling an exception. | GOV.UK [Error message](https://design-system.service.gov.uk/components/error-message/) and [Error summary](https://design-system.service.gov.uk/components/error-summary/), or Hint and Try again in Moodle. |
| **17. Enable application of knowledge** | Provide a task that applies a principle under changed conditions, together with a basis for feedback. | A transfer problem in a textbook, a worksheet exercise, or a case with a worked analysis. | Learning activity in [DITA](https://docs.oasis-open.org/dita/v1.2/cs01/spec/common/learning_training_elements_topics_other.html), or a Moodle [Quiz](https://docs.moodle.org/405/en/Question_behaviours) with feedback or repeat attempts. |
| **18. Support self-regulation** | Let someone judge the required effort and choose the scope, depth, pace, or when to pause. | A lesson’s estimated duration and difficulty, a “you can stop here” marker, or an optional branch in a reading route. | Medium [Read time](https://help.medium.com/hc/en-us/articles/214991667-Read-time), GOV.UK Details, or pause and replay in a [media player](https://www.w3.org/WAI/media/av/player/). |

#### Memory, Resumption, and Handoff

| Role | Scope and testable outcome | Print or physical practice | Digital practice |
| --- | --- | --- | --- |
| **19. Help recall meaning** | Use a cue to recall a specific claim or relationship. Recognition of the image itself is checked separately. | A key phrase repeated at the end of a chapter or an image on a poster associated with a specific conclusion. | Restating a claim in a Summary box, or an associated passage in [Bookmarks & Highlights](https://support.apple.com/en-kw/guide/iphone/iph17bf340c1/27/ios/27). |
| **20. Recover the state of the work** | After a break, determine what has been done, what remains open, and where to resume. A bookmark that only returns to a page serves an orientation function. | A marked checklist, a note on the step where work stopped, or a marker for an unconfirmed condition. | A GOV.UK [Task list](https://design-system.service.gov.uk/components/task-list/) with statuses, or SAP Fiori [Draft Handling](https://www.sap.com/design-system/fiori-design-web/v1-151/foundations/best-practices/global-patterns/draft-handling) with the ability to resume. |
| **21. Record a trace of the work** | Leave an addressable record of a decision, a basis, a state, or an open question for later use. | A marginal note, a planner entry, or a decision log. | Add Note in Apple Books, Draft in SAP Fiori, or an entry via a GitHub [Issue form](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms). |
| **22. Hand off the state of the work** | Enable the recipient to recover the task, the last confirmed state, the open conditions, and responsibility for the next step. | A handoff card, a handoff sheet, or a cover note. | An Issue form conveys structured context, and an [Assignee](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/assigning-issues-and-pull-requests-to-other-github-users) shows who is responsible. The recipient has access to a usable trace of the work. |

The roles describe what a specific occurrence is intended to do in the current task. They relate the element to recognition, building a working model, choosing, acting, self-regulation, memory, and handoff. Each assigned role records an intended recipient, a subject, and an expected testable outcome.

In the formal record, R01–R22 correspond to the numbered definitions in this section. An occurrence has multiple assignments when it supports multiple operations. The size of the effect and the accuracy of the content require separate verification.

### 3.1. Function Assignment

The table numbering provides stable identifiers R01–R22. R01 corresponds to role 1 and R22 to role 22. The identifier refers to the definition of the function. A specific assignment also records the task, intended recipient, subject, purpose of the occurrence, and verification status.

A function follows this chain: available cue → relationship to the task and subject → work the person can perform. For a context label, this means bringing the subject area to mind and preparing the reader to understand the heading. Repeating the label across a stream of material also supports orientation. An event date brings the schedule to mind and connects the event with the person’s plans. A context coordinate and a conclusion about meaning remain separate assignments.

| Distinction | Implication for the description |
| --- | --- |
| Type and function | A type can have different assignments depending on context |
| Function and implementation | An assignment can be expressed in different accessible ways |
| Primary and accompanying functions | Each material assignment is recorded separately |
| Intention and effect | Expected work and demonstrated outcomes carry different statuses |
| Working with support and mastering a method | Distinguish a correct response with an available cue from transfer of the method |

### 3.2. Combinations and Conflicts

Functions can complement each other. A table of contents shows structure, helps the reader find their bearings, and provides a route to the relevant part. A chip can indicate a selected value, support comparison, and provide a removal action. Each assignment retains its intended recipient, subject, and condition.

Functions can also conflict. An element may attract attention and draw it away from an essential condition. A short summary can make entry easier while losing a limit on applicability. A reminder can support execution and prevent assessment of independent recovery. The model records both assignments and the task against which the outcome is evaluated.

### 3.3. Coverage of the Function Set

The set of twenty-two functions establishes the distinctions used in this model. A new component, a different name, or an additional part in a composite element is insufficient grounds for adding a function. First check whether an existing assignment or combination describes the observed work.

A new function requires a distinct operation, a boundary separating it from neighboring roles, and an example in which the previous description loses an essential distinction. A change to the definition requires grounds beyond a single implementation. Retain the source, reasoning, and scope of applicability.

## 4. Context and Relationships

A relationship links specific entities and establishes how to interpret the connection. Co-location, similarity of form, and identical wording can aid recognition. Establishing membership in a subject or a causal link requires separate grounds. CgXS distinguishes the described relationship, how it is presented, and what people are observed to understand.

### 4.1. Types of Context

| Context | What is defined | Example |
| --- | --- | --- |
| Subject domain | What the material is about and which concepts and distinctions matter | A schedule, diagnosis, or file preparation |
| Task | Who is working, what question they are addressing, and what outcome they expect | Check whether a service applies before getting in touch |
| Functional membership | Which parts belong together in relation to the same object or action | A field name, its value, and an explanation |
| Conditions of presentation | Which cues are available in the channel, time, and situation | A printed guide, spoken delivery, or a brief encounter with a poster |

A context label can bring a subject domain to mind without listing every prerequisite for the task. Group context connects the parts of a functional whole. Conditions of presentation determine which cues are available. These senses of “context” are recorded with an explicit type.

Entity addresses establish the scope of a context. Nesting one group within another does not assign the same functions or significance to every part. When transforming material, check which relationships remain explicit, which are assumed, and which need clarification.

### 4.2. Relationship Vocabulary

| Relationship | Participants and meaning | Essential distinction |
| --- | --- | --- |
| part_of | An occurrence or group is a functional part of a group or composite element | A technical wrapper is insufficient to establish functional composition |
| labels | An occurrence names an object, value, state, action, or group | The label must have a specified target |
| describes | Content or an occurrence characterizes a specified object | The description and the object remain distinct |
| represents | An occurrence presents content, an object, a value, or a state | The presentation preserves the provenance of what it represents |
| value_of | A value is associated with a property of an object | Equal numbers can belong to different properties |
| controls | An occurrence provides access to an action | Execution requires confirmation beyond the presence of a trigger |
| indicates_state_of | An occurrence denotes a recorded state | Currency depends on the object, version, and source |
| reports | An occurrence communicates a specified event | The message and event have distinct identities |
| context_for | A context or context label sets the scope for interpreting part of the material | The scope and the resulting interpretation remain distinct |
| caption_of | A caption refers to a specified object presented or to part of it | Proximity to another image does not change the target of the relationship |
| explains | Content or an occurrence clarifies other content | The explanation preserves the subject and conditions of what it explains |
| source_for | Addressable content or an occurrence is presented as the basis for another | The status of the source and the validity of the inference are checked separately |
| qualifies | A condition limits when content or an action applies | The condition is available before the decision that depends on it |
| depends_on | Content, an action, or an occurrence depends on a stated prerequisite | The dependency must have a defined meaning and scope |
| precedes | An occurrence or action must precede another in a specified scenario | A required sequence is distinct from a possible viewing order |
| equivalent_to | Presentations or occurrences correspond in a stated task | Correspondence applies to that task and leaves room for differences in other properties |
| returns_to | An element or action points to a specified resumption point | The destination and return state are explicitly defined |

Composition forms a checkable hierarchy. A part cannot be its own ancestor. Required precedence also excludes cycles within a scenario. Mutual dependencies in the domain model require a separate description. They cannot be treated automatically as a linear order of execution.

### 4.3. Membership and Functional Parts

The label “Phone” identifies a parameter of a request. The input field provides a way to supply the value of that parameter. The hint explains the accepted format, and the error message refers to the same input attempt. Visual positions may change while these targets and functions remain recoverable.

```mermaid
flowchart TD
    G["Composite element: contact phone number"] --> L["Label"]
    G --> V["Value"]
    G --> C["Editing control"]
    G --> E["Explanation"]
    L --> O["Request parameter"]
    V --> O
    C --> A["Input action"]
    E --> A
```

The diagram describes functional composition. Containers, dimensions, and the arrangement of parts are decisions for the presentation.

### 4.4. Conditions of Equivalence

To establish equivalence between presentations, specify the task, intended recipient, and relationships to preserve. A short poster and a detailed page can identify the same event and registration route while providing different amounts of explanation. If an essential restriction is missing from the short presentation and is unavailable before commitment, the presentations fail to provide equivalent support for the decision.

Match relationship names across systems by their definitions. For a new relationship, specify its participants, meaning, condition, and an example that distinguishes it from related relationships. An extension of the vocabulary does not in itself add a causal link to the domain graph.

## 5. Functional Composition and Order of Perception

Functional composition describes which elements form a whole, what they refer to, what matters for the current task, and what dependencies constrain the order. The description holds across different layouts and forms of expression. Visual or auditory organization presents these relationships under specific conditions.

### 5.1. Distinctions in Order

| Order | What is described | Scope |
| --- | --- | --- |
| Semantic precedence | Which prerequisites a particular conclusion or action requires | Established by relationships and conditions |
| Linear sequence | One valid way to read or reproduce the material | Several sequences can preserve meaning |
| Recognition priority | Which cues must be available for the first operation | Assigned for a scenario |
| Control order | How a person can move between available actions | Preserves references to objects and actions |
| Observed order of perception | What a person actually noticed and used | Established by observation |

Expected priority describes what to make available. Actual gaze patterns are a separate question. A required dependency can admit several routes through the material. For example, a person may start with a product image or its name. To assess compatibility, the relevant parameter must be available before the person chooses an option.

### 5.2. Significance for the Task

The next operation determines what counts as primary content. For recognizing a subject, it may be an image. For comparing options, it may be a parameter value with a unit and condition. For registration, it may be information about the event, eligibility, and the outcome of the next action.

Supporting content gives the basis, an example, an exception, or an additional characteristic. A condition that changes whether the current decision is valid becomes a necessary part of the answer at this depth. It remains significant when presented as a caption or a brief note.

| Function of a part | What must be described |
| --- | --- |
| Main answer | The question, subject, and essential condition |
| Explanation and basis | The content being explained and the reference to its source |
| Navigation | The current location, destination, and what continuing entails |
| Context cue | The domain or situation brought to mind and its relationship to the task |
| Recovery aid | The meaning or state of the work to be recovered |
| Composite group | The shared subject, constituent parts, and their relationships |

Significance depends on the task and the occurrence. Dimensions, technical nesting depth, and component name are insufficient to establish it. Visual prominence alone does not make a number a heading. A short caption can convey a required condition.

### 5.3. Integrity and Decomposition

In IA, a unit of meaning is bounded by its question and expected outcome. CgXS describes the functional composition within that boundary. Text, an illustration, and an explanation can form one answer together. Changing the width of the illustration or how it is shown leaves the domain question unchanged.

A composite group, a homogeneous collection, and a hierarchy are distinct. A composite group brings different parts together around a common function. A collection brings together comparable items. A hierarchy specifies a part–whole or subordinate relationship. The number of elements, viewing method, and depth of treatment are checked in relation to the operation. No universal count establishes them.

A relationship diagram represents specified entities and relationship types. Its overview and details preserve references to shared objects. A diagram can be divided when the intended recipient can recover the route across it and the necessary dependency. A border or a separate page alone is insufficient to establish a new chunk.

### 5.4. Example of a Functional Sequence

For contacting a repair shop, a unit might ask, “What do I get from the initial contact, and what will I need next?” The condition for determining the price relates both to the answer and to the step that starts contact. Confirmation that a form has opened is distinct from confirmation that the request has been received.

```mermaid
flowchart LR
    Q["Question about making contact"] --> A["Main answer"]
    C["Condition for determining the price"] --> A
    C --> D["Decision to contact the shop"]
    A --> D
    D --> N["Open the form"]
    N --> S["Submit the data"]
    S --> R["Known submission outcome"]
```

This sequence describes dependencies. A page, a printed guide, and a spoken explanation can present them in different ways. Check each presentation for preservation of the subject, the condition, and the distinction between stages.

### 5.5. Consistency of Functional Meaning

A recurring sign lets people carry a known expectation into a new episode. The model records what the sign means, which object it refers to, and what next step it implies. The medium and applied system determine how to make the sign distinguishable. If a familiar sign has a different meaning, the difference must be discernible to the intended recipient.

Check the consistency of the functional description separately from the success of a given presentation. A record can contain the correct relationship while the implementation makes it inaccessible. Conversely, a relationship that a recipient understands from experience may be absent from the record and disappear during a transformation.

## 6. Vocabulary of Information Elements

An entry connects the primary name, definition, synonyms in the specified usage, cognitive functions, and examples. For digital elements, use established React names that match the definition where available. Publishing elements retain their established editorial names. When elements have matching functions and different implementations, record the functional correspondence.

The chain of function shows the cue an element presents, what people associate it with, and what that makes possible. Viewing distance is a property of a specific presentation. The same poster can be recognized from a distance and read up close. A digital display can likewise be designed to be read from a distance. [Chakra UI Components](https://chakra-ui.com/docs/components/concepts/overview) · [Radix Themes](https://www.radix-ui.com/themes/docs/components) · [TfL, sign reading distance](https://tfl.gov.uk/cdn/static/cms/documents/tfl-interchange-signs-standard.pdf)

### 6.1. Definitions and Names

#### Text, Context, and Labels

| Element and definition | Synonyms and conditions of equivalence | Function in action | Digital setting | Physical setting, close range | Physical setting, at a distance |
| --- | --- | --- | --- | --- | --- |
| **Heading.** Names a piece of material, section, or block. It can take the form of a question or statement. | Title names the material. Headline is used for an editorial heading. [Chakra Heading](https://chakra-ui.com/docs/components/heading) · [Guardian Design](https://design.theguardian.com/) | Names an object or question → the reader distinguishes it from nearby items → the reader chooses what to read. A heading phrased as a statement can give the main answer directly. | “Delivery terms” above a group of details | The name of a book chapter | The name of an event on a poster |
| **Kicker.** A short label next to a heading that identifies the subject area, section, or series. | Eyebrow, Overline, or Heading caption when the line supplies context for the heading. [Visa Typography](https://design.visa.com/base-elements/typography/usage/) · [GOV.UK Headings](https://design-system.service.gov.uk/styles/headings/) | Names a domain → the reader recalls related knowledge → the reader knows how to interpret the heading. When repeated, the kicker signals a shift in domain → the reader finds the relevant block while scanning. | “Diagnosis” above “What affects turnaround time” | The rubric “City history” above an article heading | “Lecture series” above event names on a set of posters |
| **Claim.** A statement expressing a specific conclusion or answer. It can appear in a heading, paragraph, or caption. | Main claim, “main assertion,” “central claim.” Headline refers to the form used when a claim is presented as a heading. | Presents the assertion and essential condition → the reader obtains the answer → the reader can use it within its scope of applicability. | “The price is determined after diagnosis” | The main conclusion of a section | “Free admission with registration” on a poster |
| **Summary.** A shortened version of material that preserves key conclusions and conditions. | Summary or “key conclusions.” Summary box is a presentation form. Standfirst functions as a summary when it conveys the conclusion of the material. [USWDS Summary box](https://designsystem.digital.gov/components/summary-box/) · [Guardian Design](https://design.theguardian.com/) | Brings the essentials together → the reader recovers the main point and its conditions → the reader decides whether to read further or recalls what they read. | A short synopsis before a full report | A chapter summary | Brief results on a scientific poster |
| **Event date and time.** The time coordinates of a specific event. | Date and Time on posters and in programs. Date Picker is a control for selecting a date. [Virginia Tech, flyer elements](https://www.pubs.ext.vt.edu/content/dam/pubs_ext_vt_edu/VCE/vce-1220/VCE-1220.pdf) · [Chakra Date Picker](https://chakra-ui.com/docs/components/date-picker) | Supplies a time coordinate → the reader brings their schedule and plans to mind → the reader assesses whether attendance is possible. In a program, the date also helps locate the relevant day. | An event’s start time in a card or calendar | A session time in a printed program | “November 21, 19:00” on a poster |
| **Caption.** Text associated with a specific visual object or a part of it. | Figure caption, Image caption. In GOV.UK, a caption used with a heading denotes a kicker. [NPS, exhibit writing](https://www.nps.gov/subjects/hfc/wayside-exhibit-writing.htm) · [GOV.UK Headings](https://design-system.service.gov.uk/styles/headings/) | Links words to a visible detail → the reader understands what is shown and which feature matters → the reader can explain the image or use it in a task. | A callout for a detail in a diagram | Text below a book illustration | A short description of an object on an exhibit diagram |
| **Tag.** A short label that identifies an object as belonging to a category. | Category label, Read-only tag in Carbon. Match interactive tags by behavior. [Chakra Tag](https://chakra-ui.com/docs/components/tag) · [Carbon Tag](https://www.carbondesignsystem.com/building-blocks/core/components/tag/guidelines) | Names a category → the reader places the object in a known group → the reader selects appropriate objects. | “Help” in a list of materials | A genre label in a catalog | “Children’s program” on a series of posters |
| **Badge.** A compact label for a state or count associated with a specific object. | Badge in Fluent 2 and MUI. GOV.UK Tag corresponds to this usage when it marks a status. [Fluent 2 Badge](https://fluent2.microsoft.design/components/web/react/core/badge/usage) · [MUI Badge](https://mui.com/material-ui/react-badge/) · [GOV.UK Tag](https://design-system.service.gov.uk/components/tag/) | Presents a state or number next to an object → the reader connects the cue to the relevant object → the reader notices what distinguishes it from nearby objects. | “3” by notifications, “Paid” on an order card | A “Paid” stamp on a document | A “Sold out” label on an event poster |

#### Routes and Navigation

| Element and definition | Synonyms and conditions of equivalence | Function in action | Digital setting | Physical setting, close range | Physical setting, at a distance |
| --- | --- | --- | --- | --- | --- |
| **Table of Contents.** Lists the parts of a piece of material and shows where to find them. | TOC, toc in EPUB. In-page navigation serves as a table of contents when it lists parts of the current material. [EPUB 3.3](https://www.w3.org/TR/epub-33/#sec-nav) · [USWDS In-page navigation](https://designsystem.digital.gov/components/in-page-navigation/) | Shows parts and destinations → the reader matches their question to a section → the reader finds it and starts reading. | An article’s linked table of contents | Chapters and page numbers in a book | A list of exhibit sections with room numbers |
| **Step.** A named part of a process occupying a specified place in a sequence. | Step in MUI, Steps.Item in Chakra UI. StepLabel names a step. Stepper and Step indicator present the full sequence. [MUI Stepper](https://mui.com/material-ui/react-stepper/) · [Chakra Steps](https://chakra-ui.com/docs/components/steps) · [USWDS Step indicator](https://designsystem.digital.gov/components/step-indicator/) | Presents a number, name, or position → the person relates their work to the route → the person knows where they are and what comes next. A way to jump to the step adds an action function. | “Step 2 of 4. Contact details” | “Step 2. Check your details” in instructions | “2. Baggage drop” on an airport overview map |
| **Cross-reference.** Points from the current location to a specified part of a document, illustration, note, or related material. | xref in DITA, Cross-reference in Word. An actionable cross-reference can be implemented with Link. [DITA Technical Content](https://docs.oasis-open.org/dita/dita/v1.3/csd01/part2-tech-content/dita-v1.3-csd01-part2-tech-content.pdf) · [Word Cross-reference](https://learn.microsoft.com/en-us/office/vba/api/word.range.insertcrossreference) | Identifies a related object → the reader knows where to recover a detail or basis → the reader can find it and check it. | “See Fig. 4” with a link to the figure | “See §3.2” in a book | “Route map on board 2” |
| **Link.** An interactive reference that opens an addressable resource or location. | Link in React and W3C APG, Hyperlink in editors. A printed address is an equivalent for manual navigation. [Radix Link](https://www.radix-ui.com/themes/docs/components/link) · [W3C Link](https://www.w3.org/WAI/ARIA/apg/patterns/link/) | The label identifies the destination → the person activates the link → the system opens the resource. The heading or content at the destination helps confirm the correct resource opened. | “Open program” | A URL in a book or on a business card for manual entry | A short address on a billboard for later lookup |
| **Directional sign.** Names a destination and shows which way to go. | Directional sign, Wayfinding sign when the sign gives the direction to a specified place. [TfL Interchange Signs](https://tfl.gov.uk/cdn/static/cms/documents/tfl-interchange-signs-standard.pdf) | Connects a destination name with a direction → the person relates them to their location → the person chooses the next segment of the route. | An arrow pointing to an exit on a map or digital display | A pointer on a building plan | “Platforms 1–4 →” above a passage |
| **QR Code.** A machine-readable sign containing an address or data. | QR Code, QR. A caption separately explains why to scan the code. [Chakra QR Code](https://chakra-ui.com/docs/components/qr-code) · [Texas A&M, print flyers](https://marcomm.tamu.edu/template/full-page-flyers/) | The caption explains what will open → the person scans the code → the device reads the data or opens the address. Any subsequent action receives its own confirmation. | A code for opening material on another device | Contact details on a business card or registration from a poster | A large code on a board where someone can move close enough to scan it |

A footnote marker is a superscript number or an asterisk attached to a word, number, or statement. It links the passage to a note. Together, the marker and the note form a footnote. For example, in “The survey included 12 groups¹,” the marker leads to the note “Only daytime groups were counted.” The note helps the reader interpret the number.

The words “see more” indicate where to continue reading. A link’s function depends on what readers will find at its destination. If the same number is followed by “see Table 2 of the report,” readers can check the count. The table data provide the basis. A bibliographic citation beside a claim or in a note identifies the work and, where needed, a page or table. A bibliography entry identifies a work, and the bibliography brings these entries together. For a particular claim, the relationship to the material on which it rests is expressed by `source_for`. [Reference types in JATS](https://jats.nlm.nih.gov/publishing/tag-library/1.3/attribute/ref-type.html) · [Reference lists in JATS](https://jats.nlm.nih.gov/publishing/tag-library/1.3/element/ref-list.html)

#### Action and State

| Element and definition | Synonyms and conditions of equivalence | Function in action | Digital setting | Physical setting, close range | Physical setting, at a distance |
| --- | --- | --- | --- | --- | --- |
| **Button.** A control for starting an operation or event. | Button, Icon Button, Toggle button for a switchable state. CTA describes a call to action. [W3C Button](https://www.w3.org/WAI/ARIA/apg/patterns/button/) · [Chakra Button](https://chakra-ui.com/docs/components/button) | The name allows the person to anticipate the operation → the person activates the button → the device or service performs the operation → feedback allows the outcome to be checked. | “Save draft” | A physical call button on a panel | “Call an attendant” directs the person to a physical button. Activation occurs at the panel. |
| **Chip.** A compact presentation of a value, selection, or action. The variant determines behavior. | Chip in MUI and Material 3. Filter chip and Selectable tag in Carbon are comparable when they change a filter criterion. [MUI Chip](https://mui.com/material-ui/react-chip/) · [Material 3 Chips](https://developer.android.com/develop/ui/compose/components/chip) · [Carbon Tag](https://www.carbondesignsystem.com/building-blocks/core/components/tag/guidelines) | Shows a value → the person understands what is selected. Where a control is provided, activation changes the selection, removes the value, or runs a command → the interface shows the change. | A “Free only” filter, or a recipient with a remove button | A printed label that similarly marks a category or state | A label on a sign can identify a category |
| **Status.** Explicitly communicates what is currently known about a specific object, task, or step. | Status in Chakra UI, or a row’s status in a GOV.UK Task list. A badge can present a status. [Chakra Status](https://chakra-ui.com/docs/components/status) · [GOV.UK Task list](https://design-system.service.gov.uk/components/task-list/) | Names the object and its state → the person understands what happened or what is pending → the person decides whether to continue, wait, or check again. | “Contact details verified” next to the relevant step | “Awaiting signature” on a folder | “Boarding open” on a display |
| **Status message.** Communicates progress, a change, or an outcome of a specific operation when that information matters for continuing. | Status message in WCAG. Success alert, Error message, Confirmation page, and Toast can carry this message. [WCAG Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) · [USWDS Alert](https://designsystem.digital.gov/components/alert/) · [GOV.UK Confirmation pages](https://design-system.service.gov.uk/patterns/confirmation-pages/) | Associates the message with a specific operation → the person distinguishes waiting, success, or error → the person chooses the next step. A means of correction adds the function of error recovery. | After submission, a “Request accepted” message appears with a number | A receipt confirms a specific payment | A display announces that boarding has ended for the specified flight |

### 6.2. Initiation, Execution, and Confirmation

For an actionable element, specify how a person initiates the action, who performs it, and which cue confirms the result. In a route with multiple steps, mark the result after each material operation.

| Scenario | Initiation | Execution | Confirmation |
| --- | --- | --- | --- |
| Open a book chapter | The reader selects an entry in the table of contents | The reader opens the specified page | The page number and heading match the entry |
| Register from a poster | The person scans a code or enters an address | The device opens a form. The person submits the data and the service processes the request | The open form confirms navigation. A request number or ticket confirms the next outcome |
| Add an event to a calendar | The person selects “Add to calendar” and saves the event if necessary | The calendar creates an entry in the selected schedule | The entry appears with the correct name, date, and time |

The person has returned to step 2, “Contact details.” Step indicates where they are. Status reports that the details have already been verified. If they change the details and press the “Save” Button, the application performs the operation, and Status message shows whether the new version was saved. Route position, object state, and outcome message remain distinct even when presented together.

In printed instructions, describing the expected outcome helps a person verify what they observe. In a digital route, opening a form, creating a calendar entry, and registering for an event yield distinct confirmations. [DITA Step result](https://docs.oasis-open.org/dita/v1.0/langspec/stepresult.html) · [Google Calendar, creating an event](https://support.google.com/calendar/answer/72143?hl=en) · [GOV.UK Confirmation pages](https://design-system.service.gov.uk/patterns/confirmation-pages/)

### 6.3. Using the Vocabulary

The primary name is associated with an element definition. Use a synonym only within the stated equivalence. Similar names in different libraries are insufficient to establish matching behavior. When selecting a component, verify the specific occurrence, how the action is initiated, and the available evidence of the result.

Record the type and the cognitive role separately. A component can support different roles. A single role can have different presentations in an interface, book, or poster. For a physical equivalent, verify who performs the action and how the medium allows the work to continue.

### 6.4. Visual and Composite Elements

Describe a visual element in terms of the subject it denotes, the relationships it makes available, and the cognitive function it serves. The resource format and styling belong to its presentation. The same resource can support recognition, explanation, or association. Determine its function for the specific occurrence.

| Entity or combination | Subject of the description | Possible function | Essential relationships |
| --- | --- | --- | --- |
| Diagram, node, connection, legend | Objects represented and types of relationship | Show structure or explain a dependency | Labeling, composition, condition, direction, and correspondence between overview and details |
| Image of the subject | An object or distinguishing feature | Recognize, compare, or present an observable feature | Representation of the subject, caption, source, and scope of inference |
| Associative image | Its relation to a situation or familiar meaning | Activate context, support interest or recovery | Intended association, recipient, and specific meaning to be recovered |
| Pictogram and label | A sign that denotes an object, action, or state | Orient the person and help recognize the purpose | Denoted object, context of interpretation, and an equivalent expression of meaning |
| Animation, frame, control | Change, sequence, and access to a state | Explain a change or support choice of pace | Object, event, timing of presentation, available action, and relationship to preserve |
| Group heading, background, border, divider | Cues about membership or boundaries | Show composition, scope, or a transition | Part–whole relationship, shared subject, and meaning of the boundary |
| Table of contents, map of steps, location marker | Description of the route and location | Find one’s bearings, start, or return | Step, current position, destination, and conditions of availability |
| Status, message, resumption point | Known state and available next step | Recognize the outcome and recover the work | Object, version, event, source, evidence, and continuation |

The list describes entities and functions and leaves the choice of visual design methods open. A memory cue requires an association with a specific meaning. Recognizing the image itself is a separate outcome. A state message keeps its dependency on the source, and a diagram retains the meaning of each kind of relationship.

### 6.5. Labeling and Obtaining a Value

The following definitions distinguish the label for a parameter, its value, a means of entry, and an option.

| Element and definition | Synonyms and scope | Chain of function | Digital setting | Physical setting, close range | Physical setting, at a distance |
| --- | --- | --- | --- | --- | --- |
| **Label.** Identifies the subject, property, or purpose of another element. | Field label, control label, or parameter name when it has a defined relation to what it labels. Caption explains a specific object being presented. Kicker brings a subject domain to mind. | Label → association with an object or property → understanding of what is shown, selected, or changed. | A field named “Contact phone number.” | The name of a field on a paper form. | An object label on a sign or a caption for a value on a display. |
| **Value.** Presents the value of a specified property of an object, with its source and, where necessary, its unit and time of validity. | Parameter value, attribute value, or measurement result within the stated property and source. A numeric format can serve several functions. | Presented value → property of a specific object → answer, comparison, or state verification. | A parameter value for a selected configuration. | An entry in a completed document or an instrument reading labeled with the quantity. | The queue number being served on a digital display. |
| **Input.** Gives a person a way to set the value of a specified property. | Text input, text field, or writing area when input is actually possible. Field can name a composite unit containing Label and other parts. | Available input → known parameter and accepted format → creation of a value for a later operation. | A text field for a contact phone number. | A marked area for handwriting on a form. | A standard poster offers no direct input. If it gives a way to continue, it can point to where input takes place. |
| **Option.** Presents one permissible choice within a defined set. | Choice, radio option, or select option when they support the same selection operation. Choosing an option and starting a later operation are distinct. | Labeled option → shared criterion and set of alternatives → informed choice of a value or direction. | A contact method option on a form. | An item on a paper list with a space to mark it. | One of the explicitly labeled routes at a junction sign. |

### 6.6. Rules for Matching Names

Matching names are insufficient to establish identical definitions. In one system, Badge can denote a category. In another vocabulary, it can denote a state or count. A match specifies the definition, context, and permissible function. A partial overlap remains a partial match.

| Type of correspondence | What it establishes |
| --- | --- |
| Exact | The definitions and conditions of use match |
| Contextual | The names are equivalent in an explicitly bounded scenario |
| Partial | Some functions or variants match |
| Homonymy | The same word denotes different entities |
| No correspondence | The observed entity requires its own definition |

A numeric sequence marker can be part of Step but is insufficient to define a process step. A short state label can be part of Status, but describing a known state also requires the subject and current validity. A message about a change of state gets a separate link to the event.

### 6.7. Using Composite Definitions

For a composite element, specify the shared function, the required and optional parts, their relationships, and their availability conditions. A field label refers to a property, Input allows a value to be obtained, Option presents a choice, and an error message refers to a specific attempt. The technical means of combining the parts are an implementation property.

The composite field example can take different forms across media. On paper, the person makes the entry. In a digital setting, the executing system receives the value. At a distance, a static medium may offer only a route to further work. In each case, check the function against what is actually possible.

## 7. Values, Actions, States, and Outcomes

An information element enables action to the extent that it gives a person a way to continue the work. In a book, the reader navigates by finding the named section. A poster can give a phone number or registration address. An interface can provide a control for accessing an operation. In every case, the indication of what comes next, its initiation, its execution, and the known outcome are distinct.

### 7.1. Obtaining and Presenting a Value

| Entity or operation | What it establishes |
| --- | --- |
| Object property | Which distinction matters for the task |
| Known value | What is known, where it came from, and which point in time it applies to |
| Input | How a person sets a new value |
| Option | What belongs to the set of permissible alternatives |
| Selection | Which option is selected in the given state |
| Application of value | Which subsequent operation uses the entered or selected value |

Selecting a contact method is distinct from submitting a request. Entering a number provides no confirmation of receipt by the other party. The label and explanation make the parameter intelligible, the input provides a way to set the value, and the subsequent operation uses it. These relationships also hold for a paper form completed and delivered by hand.

### 7.2. Initiation, Execution, and Confirmation

```mermaid
flowchart LR
    L["Indication of the goal"] --> T["Access to action"]
    T --> I["Initiation"]
    I --> P["Execution"]
    P --> U["Outcome: known or unknown"]
    U --> M["Message with basis for current validity"]
```

| Stage | Example | What becomes known |
| --- | --- | --- |
| Access to a next step | A chapter number, phone number, link, or button | Where and how to continue |
| Initiation of a transition | Opening a form through a link or code | The next tool is now available |
| Execution of an operation | Submitting a completed request | An attempt was made to perform the operation |
| Confirmation of outcome | A receipt identifier and its source are obtained | A specific outcome has been established for the stated object |
| Unknown outcome | A response acknowledging receipt is unavailable | A check, a wait, or another permissible step is needed |

A scenario can end when the information becomes available. An external operation is required where execution is part of the task. A short address on a billboard gives a way to continue, with registration handled elsewhere.

### 7.3. Step, Status, and Status message

Step indicates a place in a sequence. Status presents the known state of an object or step. Status message communicates progress, a change, or an outcome of an operation when it matters.

For a “Contact details” step, its position in the route, the “completed” state, and the “Contact details saved” message are distinct. The first supports orientation. The second requires a specified object and current validity. The third refers to a save event and is based on the outcome of that operation.

A step in a domain process is also distinct from the information that denotes it. The number “2” can help indicate a step, and the sequence provides its meaning. Likewise, a color or the word “done” needs a specified target for the state.

### 7.4. Source of a State

| Detail | Why it is retained |
| --- | --- |
| Object | Connect the message to the appropriate request, version, or operation |
| State value | Distinguish waiting, execution, completion, error, and unknown state |
| Version or point in time | Match the required version of the object to the confirmed one |
| Executor and receiving party | Distinguish initiation, receipt by the other party, and the required handoff |
| Source | Establish where the knowledge came from |
| Evidence | Link an outcome claim to a verifiable basis |
| Next permissible step | Continue work with a known or unknown outcome |

CgXS describes how the presentation is linked to the source. The external process owner is responsible for execution of the operation and maintenance of the actual state. The model uses that state as its reference and leaves process rules with their owner.

A handoff distinguishes the initiator, the executor, and the receiving party. A participant’s organizational role belongs to the domain process. A cognitive function describes the work of the information element. Confirmation matches the operation, the object, the required version, and the receiving party when relevant.

After a material object changes, check whether the earlier confirmation still applies. Receipt of version 1 leaves the handoff of version 2 open. A message reporting successful format validation confirms the format check, while agreement on the content requires its own confirmation. An unknown outcome remains explicitly unknown.

### 7.5. Error and Resumption

Link an error message to the object, action, or attempt it concerns. To make a correction, the person must understand the difference between the expected and known states and have a way to continue. The “help correct” function requires that information as well as a notice of the error.

On returning after a break, a person should be able to distinguish what has been completed from what is assumed, current confirmation from prior confirmation, and the next step from restarting a completed operation. The record retains references to the state, event, and resumption point. Check their availability separately in the specific environment. See THM, §§14.8 and 17.4.

## 8. Presentations and the Preservation of Functions

A presentation makes entities and relationships available under the conditions of a medium, channel, distance, and time of contact. As conditions change, the form and amount of material presented may change. References to the domain objects, the meaning of essential conditions, and function assignments are preserved, or the limits of equivalence are stated explicitly.

### 8.1. Conditions of Presentation

| Condition | What is described | What is checked |
| --- | --- | --- |
| Medium | A physical or digital presentation and the available actions | Whether people can perform the stated work |
| Channel | Vision, hearing, touch, or a combination | Which cues are available and what replaces unavailable cues |
| Distance | Conditions under which a particular presentation can be recognized | Whether the relevant distinction is available in that situation |
| Language and direction of writing | Labels and the supported sequence | Whether meaning and relationships are preserved |
| Time | Duration, changes of state, and timing of the message | Whether the relationship is available before the decision and after a pause |
| Recipient’s preparation | Prerequisites for understanding and known labels | Whether the recipient can recover context |

A poster can be recognized from a distance and read up close. A digital display can also be intended for viewing from a distance. Viewing distance belongs to the specific presentation and must be considered directly, regardless of the object class or screen width.

### 8.2. The First Operation and Available Action

| Presentation | Example of initial work | Relationships to preserve |
| --- | --- | --- |
| Book or document | Find a question, understand a condition, and go to the relevant part | Topic, section reference, explanation, basis, and continuation |
| Business card | Identify the party and choose a contact method | Recipient identity, contact details, and purpose of the inquiry |
| Event poster | Identify the event and relate it to plans | Event, date, place, condition, and entry into the next step |
| Billboard or sign | Recognize the subject and where to go next | Object, brief context, and an available address or route |
| Slide presentation | Follow an idea and compare features | Claim, explanation, timing, and reference to further detail |
| Interface | Check details, select a value, and act | Object, value, condition, action, and known state |

A name, logo, or familiar sign can help people recognize a party to communication. CgXS records whom the element denotes and how it supports recognition. An enduring visual identity and the means of making it recognizable belong to the applied conventions.

### 8.3. Changing Channels

An alternative presentation preserves the cues required for the same operation. A process diagram may require a description of direction, branching, and conditions. A list of node names may omit these relationships. For an image of the subject, identify the feature used in the comparison.

Spoken delivery, captions, labels, and descriptions are linked to specific objects and states. Check the shared subject, the meaning of the condition, and whether people can perform the action. The task determines what can be shortened while preserving the function, including where alternative text exists.

### 8.4. Coordination in Time

Specify which parts relate to the same operation and when the relationship is available. In an animation, the relevant object may be a change. In a message, it may be an event. In a caption, it may be the current frame. Presenting parts together can support their connection or make them compete for attention to relevant cues.

After a break, check whether people can tell what the explanation and message referred to. An addressable state, version, and resumption point make it possible to distinguish recovering context from assuming what happened. Repeating the presentation alone provides no evidence that the relevant connection was recovered.

### 8.5. Invariants Across Transformations

```mermaid
flowchart LR
    C["Shared content and subject"] --> P1["Digital presentation"]
    C --> P2["Print presentation"]
    C --> P3["Presentation viewed at a distance"]
    R["Essential functions and relationships"] --> P1
    R --> P2
    R --> P3
    P1 --> K["Check against the stated task"]
    P2 --> K
    P3 --> K
```

| Invariant | Example of a violation |
| --- | --- |
| Subject identity | The message refers to a different request |
| Condition of applicability | A condition that limits the outcome is missing from a short presentation |
| Subject of a caption | After reorganization, an explanation refers to a neighboring image |
| Navigation destination | Access to a form is described as completed registration |
| Basis for a state | An earlier confirmation is presented as applying to a new version |
| Scope of equivalence | A brief cross-reference is treated as a complete substitute for a detailed explanation |

Functional equivalence is relative to the operation. A sign viewed from a distance can support recognition and navigation, while a detailed guide can support checking conditions. Both presentations can serve the same route while meeting different needs.

## 9. Machine-Readable Model and Markup

A machine-readable record represents the same entities, functions, and relationships described in §§2–8. It preserves distinctions between content and its use, a label and its subject, a state and a message, and a function assignment and evidence of its outcome.

People and software can use the record for analysis. For AI, it provides explicit references and relationship types that would otherwise have to be inferred from the order of phrases. Any improvement in interpretation is assessed using comparable content, tasks, and tools.

### 9.1. Record Structure

| Record section | What is recorded | Essential distinction |
| --- | --- | --- |
| chunk_contract | IA question, intended recipient, outcome, content, critical conditions, and routes | Boundary of a unit and the description of its interior |
| objects | Subject objects with a reference to their definitions | An object and a message about it |
| contents | Content, subject, source, and epistemic status | Claim, hypothesis, unknown, and example |
| contexts | Context type, purpose, and scope | Subject domain, task, and functional membership |
| occurrences | Element type, subject references, functions, and availability conditions | Vocabulary item and specific use |
| groups | Functional groups and composite elements | Functional composition and technical nesting |
| values | Property value, unit, and source | Obtained value and its presentation |
| states | Object state with version, point in time, and basis | Known state and external marker |
| actions | Objective, object version, executor, receiving party, input values, and expected outcome | Access to an action and its execution |
| events | Operation event, object, version, participants, and evidence of the outcome | Outcome and a message about it |
| relations | Typed relationships | Composition, labeling, condition, dependency, and equivalence |
| presentations | Presentation conditions, permissible orders, and scope of equivalence | Described projection and observed perception |

Identifiers are local to the record. Content and subject references can link it to external sources. Such a reference does not automatically identify a global concept node. When incorporating the record into another graph, establish which entity the reference denotes and who has the authority to register it.

### 9.2. Function Assignment

An assignment contains `role_ref`, `task_ref`, `purpose`, `evidence_status`, and `evidence_ref`. The `role_ref` field identifies the function from the set R01–R22 in §3. The `task_ref` field identifies the task in the contract, and `purpose` describes the work the particular occurrence is expected to support.

The status declared_intent records the assignment, expert_trace an expert analysis, synthetic_check a limited synthetic check, and observed an observed outcome with a reference to evidence. The function assignment “present the basis” leaves the content’s epistemic status unchanged.

One subject can have multiple content units and occurrences. Reuse preserves a shared content reference when the content is genuinely identical. Changing the function of an occurrence leaves the domain fact and its identifier intact.

### 9.3. Relationships and Composition

A relationship is specified by its name, references to its participants, and a reference to a condition where applicable. The definition in §4 constrains the participant types. Canonical reference fields also express relationships. For a value, object_ref expresses its subject membership. Member_refs specifies the composition of a group. A separate relationship entry can make the connection explicit for analysis. If both forms are present, they must agree.

Executor_ref and expected_recipient_ref link an action to domain references for its participants. Target_version specifies the version to which the action applies. An event records the actual actor_ref, recipient_ref, and object_version. For a handoff requiring confirmation, check the receiving party and version against those expected. An unknown receiver remains unknown.

A composite element contains required parts. A missing required part is distinct from a missing optional detail. Check nested groups for acyclicity and consistent membership. Include implementation containers in the functional model only when they have a defined function.

### 9.4. Presentation and Conditions

The reading_order field specifies a permissible linear sequence, scan_priority specifies the intended initial cues, and focus_order specifies the available order of control. Verify each order within its scope. Without data on actual perception, a proposed route remains a design assumption.

The available_when field lists references to conditions governing the availability of an occurrence. This describes a dependency declaratively. The executing system determines the actual state, assesses whether the condition holds, and applies the corresponding mechanism.

The implementation_ref field links the description to a specific implementation when one is available. Palette, typography, sizing, visual patterns, and identity conventions belong to the applied system. The general model preserves the subject denoted, its function, and the essential relationships.

```mermaid
flowchart TD
    O["Objects and content"] --> E["Occurrences"]
    C["Task context"] --> E
    E --> R["Function assignments"]
    E --> G["Groups and relationships"]
    E --> A["Actions, values, and states"]
    E --> P["Presentations"]
    R --> X["Recoverable record context"]
    G --> X
    A --> X
    P --> X
```

### 9.5. Conditions of Interpretation

A consumer must preserve uncertainty when a subject reference, source, or known outcome is missing. The annotation leaves missing process details open. An unknown type requires a resolvable definition. Similarity of names is insufficient.

Appendix 1 contains a complete example. Appendix 2 specifies profile 0.2 and constraints across fields. Check whether a record is formally valid separately from whether its function assignments are correct and what outcome is observed for a person or an AI system.

## 10. Applying and Verifying the Model

CgXS is used to describe, analyze, and transform information contexts. It produces an addressable model of entities, functions, and relationships with known conditions and open questions. Applied systems use this model to implement their own presentations.

### 10.1. Constructing a Description

1. Establish the question, intended recipient, required outcome, and bounds of the unit using IA. Identify what is unknown and who is responsible for clarifying it.
2. Identify subject objects and content units. Preserve sources, versions, conditions, and epistemic statuses.
3. Define occurrences and element types. Link each material assignment to a function, task, and subject.
4. Describe the groups, composite elements, contexts, values, actions, states, and essential relationships.
5. Record permissible sequences and the scope of equivalence between presentations. Distinguish intended functions from actual observations.
6. Serialize the record and verify its structure, references, participant types, and critical dependencies. Hand off the description with open questions and verification criteria.

The criterion for success comes from the task. A service description may require understanding what the service includes, its conditions, and the consequences of making an inquiry. Learning material may require construction of a model and transfer of the method to a new case. An operational procedure may require a correct decision and action in a known state. These tasks can use the same elements while requiring different outcomes.

### 10.2. Levels of Verification

| Area | Verification question | Sufficient evidence within this area |
| --- | --- | --- |
| Syntax | Does the record conform to the grammar? | Structural profile validation |
| Identities and relationships | Do references resolve and are the types consistent? | Reference and cross-field checks |
| Definitions and assignments | Is the function intelligible in the task context? | Annotation with stated reasons, a counterexample, or a check against definitions |
| Functional composition | Are the parts, condition, and precedence preserved? | Walkthrough of the stated scenario |
| Implementation | Are the stated cues and actions available? | Check of the specific presentation and source of state |
| Human work | What happened to understanding, the decision, memory, and effort? | Observation in the relevant task |
| AI interpretation | Were the function, subject, and essential condition preserved? | Comparable inputs, a predefined answer key, and new cases |

Annotator agreement shows the distinction is reproducible under the given setup. Estimating the size of a cognitive effect requires other evidence. A synthetic walkthrough can uncover inconsistencies in the model and likely losses of context. Its evidential status remains that of an expert-designed scenario.

For each essential relationship, identify the elements involved, the condition, and the effect of changing that condition.

### 10.3. Counter-Scenarios

| Counter-scenario | What should be detected |
| --- | --- |
| The same name has a different definition | Incomplete or absent type correspondence |
| A caption refers to a neighboring object | Incorrect target and functional membership |
| A required part of a composite element is missing | Incomplete functional composition |
| A condition is available only after the action | Violation of essential precedence |
| Navigation is described as a completed operation | Conflation of initiation, execution, and outcome |
| A message refers to an earlier version | Inapplicable confirmation |
| A function assignment is presented as an observation | Unsupported elevation of verification status |
| A channel change removed a necessary relationship | Violation of stated equivalence |
| After an interruption, only the next step is known | Insufficient description of the state on resumption |

A record may be prepared in advance for a planned pause. For a sudden interruption, its existence must be checked. The analysis verifies what information is available, what state is known, and what has to be recovered. Distinguish working with a prompt from independently mastering a method. See THM, §§17.4 and 39.4–39.6.

### 10.4. Responsibility for Corrections

```mermaid
flowchart TD
    E["Discrepancy found"] --> Q{"What is affected?"}
    Q --> I["Question, coverage, or route: IA"]
    Q --> S["Domain content: source"]
    Q --> F["Definition, function, or relationship: CgXS model"]
    Q --> A["Error in a record: annotation"]
    Q --> P["Mode of presentation: applied system"]
    Q --> R["Actual outcome: process owner"]
```

A problem in a single implementation is insufficient to redefine the general function. A recurring difficulty can reveal a missing entity or relationship. In that case, formulate the distinction on its own terms, check its grounds, and test how it changes descriptions across cases.

### 10.5. Extensions and Limits of Applicability

For an extension, retain its definition, its boundary with related concepts, the source of the question, independent grounds, and verification cases. Applied experience can uncover a gap in the general model. The explanation of the new distinction must remain applicable beyond the example that raised the question.

Report results by area as PASS, FAIL, PARTIAL, or NOT_OBSERVED. An unknown critical dependency limits use of the decision it affects. Available and verified parts of the description retain their validity.

## Appendix 1. Example Description and Its Presentations

Consider a hypothetical initial inquiry to a repair shop. The recipient’s task is to understand what the inquiry provides and distinguish it from diagnosis and from having a final price determined. The conditions in the example are hypothetical and are independent of any specific company.

The subject of the service and the request have distinct identities. The main answer and the condition for pricing relate to the service. The contact value, submission operation, and submission state relate to the request. The label and input form a composite element whose parts keep their own functions.

| Presentation | Work made available | Boundary |
| --- | --- | --- |
| Digital, close range | Read the condition, enter a phone number, and initiate submission | The submission outcome remains unknown until evidence is available |
| Print, close range | Check the condition and continue the inquiry manually | The printed reference provides a route for manual submission |
| Viewed from a distance | Recognize the offer and retain a way to continue | Detailed work takes place through the available next entry point |

The state, message, and event are separate. In the initial record, the receipt outcome is unknown. A Status message alone supplies no evidence of receipt. All presentations distinguish the domain condition from the means of continuing.

### A1.1. Complete Record

```json
{
  "schema_version": "0.2",
  "chunk_contract": {
    "id": "chunk-service",
    "contract_ref": "urn:example:ia:service:v1",
    "task_ref": "task-check-contact",
    "audience": "Repair customer",
    "question": "What does the initial inquiry provide?",
    "outcome": "Distinguish the inquiry, diagnosis, and confirmed receipt of the request",
    "content_refs": [
      "c-answer",
      "c-condition",
      "c-contact",
      "c-state"
    ],
    "critical_conditions": [
      {
        "content_ref": "c-condition",
        "applies_to": [
          "a-submit",
          "a-call"
        ]
      }
    ],
    "disclosure_layers": [
      "brief",
      "working",
      "supporting"
    ],
    "next_ref": "urn:example:service:details",
    "return_ref": "urn:example:service:request"
  },
  "objects": [
    {
      "id": "obj-service",
      "definition_ref": "urn:example:repair-service",
      "label": "Repair service"
    },
    {
      "id": "obj-request",
      "definition_ref": "urn:example:request:v1",
      "label": "Request, version 1"
    },
    {
      "id": "obj-customer",
      "definition_ref": "urn:example:customer",
      "label": "Request initiator"
    },
    {
      "id": "obj-receiver",
      "definition_ref": "urn:example:service:receiving-endpoint",
      "label": "Request recipient"
    }
  ],
  "contents": [
    {
      "id": "c-answer",
      "object_ref": "obj-service",
      "text": "An initial inquiry makes it possible to arrange a subsequent diagnosis.",
      "source_ref": "urn:example:illustrative-service-conditions#c-answer",
      "epistemic_status": "illustrative"
    },
    {
      "id": "c-condition",
      "object_ref": "obj-service",
      "text": "The final price is confirmed after diagnosis. Sending an inquiry leaves the price open.",
      "source_ref": "urn:example:illustrative-service-conditions#c-condition",
      "epistemic_status": "illustrative"
    },
    {
      "id": "c-contact",
      "object_ref": "obj-request",
      "text": "Phone number for a response.",
      "source_ref": "urn:example:illustrative-service-conditions#c-contact",
      "epistemic_status": "illustrative"
    },
    {
      "id": "c-state",
      "object_ref": "obj-request",
      "text": "Verify the actual submission outcome against a message from the receiving party.",
      "source_ref": "urn:example:illustrative-service-conditions#c-state",
      "epistemic_status": "illustrative"
    }
  ],
  "contexts": [
    {
      "id": "ctx-service",
      "kind": "subject",
      "purpose": "Initial inquiry context",
      "scope_refs": [
        "g-answer",
        "g-contact"
      ]
    }
  ],
  "occurrences": [
    {
      "id": "o-answer",
      "type": "Claim",
      "type_definition_ref": "urn:cgxs:type:Claim",
      "content_ref": "c-answer",
      "object_ref": "obj-service",
      "action_ref": null,
      "value_ref": null,
      "state_ref": null,
      "event_ref": null,
      "group_refs": [
        "g-answer"
      ],
      "context_refs": [
        "ctx-service"
      ],
      "layer": "brief",
      "available_when": [],
      "roles": [
        {
          "role_ref": "R06",
          "task_ref": "task-check-contact",
          "purpose": "Understand that an initial inquiry lets the parties arrange further diagnosis",
          "evidence_status": "declared_intent",
          "evidence_ref": null
        }
      ]
    },
    {
      "id": "o-condition",
      "type": "Caption",
      "type_definition_ref": "urn:cgxs:type:Caption",
      "content_ref": "c-condition",
      "object_ref": "obj-service",
      "action_ref": null,
      "value_ref": null,
      "state_ref": null,
      "event_ref": null,
      "group_refs": [
        "g-answer"
      ],
      "context_refs": [
        "ctx-service"
      ],
      "layer": "brief",
      "available_when": [],
      "roles": [
        {
          "role_ref": "R13",
          "task_ref": "task-check-contact",
          "purpose": "Take into account that the final price will be known only after diagnosis",
          "evidence_status": "declared_intent",
          "evidence_ref": null
        }
      ]
    },
    {
      "id": "o-label",
      "type": "Label",
      "type_definition_ref": "urn:cgxs:type:Label",
      "content_ref": "c-contact",
      "object_ref": "obj-request",
      "action_ref": null,
      "value_ref": null,
      "state_ref": null,
      "event_ref": null,
      "group_refs": [
        "g-contact"
      ],
      "context_refs": [
        "ctx-service"
      ],
      "layer": "brief",
      "available_when": [],
      "roles": [
        {
          "role_ref": "R01",
          "task_ref": "task-check-contact",
          "purpose": "Recognize that this field requires a phone number for a callback",
          "evidence_status": "declared_intent",
          "evidence_ref": null
        }
      ]
    },
    {
      "id": "o-input",
      "type": "Input",
      "type_definition_ref": "urn:cgxs:type:Input",
      "content_ref": null,
      "object_ref": "obj-request",
      "action_ref": "a-input",
      "value_ref": "v-phone",
      "state_ref": null,
      "event_ref": null,
      "group_refs": [
        "g-contact"
      ],
      "context_refs": [
        "ctx-service"
      ],
      "layer": "brief",
      "available_when": [],
      "roles": [
        {
          "role_ref": "R14",
          "task_ref": "task-check-contact",
          "purpose": "Provide a phone number for a callback",
          "evidence_status": "declared_intent",
          "evidence_ref": null
        }
      ]
    },
    {
      "id": "o-submit",
      "type": "Button",
      "type_definition_ref": "urn:cgxs:type:Button",
      "content_ref": null,
      "object_ref": "obj-service",
      "action_ref": "a-submit",
      "value_ref": null,
      "state_ref": null,
      "event_ref": null,
      "group_refs": [
        "g-answer"
      ],
      "context_refs": [
        "ctx-service"
      ],
      "layer": "brief",
      "available_when": [],
      "roles": [
        {
          "role_ref": "R14",
          "task_ref": "task-check-contact",
          "purpose": "Send the inquiry to the receiving party",
          "evidence_status": "declared_intent",
          "evidence_ref": null
        }
      ]
    },
    {
      "id": "o-manual",
      "type": "Cross-reference",
      "type_definition_ref": "urn:cgxs:type:Cross-reference",
      "content_ref": null,
      "object_ref": "obj-service",
      "action_ref": "a-call",
      "value_ref": null,
      "state_ref": null,
      "event_ref": null,
      "group_refs": [
        "g-answer"
      ],
      "context_refs": [
        "ctx-service"
      ],
      "layer": "brief",
      "available_when": [],
      "roles": [
        {
          "role_ref": "R14",
          "task_ref": "task-check-contact",
          "purpose": "Continue arranging the inquiry by phone",
          "evidence_status": "declared_intent",
          "evidence_ref": null
        }
      ]
    },
    {
      "id": "o-status",
      "type": "Status",
      "type_definition_ref": "urn:cgxs:type:Status",
      "content_ref": "c-state",
      "object_ref": "obj-request",
      "action_ref": null,
      "value_ref": null,
      "state_ref": "s-request",
      "event_ref": null,
      "group_refs": [
        "g-answer"
      ],
      "context_refs": [
        "ctx-service"
      ],
      "layer": "working",
      "available_when": [],
      "roles": [
        {
          "role_ref": "R15",
          "task_ref": "task-check-contact",
          "purpose": "Distinguish an unknown delivery outcome from confirmed receipt",
          "evidence_status": "declared_intent",
          "evidence_ref": null
        }
      ]
    },
    {
      "id": "o-message",
      "type": "Status message",
      "type_definition_ref": "urn:cgxs:type:Status-message",
      "content_ref": "c-state",
      "object_ref": "obj-request",
      "action_ref": null,
      "value_ref": null,
      "state_ref": null,
      "event_ref": "e-receipt",
      "group_refs": [
        "g-answer"
      ],
      "context_refs": [
        "ctx-service"
      ],
      "layer": "working",
      "available_when": [
        "c-state"
      ],
      "roles": [
        {
          "role_ref": "R15",
          "task_ref": "task-check-contact",
          "purpose": "Link the recipient’s message to a specific delivery attempt and verify its outcome",
          "evidence_status": "declared_intent",
          "evidence_ref": null
        }
      ]
    }
  ],
  "groups": [
    {
      "id": "g-answer",
      "kind": "functional_group",
      "object_ref": "obj-service",
      "member_refs": [
        "o-answer",
        "o-condition",
        "o-submit",
        "o-manual",
        "o-status",
        "o-message"
      ],
      "required_member_refs": [
        "o-answer",
        "o-condition"
      ]
    },
    {
      "id": "g-contact",
      "kind": "composite_element",
      "object_ref": "obj-request",
      "member_refs": [
        "o-label",
        "o-input"
      ],
      "required_member_refs": [
        "o-label",
        "o-input"
      ]
    }
  ],
  "values": [
    {
      "id": "v-phone",
      "object_ref": "obj-request",
      "property_ref": "urn:example:property:contact-phone",
      "value": null,
      "unit": null,
      "source_ref": "urn:example:unfilled-input",
      "epistemic_status": "unknown"
    },
    {
      "id": "v-request-state",
      "object_ref": "obj-request",
      "property_ref": "urn:example:property:receipt",
      "value": null,
      "unit": null,
      "source_ref": "urn:example:not-observed",
      "epistemic_status": "unknown"
    }
  ],
  "states": [
    {
      "id": "s-request",
      "object_ref": "obj-request",
      "value_ref": "v-request-state",
      "version": "1",
      "as_of": null,
      "source_ref": "urn:example:not-observed",
      "evidence_ref": null,
      "epistemic_status": "unknown"
    }
  ],
  "actions": [
    {
      "id": "a-input",
      "kind": "value_input",
      "target_ref": "obj-request",
      "target_version": "1",
      "executor": "Person or external executing system, depending on presentation conditions",
      "executor_ref": "obj-customer",
      "expected_recipient_ref": null,
      "input_refs": [],
      "condition_refs": [],
      "expected_result": "Obtain the contact phone number",
      "confirmation_ref": null
    },
    {
      "id": "a-submit",
      "kind": "operation",
      "target_ref": "obj-request",
      "target_version": "1",
      "executor": "Person or external executing system, depending on presentation conditions",
      "executor_ref": "obj-customer",
      "expected_recipient_ref": "obj-receiver",
      "input_refs": [
        "v-phone"
      ],
      "condition_refs": [
        "c-condition"
      ],
      "expected_result": "Submit the request to the receiving party",
      "confirmation_ref": "e-receipt"
    },
    {
      "id": "a-call",
      "kind": "manual",
      "target_ref": "obj-request",
      "target_version": "1",
      "executor": "Person or external executing system, depending on presentation conditions",
      "executor_ref": "obj-customer",
      "expected_recipient_ref": "obj-receiver",
      "input_refs": [],
      "condition_refs": [
        "c-condition"
      ],
      "expected_result": "Clarify the conditions and arrange the inquiry by phone",
      "confirmation_ref": null
    }
  ],
  "events": [
    {
      "id": "e-receipt",
      "object_ref": "obj-request",
      "action_ref": "a-submit",
      "kind": "result",
      "actor_ref": null,
      "recipient_ref": null,
      "observed_state": "unknown",
      "object_version": "1",
      "result_state_ref": "s-request",
      "as_of": null,
      "source_ref": "urn:example:not-observed",
      "evidence_ref": null
    }
  ],
  "relations": [
    {
      "id": "r-condition",
      "type": "qualifies",
      "from": "o-condition",
      "to": "a-submit",
      "condition_ref": null
    },
    {
      "id": "r-order",
      "type": "precedes",
      "from": "o-condition",
      "to": "o-submit",
      "condition_ref": null
    },
    {
      "id": "r-condition-manual",
      "type": "qualifies",
      "from": "o-condition",
      "to": "a-call",
      "condition_ref": null
    },
    {
      "id": "r-order-manual",
      "type": "precedes",
      "from": "o-condition",
      "to": "o-manual",
      "condition_ref": null
    },
    {
      "id": "r-label",
      "type": "labels",
      "from": "o-label",
      "to": "v-phone",
      "condition_ref": null
    },
    {
      "id": "r-input",
      "type": "controls",
      "from": "o-input",
      "to": "a-input",
      "condition_ref": null
    },
    {
      "id": "r-state",
      "type": "indicates_state_of",
      "from": "o-status",
      "to": "s-request",
      "condition_ref": null
    },
    {
      "id": "r-message",
      "type": "reports",
      "from": "o-message",
      "to": "e-receipt",
      "condition_ref": null
    },
    {
      "id": "r-value",
      "type": "value_of",
      "from": "v-phone",
      "to": "obj-request",
      "condition_ref": null
    }
  ],
  "presentations": [
    {
      "id": "p-web",
      "medium": "digital",
      "distance": "near",
      "channel": "visual",
      "language": "en",
      "writing_direction": "ltr",
      "reading_order": [
        "o-answer",
        "o-condition",
        "o-label",
        "o-input",
        "o-submit",
        "o-status",
        "o-message"
      ],
      "scan_priority": [
        "o-answer",
        "o-condition"
      ],
      "focus_order": [
        "o-input",
        "o-submit"
      ],
      "alternative_ref": "p-paper",
      "equivalence_task_ref": "task-check-contact",
      "preserved_relation_refs": [
        "r-condition"
      ],
      "implementation_ref": null
    },
    {
      "id": "p-paper",
      "medium": "physical",
      "distance": "near",
      "channel": "visual",
      "language": "en",
      "writing_direction": "ltr",
      "reading_order": [
        "o-answer",
        "o-condition",
        "o-manual",
        "o-status"
      ],
      "scan_priority": [
        "o-answer",
        "o-condition"
      ],
      "focus_order": [],
      "alternative_ref": "p-web",
      "equivalence_task_ref": "task-check-contact",
      "preserved_relation_refs": [
        "r-condition-manual"
      ],
      "implementation_ref": null
    },
    {
      "id": "p-sign",
      "medium": "physical",
      "distance": "far",
      "channel": "visual",
      "language": "en",
      "writing_direction": "ltr",
      "reading_order": [
        "o-answer",
        "o-condition",
        "o-manual"
      ],
      "scan_priority": [
        "o-answer",
        "o-condition"
      ],
      "focus_order": [],
      "alternative_ref": "p-web",
      "equivalence_task_ref": "task-check-contact",
      "preserved_relation_refs": [
        "r-condition-manual"
      ],
      "implementation_ref": null
    }
  ]
}
```

### A1.2. Analysis of Relationships

o-condition presents the pricing condition and uses qualifies to limit the applicability of action a-submit. The precedes relationship establishes the required order in a presentation containing the action. Actual gaze patterns are a separate matter.

o-label labels the contact value, and o-input provides the input action. The shared function of g-contact makes clear what must be supplied. The value v-phone remains unknown until it is entered. This example contains no real phone number.

o-status indicates state s-request. o-message reports event e-receipt. The event itself retains an unknown outcome, with no time or evidence. Changing it to confirmed would require confirmation for object obj-request, version 1, and recipient obj-receiver. The executor and receiving party are represented as subject objects. The cognitive functions belong to the elements.

Equivalence is limited to the question about the initial inquiry and the pricing condition. Print and distance presentations provide a way to continue manually. Digital submission is a different operation. Comparing the success of these actions would require a different criterion and checks of the respective mechanisms.

### A1.3. Verification by Varying the Example

| Change | Distinction under test |
| --- | --- |
| The condition is moved after submission | Violation of required precedence |
| The label is associated with a different value | Loss of the subject reference |
| A digital button is treated as operable on paper | Lack of an execution mechanism |
| An unknown outcome is described as confirmed | Absence of evidence |
| Confirmation for version 1 is applied to version 2 | The version identified in the evidence differs from the current version of the object. |
| Receipt by another party is taken as the required handoff | Mismatch in the receiving party |
| A new role is marked observed without a source | Conflation of an assignment with an observation |
| Matching type names are treated as synonyms | Need to compare definitions |

Checking these changes establishes the consistency of the record within the stated area. Reading time, motivation, and quality of perception require separate measurement.

When moving between forms of presentation, preserve the distinction between an observed relationship and an assumed one.

## Appendix 2. Formal Grammar and Constraints

Profile 0.2 specifies a minimum record for the entities and relationships described in §§2–9. Palettes, rhythms, visual classes, and business logic belong to the implementation. Local identifiers apply within the record, and domain definitions and sources have explicit references. The meaning of relationships requires checks beyond syntax.

### A2.1. Record Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "CgXS cognitive context profile 0.2",
  "type": "object",
  "properties": {
    "schema_version": {
      "const": "0.2"
    },
    "chunk_contract": {
      "$ref": "#/$defs/chunk"
    },
    "objects": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/object"
      },
      "minItems": 1,
      "uniqueItems": true
    },
    "contents": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/content"
      },
      "minItems": 1,
      "uniqueItems": true
    },
    "contexts": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/context"
      },
      "minItems": 0,
      "uniqueItems": true
    },
    "occurrences": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/occurrence"
      },
      "minItems": 1,
      "uniqueItems": true
    },
    "groups": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/group"
      },
      "minItems": 0,
      "uniqueItems": true
    },
    "values": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/value"
      },
      "minItems": 0,
      "uniqueItems": true
    },
    "states": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/state"
      },
      "minItems": 0,
      "uniqueItems": true
    },
    "actions": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/action"
      },
      "minItems": 0,
      "uniqueItems": true
    },
    "events": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/event"
      },
      "minItems": 0,
      "uniqueItems": true
    },
    "relations": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/relation"
      },
      "minItems": 0,
      "uniqueItems": true
    },
    "presentations": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/presentation"
      },
      "minItems": 1,
      "uniqueItems": true
    }
  },
  "required": [
    "schema_version",
    "chunk_contract",
    "objects",
    "contents",
    "contexts",
    "occurrences",
    "groups",
    "values",
    "states",
    "actions",
    "events",
    "relations",
    "presentations"
  ],
  "additionalProperties": false,
  "$defs": {
    "chunk": {
      "type": "object",
      "properties": {
        "id": {
          "type": "string",
          "minLength": 1
        },
        "contract_ref": {
          "type": "string",
          "minLength": 1
        },
        "task_ref": {
          "type": "string",
          "minLength": 1
        },
        "audience": {
          "type": "string",
          "minLength": 1
        },
        "question": {
          "type": "string",
          "minLength": 1
        },
        "outcome": {
          "type": "string",
          "minLength": 1
        },
        "content_refs": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "minItems": 0,
          "uniqueItems": true
        },
        "critical_conditions": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "content_ref": {
                "type": "string",
                "minLength": 1
              },
              "applies_to": {
                "type": "array",
                "items": {
                  "type": "string",
                  "minLength": 1
                },
                "minItems": 1,
                "uniqueItems": true
              }
            },
            "required": [
              "content_ref",
              "applies_to"
            ],
            "additionalProperties": false
          },
          "minItems": 0,
          "uniqueItems": true
        },
        "disclosure_layers": {
          "type": "array",
          "items": {
            "enum": [
              "brief",
              "working",
              "supporting"
            ]
          },
          "minItems": 1,
          "uniqueItems": true
        },
        "next_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "return_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        }
      },
      "required": [
        "id",
        "contract_ref",
        "task_ref",
        "audience",
        "question",
        "outcome",
        "content_refs",
        "critical_conditions",
        "disclosure_layers",
        "next_ref",
        "return_ref"
      ],
      "additionalProperties": false
    },
    "object": {
      "type": "object",
      "properties": {
        "id": {
          "type": "string",
          "minLength": 1
        },
        "definition_ref": {
          "type": "string",
          "minLength": 1
        },
        "label": {
          "type": "string",
          "minLength": 1
        }
      },
      "required": [
        "id",
        "definition_ref",
        "label"
      ],
      "additionalProperties": false
    },
    "content": {
      "type": "object",
      "properties": {
        "id": {
          "type": "string",
          "minLength": 1
        },
        "object_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "text": {
          "type": "string",
          "minLength": 1
        },
        "source_ref": {
          "type": "string",
          "minLength": 1
        },
        "epistemic_status": {
          "enum": [
            "confirmed",
            "hypothesis",
            "unknown",
            "illustrative"
          ]
        }
      },
      "required": [
        "id",
        "object_ref",
        "text",
        "source_ref",
        "epistemic_status"
      ],
      "additionalProperties": false
    },
    "context": {
      "type": "object",
      "properties": {
        "id": {
          "type": "string",
          "minLength": 1
        },
        "kind": {
          "enum": [
            "subject",
            "task",
            "functional_group"
          ]
        },
        "purpose": {
          "type": "string",
          "minLength": 1
        },
        "scope_refs": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "minItems": 1,
          "uniqueItems": true
        }
      },
      "required": [
        "id",
        "kind",
        "purpose",
        "scope_refs"
      ],
      "additionalProperties": false
    },
    "assignment": {
      "type": "object",
      "properties": {
        "role_ref": {
          "enum": [
            "R01",
            "R02",
            "R03",
            "R04",
            "R05",
            "R06",
            "R07",
            "R08",
            "R09",
            "R10",
            "R11",
            "R12",
            "R13",
            "R14",
            "R15",
            "R16",
            "R17",
            "R18",
            "R19",
            "R20",
            "R21",
            "R22"
          ]
        },
        "task_ref": {
          "type": "string",
          "minLength": 1
        },
        "purpose": {
          "type": "string",
          "minLength": 1
        },
        "evidence_status": {
          "enum": [
            "declared_intent",
            "expert_trace",
            "synthetic_check",
            "observed"
          ]
        },
        "evidence_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        }
      },
      "required": [
        "role_ref",
        "task_ref",
        "purpose",
        "evidence_status",
        "evidence_ref"
      ],
      "additionalProperties": false
    },
    "occurrence": {
      "type": "object",
      "properties": {
        "id": {
          "type": "string",
          "minLength": 1
        },
        "type": {
          "type": "string",
          "minLength": 1
        },
        "type_definition_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "content_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "object_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "action_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "state_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "value_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "event_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "group_refs": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "minItems": 0,
          "uniqueItems": true
        },
        "context_refs": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "minItems": 0,
          "uniqueItems": true
        },
        "layer": {
          "enum": [
            "brief",
            "working",
            "supporting"
          ]
        },
        "available_when": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "minItems": 0,
          "uniqueItems": true
        },
        "roles": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/assignment"
          },
          "minItems": 1,
          "uniqueItems": true
        }
      },
      "required": [
        "id",
        "type",
        "type_definition_ref",
        "content_ref",
        "object_ref",
        "action_ref",
        "state_ref",
        "value_ref",
        "event_ref",
        "group_refs",
        "context_refs",
        "layer",
        "available_when",
        "roles"
      ],
      "additionalProperties": false
    },
    "group": {
      "type": "object",
      "properties": {
        "id": {
          "type": "string",
          "minLength": 1
        },
        "kind": {
          "enum": [
            "functional_group",
            "composite_element"
          ]
        },
        "object_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "member_refs": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "minItems": 1,
          "uniqueItems": true
        },
        "required_member_refs": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "minItems": 0,
          "uniqueItems": true
        }
      },
      "required": [
        "id",
        "kind",
        "object_ref",
        "member_refs",
        "required_member_refs"
      ],
      "additionalProperties": false
    },
    "value": {
      "type": "object",
      "properties": {
        "id": {
          "type": "string",
          "minLength": 1
        },
        "object_ref": {
          "type": "string",
          "minLength": 1
        },
        "property_ref": {
          "type": "string",
          "minLength": 1
        },
        "value": {
          "type": [
            "string",
            "number",
            "boolean",
            "null"
          ]
        },
        "unit": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "source_ref": {
          "type": "string",
          "minLength": 1
        },
        "epistemic_status": {
          "enum": [
            "confirmed",
            "hypothesis",
            "unknown",
            "illustrative"
          ]
        }
      },
      "required": [
        "id",
        "object_ref",
        "property_ref",
        "value",
        "unit",
        "source_ref",
        "epistemic_status"
      ],
      "additionalProperties": false
    },
    "state": {
      "type": "object",
      "properties": {
        "id": {
          "type": "string",
          "minLength": 1
        },
        "object_ref": {
          "type": "string",
          "minLength": 1
        },
        "value_ref": {
          "type": "string",
          "minLength": 1
        },
        "version": {
          "type": "string",
          "minLength": 1
        },
        "as_of": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "source_ref": {
          "type": "string",
          "minLength": 1
        },
        "evidence_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "epistemic_status": {
          "enum": [
            "confirmed",
            "hypothesis",
            "unknown",
            "illustrative"
          ]
        }
      },
      "required": [
        "id",
        "object_ref",
        "value_ref",
        "version",
        "as_of",
        "source_ref",
        "evidence_ref",
        "epistemic_status"
      ],
      "additionalProperties": false
    },
    "action": {
      "type": "object",
      "properties": {
        "id": {
          "type": "string",
          "minLength": 1
        },
        "kind": {
          "enum": [
            "navigation",
            "operation",
            "manual",
            "value_input",
            "selection"
          ]
        },
        "target_ref": {
          "type": "string",
          "minLength": 1
        },
        "target_version": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "executor": {
          "type": "string",
          "minLength": 1
        },
        "executor_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "expected_recipient_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "input_refs": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "minItems": 0,
          "uniqueItems": true
        },
        "condition_refs": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "minItems": 0,
          "uniqueItems": true
        },
        "expected_result": {
          "type": "string",
          "minLength": 1
        },
        "confirmation_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        }
      },
      "required": [
        "id",
        "kind",
        "target_ref",
        "target_version",
        "executor",
        "executor_ref",
        "expected_recipient_ref",
        "input_refs",
        "condition_refs",
        "expected_result",
        "confirmation_ref"
      ],
      "additionalProperties": false
    },
    "event": {
      "type": "object",
      "properties": {
        "id": {
          "type": "string",
          "minLength": 1
        },
        "object_ref": {
          "type": "string",
          "minLength": 1
        },
        "action_ref": {
          "type": "string",
          "minLength": 1
        },
        "actor_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "recipient_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "kind": {
          "enum": [
            "initiated",
            "progress",
            "result"
          ]
        },
        "observed_state": {
          "enum": [
            "unknown",
            "pending",
            "confirmed",
            "failed"
          ]
        },
        "object_version": {
          "type": "string",
          "minLength": 1
        },
        "result_state_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "as_of": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "source_ref": {
          "type": "string",
          "minLength": 1
        },
        "evidence_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        }
      },
      "required": [
        "id",
        "object_ref",
        "action_ref",
        "actor_ref",
        "recipient_ref",
        "kind",
        "observed_state",
        "object_version",
        "result_state_ref",
        "as_of",
        "source_ref",
        "evidence_ref"
      ],
      "additionalProperties": false
    },
    "relation": {
      "type": "object",
      "properties": {
        "id": {
          "type": "string",
          "minLength": 1
        },
        "type": {
          "enum": [
            "part_of",
            "labels",
            "describes",
            "represents",
            "value_of",
            "controls",
            "indicates_state_of",
            "reports",
            "context_for",
            "caption_of",
            "explains",
            "source_for",
            "qualifies",
            "depends_on",
            "precedes",
            "equivalent_to",
            "returns_to"
          ]
        },
        "from": {
          "type": "string",
          "minLength": 1
        },
        "to": {
          "type": "string",
          "minLength": 1
        },
        "condition_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        }
      },
      "required": [
        "id",
        "type",
        "from",
        "to",
        "condition_ref"
      ],
      "additionalProperties": false
    },
    "presentation": {
      "type": "object",
      "properties": {
        "id": {
          "type": "string",
          "minLength": 1
        },
        "medium": {
          "enum": [
            "digital",
            "physical"
          ]
        },
        "distance": {
          "enum": [
            "near",
            "far"
          ]
        },
        "channel": {
          "enum": [
            "visual",
            "auditory",
            "tactile",
            "mixed"
          ]
        },
        "language": {
          "type": "string",
          "minLength": 1
        },
        "writing_direction": {
          "enum": [
            "ltr",
            "rtl",
            "vertical"
          ]
        },
        "reading_order": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "minItems": 1,
          "uniqueItems": true
        },
        "scan_priority": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "minItems": 0,
          "uniqueItems": true
        },
        "focus_order": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "minItems": 0,
          "uniqueItems": true
        },
        "alternative_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "equivalence_task_ref": {
          "type": "string",
          "minLength": 1
        },
        "preserved_relation_refs": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "minItems": 0,
          "uniqueItems": true
        },
        "implementation_ref": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        }
      },
      "required": [
        "id",
        "medium",
        "distance",
        "channel",
        "language",
        "writing_direction",
        "reading_order",
        "scan_priority",
        "focus_order",
        "alternative_ref",
        "equivalence_task_ref",
        "preserved_relation_refs",
        "implementation_ref"
      ],
      "additionalProperties": false
    }
  }
}
```

All the listed fields are required. The value `null` indicates that a value is unavailable or inapplicable in the stated context. It does not confirm a successful outcome. The `objects`, `contents`, `occurrences`, and `presentations` collections must each contain at least one entry. Other collections may be empty when that type of entity is unused.

### A2.2. Cross-Field Constraints

1. Identifiers of all local entities are unique. References resolve to an explicitly named entity type. Missing targets remain unresolved.
2. An occurrence reference to content, a subject, a value, a state, an action, or an event must point to the respective collection. A new element type requires a reference to its definition.
3. Group membership is consistent in both directions. Required parts belong to the group. The part_of hierarchy and group nesting contain no cycles.
4. A role assignment links to the task in the contract. Status observed requires an evidence reference. Status declared_intent denotes a function assignment.
5. Relationship participant types conform to §4. If a relationship duplicates a reference field, the entries must agree. For example, controls identifies the same action and value_of identifies the same object.
6. The source of the state, value, and subject are consistent. A confirming event refers to the same operation, object, and required version. If the action specifies a receiving party, confirmation refers to that party. Reject confirmation without evidence or an established recipient.
7. Required precedence contains no cycle. Each applicable sequence respects it. Priority and control order refer to occurrences that are present.
8. A critical condition is available at sufficient depth before the action that depends on it. Its semantic relationship to the action is explicit. Referencing a hidden condition by itself is insufficient to make that condition available.
9. An operable button on a static physical medium requires an available manual or physical mechanism. A reference to a further operation retains a distinct navigation function.
10. Equivalence of presentations is limited to the stated task and relationships to preserve. Empirical equivalence of outcomes requires evidence beyond a set of fields.

### A2.3. Profile Scope

Profile 0.2 specifies separate records for subject objects, contexts, values, states, and events. Reusable content and occurrences retain distinct identities. Functional groups can contain constituent parts.

Details of the specific design belong to the implementation and can be linked through implementation_ref. The signal’s meaning, the subject denoted, and the cognitive purpose are represented as entities, functions, and relationships. The general profile specifies those semantics and leaves design parameters to the implementation.

Migration of an earlier record requires checking the content against the definitions. Group membership, state, and message are distinguished according to their definitions. Missing relationships must be recovered from their meaning, and the status of a design intention remains distinct from an observation when the schema version changes.
