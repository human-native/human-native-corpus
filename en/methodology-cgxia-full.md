---
version: "1.0"
---

# Information Architecture

## 1. Subject, Cognitive Foundations, and Task Types

### 1.1. The Subject of Information Architecture

Information architecture (IA) designs how people work with external knowledge. It connects the purposes and circumstances of using a resource to its entry points, units of meaning, sequence of disclosure, transitions, and support for attention. The subject of design is the sequence of operations with knowledge available to a person, from recognizing a question and recovering context to reaching a verifiable decision, applying knowledge independently, or continuing interrupted work.

**The unit of design** is an episode with a defined initial state, a question or task, essential constraints, and a verifiable outcome. The same material can serve several episodes. One visitor to a catalog wants to compare options. A person in a different role follows a direct link to check one condition for approval. A specialist returns to a comparison already in progress. The subject connects their work. The architectural requirements differ when the starting knowledge, required answer, or completion criteria differ.

For each episode, record the purpose of the resource, the person’s task, and the criterion for successful use separately. For example, a resource about a repair service gives the customer a complete model of the offer, including applicability, options, restrictions, what the work includes, and essential conditions. When people enter with a question about a malfunction, they need to know whether the service covers their case and what information is needed for an estimate. If an exact price depends on diagnosis, explain the limits of the estimate before they submit an inquiry or book an appointment. A successful episode lets someone decide whether to seek a repair and prepare the details needed to contact the repair shop. The number of inquiries serves an owner objective and is assessed alongside the quality of the choice.

**Resource completeness** means that material questions have accessible answers, conditions, and grounds at the relevant depth. **Answer sufficiency** means that the person can take the next step with the required accuracy in that episode. Comparing two services may only require comparable attributes and constraints. Approving the work requires understanding what the price includes and what circumstances will change it. Condensing information is warranted when it preserves the critical distinction and offers access to the grounds when needed. If a condition changes whether an action is permissible, determine its place in the route before choosing the depth of presentation.

IA connects research and design in one process. Audience research identifies situations, language, and obstacles. Domain research establishes what answers are possible, where conditions apply, and which facts still need checking. IA turns these into a sequence of answers, entry points, and routes with acceptance criteria. Editing formulates units of meaning, visual design makes their relationships perceptible, and development implements the behavior and state of the resource. A verifiable path from evidence to design decision makes it possible to revise one part when a condition changes or a new observation becomes available.

| Function | IA work | Verifiable outcome |
| --- | --- | --- |
| Entry and orientation | Identify the subject, current location, and available next steps. Provide entries from search, a link, or the preceding action. | The person recognizes whether the material applies and finds an answer through both a general and a direct entry. |
| Grouping and disclosure | Connect a question to its main unit, conditions, details, and grounds. Remove detours and the need to reconstruct relationships already provided. | The person can make a decision at the available depth and recover omitted details and grounds when needed. |
| Motivation and focus | Show relevance to the current task, support the pace of understanding, and provide recognizable points of completion and predictable next steps. | The person can see why the next step matters. Visual and narrative emphasis helps maintain the task. |
| Transition and resumption | Distinguish tasks, align terminology at section boundaries, and carry the question, criterion, and work state through the transition. | After switching, the person recovers the work and continues from the nearest appropriate step. |
| Action and verification | Show the decision conditions, expected effect, signs of failure, and feedback. Provide for application and transfer in a learning task. | The person can take a permissible action or stop with a reason. In a learning task, the person can explain and apply the distinction in a new case. |
| Self-regulation | Show the difficulty and required time, and offer a choice of depth, reflection pause, or break at a suitable point. | The person can plan the effort, recognize a gap in understanding, and return to the task after a break. |

The Domain Modeling Framework (DMF) defines the elements and relationships in an external domain model and the requirements for reconstructing it. Information architecture (IA) organizes the use of that model in episodes of work. It defines the boundaries of units of meaning and the routes between them. For example, the unit contract preserves the relationship between a condition and an outcome. The functional relationship between the condition and an action is described in [CgXS, §2](methodology-cgxs-full.md#2-core-entities) and [§§4–5](methodology-cgxs-full.md#4-context-and-relationships). CgXS describes the entities that make up an information context, their cognitive functions and relationships, and their machine-readable representation. Applied systems develop the methods for visual expression and the conventions for preserving identity. CgX provides the overall perspective for evaluating cognitive work with a support, including search, understanding, verification, and return.

### 1.2. Cognitive Foundations of Design

Think Horizons Model (THM) treats thinking as building, maintaining, testing, and updating a working model. In an episode of using a resource, people recover the relationships required for their current goal using available information, traces of prior work, and their own experience. The same page length or structure can therefore require different work from a newcomer, a practitioner, and someone returning after a break. Design requires specifying which elements and relationships belong in the working model for the selected episode and which the person can already recover. In THM, the required horizon of a task relates to the depth and organization of the distinctions that have to be maintained and checked. See THM, §§4–5.

Significance, priority, mobilization, executive control, and maintenance form the M-contour in THM. A relevant question, a concrete example, or a visible criterion clarifies the next step and can support allocating resources to the task. In learning, a sequence of meaningful completions can encourage people to continue by showing which distinction they can now explain or apply. In a reference task, an existing problem usually establishes significance, and quick access to an applicable answer supports motivation. A strong visual cue also receives priority. If it opens a competing task in the middle of a line of reasoning, the person must recover the original connection. This account produces design hypotheses about attention and pace. The neurophysiological mechanism and effect size require independent grounds. See THM, §6.

**Figure 1.1. Building a Working Model in an Episode of Resource Use**

```mermaid
flowchart LR
    A["Goal, situation, and prior knowledge"] --> B["Recognition of a relevant question"]
    B --> C["Priority and mobilization"]
    C --> D["Building and maintaining a working model"]
    D --> E["Decision, action, or explanation"]
    E --> F["Checking and updating the model"]
    F --> D
    G["Entry, units of meaning, and external supports"] --> B
    G --> D
    H["Switch or break"] --> I["Recovery of goal, state, and next step"]
    D --> H
    I --> D
```

The diagram connects episode conditions, supports to design, and an observable outcome. The arrows mark points for separate explanations and checks. For example, test a clearer heading by whether people reach an applicable answer and a resumption cue by whether they recover the question and next action.

| Mechanism | Design decision | How to distinguish the benefit from a tidy presentation |
| --- | --- | --- |
| Reconstruction and a sufficient horizon | Show the necessary distinction, its prerequisites, and the condition that changes the outcome. Link to any missing domain relationship. | Ask the person to justify a choice when one condition changes, keeping access to the basis in a reference task. |
| Priority and maintenance | Connect the heading, example, and visual emphasis to the current question. Open a neighboring route at a boundary in meaning if it is unnecessary for the current step. | Verify that the person continued the required work. Treat attention to the cue and task completion as distinct outcomes. |
| Switching and reentry | Preserve the task, domain criteria, decisions already made, and nearest unfinished step. Provide direct entry with sufficient local context. | After an interruption, measure the time to resume correctly and check whether the criterion was preserved. Returning to the same page only confirms access to its address. |
| Feedback and self-regulation | Depending on the goal, offer a check question, worked example, pause, comparison, or independent solution with feedback. | In a reference task, check the result with the support available. In learning, separately check application with reduced support and transfer. |

Describe the total cost of an episode as a profile of searching, interpreting, maintaining, switching, recovering, and checking. When comparing architectures, first specify the required outcome and tolerable errors. Then compare the components that the design changes. For example, reliable recovery after a break may require a short state record before leaving. Consider its cost together with the speed and accuracy of resumption. There is no general empirical basis for reducing all components to a single number. See THM, §§5.4, 8.11, and 14.8, and Cross-Scale Cognitive Mechanics, §§5–7 and A4.3–A4.4.

Distinguish the benefit of external support in a current task from mastering the method. In working use, the person needs access to the conditions of application and a way to verify the conclusion. Reduce assistance when the task calls for it. In learning, initial costs can exceed immediate gains. Check the result on a subsequent case by testing recovery of the grounds, detection of a changed condition, and revision of the previous conclusion. Treat the availability of supports and their gradual reduction as separate conditions in the check. See THM, §§17.4 and 39.4.

**False clarity and self-regulation.** When an explanation and ready-made answer are available at the same time, their coherence can make people overestimate how well they will reproduce the answer independently. This suggests a testable design for learning. After a worked example, offer a similar case with one changed premise and feedback on the choice made. In a reference task, keeping the hint available may be part of a successful episode. Support for self-regulation should preserve the ability to assess gaps in understanding, choose a depth, pause, or recover the reasoning. Assess the effect of each support in relation to the goal and how independently the result must be achieved. [Koriat and Bjork, 2005](https://doi.org/10.1037/0278-7393.31.2.187)

Information foraging research relates expected relevance to nearby cues about a source, such as its title or summary. This provides a basis for checking whether a link label helps people predict the content and compare available routes. A laboratory study of task resumption shows the role of preparation for interruption and preservation of information about the state and immediate goal. For IA, this gives a basis for testing preservation of the criterion and next step. Applicability to a public website or learning resource is checked in the corresponding tasks. [Pirolli and Card, 1999](https://doi.org/10.1037/0033-295x.106.4.643) · [Trafton et al., 2003](https://doi.org/10.1016/S1071-5819(03)00023-5)

### 1.3. Audience Research and the User Map

Architectural decisions begin with a question about the work people perform and what evidence might change the design. Specify the subject, audiences, geography or context, period, available sources, unit of observation, and selection criteria. If a service, price, or venue changed during the period studied, assign records to the corresponding states. This boundary also matters when data are missing. The frequency with which rates were mentioned in an old sample cannot answer a question about current rates.

Research provides two independent inputs to design. The User Map links people’s roles, situations, and questions to decisions. The domain model records the content, restrictions, and grounds for answers. Different sources establish **what people need to know** and **what the resource can answer**. How these correspond determines the entry points and disclosure sequence.

| Source | What it provides for architecture | Limitation |
| --- | --- | --- |
| Search statistics and internal analytics | How people phrase questions, repeated queries, patterns of entry, and points at which people seek a workaround. | The current structure and search results affect the routes people use. Compare channels and periods with known differences in view. |
| Inquiries, interviews, and observation | Preceding circumstances, prior knowledge, choice criteria, handoffs between roles, and obstacles noticed in an episode. | Self-report, observed action, and analytic explanation have different grounds. |
| Desk research | Possible tasks and situations, domain constraints, empirical evidence, and testable concepts. | Check alignment of audiences, definitions, and conditions. An observation from the sector can suggest a question whose prevalence in the project remains open. |
| Public customer comments | The language used in questions, descriptions of initial experiences, recurring difficulties, and contradictory cases. | Record the platform, period, and visibility, deduplicate, and distinguish a statement from the inference drawn from it. Frequencies apply to the sample studied. |
| Direct competitors | Comparable active offers and ways of presenting options, criteria, prices, and conditions. | The direct comparison set is bounded by category, audience, geography, and date. A common competitor structure provides a hypothesis to verify. |
| JTBD substitutes | Other ways of reaching the same outcome, the possibility of postponing the task, and criteria for choosing across categories. | Record observed choices, established consideration of an option, and proposed substitutes separately. |
| Domain sources | Confirmed facts, permitted promises, versions, exceptions, and conditions that change the outcome. | Material conditions that can change require a source, an owner, and a rule for updating them. |

Distinguishing direct competitors from substitutes changes the questions IA asks. Comparing active offers for the same service reveals what is required to make prices and conditions comparable. Studying alternatives for the person’s task can expose a higher-level question: which problem is worth solving, when to abandon the chosen method, and what outcome the options share. For example, repairing or replacing an office chair can restore access to a working chair. A repair service website can explain when repair makes financial sense and under what conditions diagnosis is available. A quantitative claim about how many people consider replacement requires choice data.

**Figure 1.2. From Research to a Route**

```mermaid
flowchart LR
    A["Observations about the human task"] --> B["User Map: roles, situations, questions, and criteria"]
    C["Domain sources"] --> D["Domain model: facts, conditions, and grounds"]
    B --> E["Match between a question and a verifiable answer"]
    D --> E
    E --> F["Map of entry, disclosure, decision, and handoff"]
    F --> G["Design and verification of the episode"]
    G -->|"Gap identified"| E
```

The arrows trace requirements to their sources. The “price before booking” entry can be traced to an audience question and to a source for the current price. When the rate changes, update the domain answer. When a different task or a new constraint is discovered, revise the User Map and route.

**Building and verifying the User Map.** First identify roles by how they participate in the decision. Distinguish the user, buyer, payer, and approver when the difference changes a criterion, question, or handoff. An entry connects the role, situation, and trigger to prior knowledge, the person’s work, an obstacle, the required answer, and the next action. Public communication can reveal a question or an experience. It shows only part of the context and decision sequence. Retain the grounds for each conclusion and distinguish an observation, an inference, a design hypothesis, and an open question. Combine similar formulations when the task and essential conditions for its answer match. Otherwise preserve the distinction in the architecture.

Set priority using prevalence in the available data, significance for the task, and cost of error. Show an eligibility restriction that could make booking impermissible before the action, regardless of its frequency. A frequent question with a low error cost can be addressed at the general entry with quick access to details. When sources disagree, the map records which design decision depends on confirmation. Projects with little data favor reversible decisions that allow questions and direct entries to be refined.

**Example. A first visit to Escalada.** This reconstruction draws on a dated snapshot of public contact information and a working description of the first website release. The snapshot includes pricing information from different versions, historical listings for the venue, and one review that comments on the price of a trial session and the interaction with a coach. The table identifies the status of each source. Its questions were formulated for the analysis and show how a design requirement follows from the material.

| Basis | User Map entry | IA implication | What to verify or confirm |
| --- | --- | --- | --- |
| Snapshot: different listings showed the address current at the time of the check and a historical address. | First visit after searching. The person knows only the name and asks where the session takes place. | Direct entry from maps or search should unambiguously identify the current venue and lead to visit conditions. | Identify the source of the current address. In a structural walkthrough, check the general and direct entries and access to contact information. |
| Snapshot: pricing information differs across sources. One review discusses the price of a trial session. | A visitor or payer before booking. The question concerns the price and what the first visit includes. | Give a sufficient initial account of the price and included conditions before booking, with a route to details and the source. | Confirm the price and inclusions. Check whether the person can explain what they are paying for. The prevalence of this question in the audience remains open. |
| The working model for the first release identifies a beginner entry and a sports pathway. | Two design situations: a beginner checks whether they can start, while an experienced participant seeks a specialization. | The first entry explains visit conditions, and the second offers direct entry to specialist offers. | Synthetic scenarios refine the transition criterion. Observe the actual distribution of visitors and how easily they understand the routes. |
| The service description includes age and accompaniment where these affect eligibility. The age limit for the specific offer remains open in this reconstruction. | A parent chooses and approves a child’s visit. Questions concern age, accompaniment, and preparation. | Distinguish the payer’s question from the participant’s task, disclose applicable restrictions before action, and preserve them across handoff. | Obtain confirmed rules. Test a case in which changing age or accompaniment changes the decision. |

The map yields a general-entry sequence: recognize whether a first visit is relevant, check the conditions, and identify the next step. At a direct entry for an address or price question, the first message changes while the domain conditions and scope of action remain. If one person makes the choice and another accompanies the participant, the handoff outcome includes the venue, preparation, and confirmed time or booking procedure. Architectural verification reproduces these transitions using existing materials and reveals gaps. Predictions about motivation, choice, and the distribution of questions are checked separately through audience observations.

The handoff includes a map with stable row identifiers, references to evidence, a list of disputed and unknown items, a link to the domain answer, and a verifiable route outcome. These materials make it possible to distinguish inconsistent facts about a service from a failure in how they are presented. A focused check can use one consequential sequence and a comparable counterexample. A full run of the User Map protocol requires a fresh selection of source observations, a check that the roles are comparable, and reconstruction of the route from the map provided.

### 1.4. Task Types by Purpose and Combined Routes

The purpose of an architecture depends on the change a person seeks when using the resource. In **learning**, the expected outcome is the ability to reconstruct and apply the model independently, including transfer to a materially changed case. In **use**, the expected outcome is a correct result in the current episode. A reference cue, the conditions of an offer, or a procedural aid can remain available throughout the work. One subject can serve both purposes. For example, someone uses a handbook to read a rule and act with the available support. In a course, the person reconstructs why the rule holds and checks its application when conditions change.

The unit of classification is a route and its outcome. If a resource supports several outcomes, determine the type for each material entry. Scale identifies the object of design: a body of information, domain, item of material, unit, or element. Type identifies what should change for the user. Together these dimensions describe mixed resources without a separate specification for every combination of medium and purpose.

| Family and task | Completion criterion | Architectural consequences |
| --- | --- | --- |
| Learning | The person explains the critical distinction and applies it when a condition changes. | Organize material by prerequisites, transitions between models, and transfer checks. A unit connects an explanation, an example or practice task, and feedback. |
| Use: finding and checking information | The person finds an applicable answer and recovers its basis when necessary. | Identify stable search objects and terminology variants at the domain level. Support direct entry to a page. Give the unit a brief answer, scope of applicability, and source. |
| Use: choice | The person compares permissible alternatives, explains their choice, and can decline or defer the decision. | The domain needs comparable attributes and meaningful differences. On the page, disclose answers by choice criteria. Present restrictions before the decision. |
| Use: execution | The person identifies the applicable branch, performs permissible steps, and recognizes an outcome or exception. | An entry establishes the initial state, available branches, and stopping conditions. An operation unit shows the required action, how to verify the result, and permissible next steps. |
| Use: coordination and handoff | The recipient recovers the task, state, grounds, responsibility, and next step. | Shared contact points reflect states and owners. A handoff unit includes the work outcome, open question, and details needed to continue. |

Design also accounts for **the owner’s objective**. A commercial surface may aim to increase the likelihood of purchase. Its visitor may want to check applicability, compare, decide, or learn about an unfamiliar option. A storefront helps find options, a card supports work with an option already identified, and a landing page can lead from recognition of a need to assessment of an offer. Commercial functions also occur within other types. A marketing route calls for its own architecture when assessing an offer requires a distinct working model with a new question, conditions, grounds, and success criterion. Even one branch inside an article can qualify when it has that structure. Whether discovery of a previously unknown offer should form a separate family remains open. This would require demonstrating a stable difference in design decisions across comparable materials.

**Figure 1.3. A Commercial Branch within a Reading Route**

```mermaid
flowchart LR
    A["Article: question and line of explanation"] --> B["Completed step in understanding"]
    B --> C["Continue reading"]
    B --> D["Clearly identified offer"]
    D -->|"Assess the offer"| E["Conditions, options, and grounds"]
    D -->|"Keep reading"| C
    E --> F["Act, decline, or defer the decision"]
    E -->|"Return with the original criterion"| B
```

In the diagram, the branch opens at a boundary in meaning. A voluntary transition continues related work against a specific criterion. The return must preserve the question and the relationship the person already constructed. A branch intended for independent use needs direct entry and sufficient local context.

A mixed architecture begins by assigning each unit explicitly to a task. Across a body of information, the catalog and consultation have available entries, shared definitions, and transitions. The consultation receives the selected option, criterion, and question, and the person can return to the comparison. In a self-study resource, reference material explains a prerequisite or term. After looking it up, the person must be able to return to the original exercise step. In an article, a commercial element can provide a local example, offer a voluntary branch, or present an ill-timed additional task. In each case, specify what context carries over and what outcome is checked before and after the transition.

Task relevance depends on whether the offer answers the current question. Topical proximity depends on a shared subject. In an article about chairs, a product card after an explanation of adjustability can illustrate the named attribute. If evaluating the offer requires checking applicability and comparing specifications and conditions of acquisition, the card opens a separate branch. Showing it halfway through a condition–consequence explanation introduces a competing cue before the original step is complete. In THM terms, a possible mechanism is capture of priority, followed by the need to reconstruct the original relationship. Irritation may also result from undisclosed origin, attitudes toward advertising, or loss of control. An observed interruption gives no direct measure of brand perception.

AIDA supplies questions about how interest arises, how it is maintained, how value is assessed, and how action follows. These questions apply to an entry that needs to cultivate interest in an unfamiliar opportunity. A direct entry with a clear criterion can begin with an answer about a condition. The inverted pyramid provides a form for progressive disclosure. Make the main answer and any condition that changes the decision available early, and reveal details and grounds as needed. Check both practices against the actual episode, including whether people can sustain their understanding and recover the basis.

Primary studies provide distinct grounds for checks. A pop-up advertising experiment related perceived intrusiveness to fit with the task and timing of the ad. Timing varied together with predictability. In an experiment with sidebar banners, annoying ads intercepted the pointer more often, and accuracy fell on some questions about the text. Research on targeting and visibility shows that the effects of those parameters can interact. These studies support local tests that vary placement, task relevance, visual emphasis, and origin of an offer separately. [Edwards, Li, and Lee, 2002](https://gwern.net/doc/economics/advertising/2002-edwards.pdf) · [Goldstein et al., 2014](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/04/goldstein_suri_mcafee_ekstrand-abueg_diaz_economic_cognitive_annoying_ads_JMR_2014.pdf) · [Goldfarb and Tucker, 2011](https://www-2.rotman.utoronto.ca/~agoldfarb/GoldfarbTucker-intrusiveness.pdf)

A focused reconstruction of IKEA’s office-chair guide shows two related routes: learning the criteria and assessing a model. The guide relates materials and adjustments to several situations, and a direct transition to MARKUS opens the specifications, conditions of acquisition, and dimensions. A direct entry to the product page presents the model and its attributes without the article. This walkthrough confirms two entries and different depths of answer. The available text does not show how the browser restores the reading position or whether visitors understood the criterion. Testing the latter requires a scenario that starts with a question, takes the person to the product page, and then asks them to continue comparing. [IKEA UK guide](https://www.ikea.com/gb/en/ikea-business/how-to/meet-the-right-chair-for-you-pub0f0dedd0/) · [MARKUS product page](https://www.ikea.com/gb/en/p/markus-office-chair-vissle-dark-grey-30261152/)

For a focused comparison, record the primary task, a comparable offer, and the specific difference in design. Structural reconstruction checks whether people can follow the route, find the condition, return, and continue. In testing with readers, measure article comprehension, recovery of the line of thought, perceived control, recognition of who is making the offer, attitudes toward publisher and advertiser, and the quality of the decision about the offer separately. The combined outcome covers both tasks. End-to-end testing of the design protocol requires working through all entry and branch types within the protocol’s own scope.

## 2. Anatomy of Information Architecture

This part examines five scales of design: federation, domain, material, unit of meaning, and element. Start at the upper boundary of the specific task. For a chapter, this can be the material and its relationships to neighboring chapters. For a resource with multiple subject areas, define the federation, the connections between domains, and shared aids for orientation. At each scale, verify the bounds of the object, the outcome the person requires, the source of the answer, and the conditions for transferring the work to a neighboring scale.

### 2.1. Federation as a System of Domains

A federation brings multiple subject domains together within a shared area of work and rules for coordination. At the federation scale, design how knowledge is distributed, how people move between domains, which concepts are shared, what external entries are available, and who is responsible for updates. The purposes of using the resource determine its scope. A retailer may support selection, receipt, maintenance, and returns. A self-study resource may support learning concepts, practicing research, and consulting reference material. In both examples, section boundaries depend on which answers require the same working model and where people need to change tasks or domain premises.

#### Domain Boundaries and Shared Concepts

Describe a candidate domain through its questions, objects, relationships, and changing conditions. If groups of material repeatedly address the same question within one system of concepts, they can be organized as subsections or projections. When the questions require different relationships, criteria, and update owners, define the domain boundary and interface explicitly. In a store, a model’s specifications and return terms concern the same product, but depend on distinct sources and change independently. Preserve the model’s identity across the transition. Link a return to the version of the terms that applies to the purchase in question.

The boundaries form a subject map of the federation. A navigation map shows how people move through it. The composition of the material determines its sequence of disclosure. In a small resource these relationships can align, while in a branched collection they can differ. The same domain object can have an entry from global search, a local page, a comparison, or a direct link. Determine the owner of a source fact independently of how often it appears. When a fact changes, check dependent projections and routes.

#### Entry Points, Search, and Context Switching

A general entry answers questions about the subject of the collection, possible tasks, and available areas. A deep entry should offer a local answer to the search question, explain where the material belongs, and identify the next steps. Returning to work already underway requires supports such as a saved selection or the last completed exercise. Global navigation provides predictable transitions between domains. Where a name has multiple meanings, search results and links identify the context. For example, a search for “sampling” in a learning resource can lead to selecting a study sample or to the sampling distribution of a statistic. The results should make that difference apparent before the person follows a link.

At a transition, record why it is needed, what is carried forward, and the state in which the recipient arrives. This can include an object and comparison filters, a term and its original example, or an unfinished task and a point of return. Check both crossing the boundary and opening the target directly. If a domain constraint depends on data missing from the new context, give the person a way to recover it or learn that assessment is unavailable at that point.

**Figure 2.1. General and Direct Entries into a Multidomain Collection**

```mermaid
flowchart LR
    A["General entry: task and collection overview"] --> D["Selection: need and criteria"]
    B["Direct entry: specific model"] --> E["Catalog: specifications and comparison"]
    D -->|"Selection criteria"| E
    E -->|"Model and purchase conditions"| F["Receipt and returns"]
    F -->|"Return with the comparison preserved"| E
    G["Fact sources and owners"] -.-> E
    G -.-> F
```

The diagram shows transitions for an office chair store. Dotted lines show the provenance of the attributes and conditions. Retaining the model across the transition preserves shared identity. Recovering a comparison on return preserves the episode’s state.

| Design question | Office chair store | Psychology self-study resource |
| --- | --- | --- |
| What forms the domains? | Selection and comparison, receipt terms, use, and maintenance. | Core concepts and models, research methods, interpretation practice, and reference material. |
| What connects the domains? | The model, its version, applicability conditions, and availability under the chosen conditions. | Concepts, research question, observation, method, and the criterion for a permissible inference. |
| How does the general entry work? | Choose a task: select by situation, find a known model, or check conditions. | Enter by learning objective or subject. The overview shows prerequisites and the expected capability. |
| How does the direct entry work? | A product card gives its purpose, key attributes, and entries to comparison and terms. | An article about a concept shows its scope, immediate prerequisites, and a route from reference to learning. |
| What is carried across a transition? | The model, comparison criterion, selected region, or other material condition. | The term, current example, exercise state, and point of return. |
| Who keeps the content current? | Owners of the catalog, commercial terms, and maintenance materials check their respective sources. | The domain editor owns definitions and relationships. The owner of the methods section maintains the transfer task and its links to current sources. |

The criteria differ across the examples. For the store, choosing among permissible options with the available support is sufficient. For the self-study resource, coherence also depends on whether the person can apply the model to a changed case after completing the explanation and practice. Both collections require access to reference material. The role of that transition depends on the task and how independently the result must be achieved.

#### Design and Verifiable Outcome

1. Choose the upper boundary of the task and describe the shared outcome, users, questions, and conditions that can change.
2. Identify candidate domains by subject relationships and recurring tasks. For each, specify the boundary, owner, and conditions for revision.
3. Match shared entities and distinguish differing meanings. Identify who owns each fact, which projections are needed, and how they are kept current.
4. Design general and direct entries, global orientation, search, and cross-domain transitions. For transitions, record the purpose, context conveyed, and conditions for returning.
5. Test a representative and a boundary route for a correct outcome. Use a query with multiple meanings, a changed condition, or a return from a neighboring domain after a break as a negative case.

The result consists of a domain map, a mapping of entries to tasks, a map of shared entities and sources, a list of transitions and conditions, and verification scenarios. Application menus and URL trees represent some of those decisions. Structural reconstruction shows which transitions exist and whether grounds are available. Assess search, orientation, and transfer in appropriate episodes with users. See DMF, §§3.1–3.4, Part A §1.8, and Part B, section E. Comparing link labels with destination content makes it possible to operationalize the use of nearby cues to predict whether a likely answer is relevant. [Pirolli and Card, 1999](https://doi.org/10.1037/0033-295x.106.4.643)

### 2.2. The Subject Section and Local Domain Architecture

A domain brings together a model of a subject area and organizes access to it for a set of tasks. The domain model defines objects, states, relationships, variants, conditions, and sources. Domain IA determines the cues, questions, and routes by which people access the model and work with its parts. For example, local catalog navigation can allow a transition from filters to product comparison. The domain basis is that the filter values describe the same attribute and are comparable under the stated conditions.

#### From the Domain Model to Section Structure

First specify the scope, task classes, essential distinctions, and the role of the domain in neighboring routes. Then build the subject map: the entities, their relationships, state changes, and cases in which an answer changes. Add starting concepts, the language of questions, and choice criteria from the User Map. Use this mapping to determine the primary grouping, facets, local branches, and related reference layer.

| Section structure | Appropriate when | Verification criterion |
| --- | --- | --- |
| Objects and categories | The object is recognized by name or class and needs stable pages and relationships. | The person finds the object using familiar language and understands the category boundary. |
| Tasks or states | The person knows the problem or situation on entry and still needs to identify the relevant object. | The branches show essential distinctions, lead to action, and allow a correct stop. |
| Independent facets | Objects have several comparable attributes that can be combined. | Values are predictable, constraints are visible, and combinations and empty results can be explained. |
| Prerequisite sequence | The next distinction requires concepts or ways of reasoning that are already available. | A direct entry allows recovery of the prerequisite, and after the explanation the person can apply the distinction to a new case. |

A section often combines several structures. A catalog can have an object model, faceted search, and an entry by situation. A learning domain can have a primary study sequence, a glossary, and a map of applications. Explain which episode each entry serves and how the grounds for the entries differ. Duplicating several menus visually establishes no such traceability.

#### Decomposition by Meaning and Choice of Representation

Decomposition by meaning divides a collection by working questions. At each scale, first specify the result the person needs: choose a direction, find or compare records, or recover the relationship between parts. Then identify the distinctions that affect the result and the information that must be available together. For every resulting part, record its question, place in the whole, conditions of applicability, and essential relationships with neighboring parts. A map of the scale must allow people to reach a part and recover its role in the whole when entering directly. See DMF, §§3.2–3.4.

In THM, individual cues become a working model when the person selects and connects them and checks whether the resulting structure is sufficient. Presentation complexity therefore depends on which distinctions, conditions, and relationships must be held at once. Grouping can reduce the required work when the group name helps people predict what is inside. Every added transition has a cost. On switching context, the person has to keep the question in mind and reestablish the connection in meaning. See THM, §§5.2–5.4 and 7.3.

| Representation | Human work | Design rule | Verification |
| --- | --- | --- | --- |
| Hierarchy of units of meaning | Distinguish directions and select a branch by its purpose | Use **no more than five simultaneously presented branches under one parent** as a starting heuristic for overview entry. Check whether names are distinguishable and boundaries matter. For more branches, compare direct selection with grouping. Add a level if it gives meaningful orientation and reduces uncertainty about the choice. | Give a representative and a boundary question. Check the first choice, unnecessary transitions, and whether a person can recover the branch’s place in the whole after direct entry. |
| Homogeneous list | Find a record or compare records on shared attributes | Use a stable order and comparable fields. There is no universal length limit. Provide an index, search, or filter suited to finding a known attribute. For comparing several options together, create a selection with matching fields and retain its link to the full list. | Check known-item search and comparison across several attributes separately. Record cases in which choosing requires remembering information from different parts of the list. |
| Node diagram | Trace a path or dependency, find a branch, or determine where a part belongs. | Preserve the domain question, shared context, identities, and transition conditions. Describe domain references, the functions of captions, and overview–detail relationships using [CgXS, §§4–6](methodology-cgxs-full.md#4-context-and-relationships) and [§8](methodology-cgxs-full.md#8-presentations-and-the-preservation-of-functions). The applied system determines the visual form. | Follow a representative route and a boundary case. Enter a part directly, then return to the overview. Check the functional relationships against CgXS and verify the actual presentation in the applied system. |

In a hierarchy of sections, each branch explains an aspect of the common subject. In a list of items of the same kind, each entry represents a distinct object. The list brings objects together by a shared property so they can be found, selected, or compared. For example, the conditions for an action, its mechanism, and its limits of applicability contribute to one explanation. In a list of studies, each study retains its own authors, question, and findings. Grouping publications by topic makes them easier to find. Membership in the same list establishes no causal relationship between studies.

When readers must choose a branch, start with a small set of distinguishable options. Two independent options may cover the question. When a parent presents more than five branches at once, compare direct selection with a meaningful grouping. In a list, readers should be able to find a known entry using a stable order, an index, a search, or a filter. If grouping is useful, start with one level of natural groups. A further level is warranted when the subject contains another useful distinction and readers can find items more easily by using it. To compare several entries, bring them together in a selection with the same fields.

These numbers are heuristics. Navigation research shows that performance depends on the combination of breadth, depth, and quality of group labels. In an experiment with node diagrams, 20 was one of the sizes tested, and results differed by task and link density. A small but dense diagram can therefore need subdivision sooner. A diagram with more nodes can remain readable if the relevant route is distinguishable and cross-group connections are available. [Larson and Czerwinski, 1998](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/12/chi98_webdesign.pdf) · [Ghoniem et al., 2004](https://doi.org/10.1109/INFVIS.2004.1) · [Ware et al., 2002](https://www.cs.kent.edu/~jmaletic/cs63903/papers/Ware02.pdf)

One collection can use all three representations. In a chair catalog, a hierarchy helps people choose “selection,” “maintenance,” or “returns.” A list under selection gives comparable models, and a diagnostic diagram shows how the decision depends on a symptom and inspection outcome. When comparing design variants, hold domain data and tools constant. Vary the grouping, depth, or number of relationships shown at once and verify the outcome for the corresponding task.

#### Two Designs at the Same Scale

In a **catalog domain**, the visitor arrives with a situation of use or a specific attribute. The domain model distinguishes the chair model, compatibility with requirements, adjustment ranges, dimensions, and available options. Choice of filters comes from the task criteria and the completeness of the relevant data. For example, report an unknown adjustment range as “not specified.” This preserves uncertainty and lets the person open the specifications or continue using known criteria. Local exits lead to comparison, fulfillment terms, a deferred decision, or declining to proceed.

In a **learning domain** about observation and causal inference, organize material around differences between observation, comparison, and explanation. The primary route presents the prerequisites, then works through the problem of confounding with an example, followed by another case with a changed condition and feedback. Direct entry from the reference material should explain the distinction being used and give access to the nearest example. The criterion for selecting the next material is readiness to apply the relevant distinction. An exercise catalog can be an additional entry when readers can identify their own gaps.

For both designs, record the level of the model, the date, and the origin of material restrictions. A local check includes a question, entry by a known object or situation, transition to a neighboring area, and return. In the catalog, determine the quality of a decision with support, including where a value is unknown. In the learning design, verify discrimination between cases and application to a changed example. Structure establishes access to the exercises. Mastery is established by what the person can do.

**Design sequence.** Establish the domain’s role in the federation and the boundary of the task. Build the domain model and map of questions. Choose the primary section structure, additional ways to enter, and consistent terminology. Build a local route to the outcome and connections to neighboring domains. Record which conditions can change the grouping, order, disclosure, or answer. Hand over the section map, arrangement of entries, reference dependencies, and verification episodes for designing the materials.

#### Names in Routes and Search

To move from the User Map to labels, record the address of the concept or object, confirmed audience wording, permissible name variants, usage context, and related concepts that must be distinguished. In navigation, choose wording that allows people to predict the content from their current task. In the search projection, variants of an expression lead to the same object in an appropriate context. An ambiguous term calls for clarification or multiple distinguishable results. Record synonymy, different senses, and task-based redirection separately.

Check translation, writing direction, and interpretation of symbols independently. Compare whether the intended recipient understands the condition, the pictogram, and the promise of the transition in the same way. Supply an explicit label or a local equivalent for an associative image where needed. When wording changes, preserve recognition of the object at entry, during the route, and on return. In THM, a familiar name serves as one cue for reconstruction, and homonymy can cause a persistent error. In the study by Furnas and colleagues, names spontaneously proposed by participants differed considerably. Check the variants and errors against each project’s own material. See THM, §§4.2–4.3. [Furnas et al., 1987](https://doi.org/10.1145/32206.32212).

### 2.3. A Piece of Material as a Sequence of Units of Meaning

A piece of material is a bounded composition, such as a page, chapter, lesson, or presentation. It connects one or more entries to a complete outcome. Standalone material supplies enough local context for a person entering directly to understand the question and conditions. Material within a route can refer to a previous unit if readers can recover its role and open it when needed.

Specify prior knowledge, the expected outcome, and a constraint to verify. Then identify the required units, their order of use, and optional branches. Working backward helps: go from the outcome to the final decision, from that decision to the necessary distinction, and from the distinction to facts and prerequisites. The resulting dependency graph informs the sequence of disclosure. A learning case may require a preceding unit to build the model. In a reference task, an existing model allows direct entry to the applicable rule.

| Material | What must be available at entry | Order and branching | What completes the episode |
| --- | --- | --- | --- |
| Page for choosing a chair | Situation, criteria for applicability, and limits of available information | Main criteria, comparable options, details, and purchase terms. Direct entry for a model opens its specifications and a route to comparison. | The visitor can explain which option fits, why, and which conditions still need checking. |
| Learning chapter about causal inference | Learning goal and required prerequisites | Difference between association and causal explanation, a worked example, a case with a changed condition, and feedback. A terminology branch returns to the original example. | The reader explains the critical distinction and applies it to a new case. |
| Procedure for a discrepancy between the public rate and the owner’s rate | State of the sources, executor’s role, and permissible action | Version check, branches for confirmation and uncertainty, correction with verification, or stopping and handing off the question. | A permissible state has been reached and confirmed, or the question has been handed off with its basis and next step preserved. |

One domain model can support different compositions. For example, the relationship between a confirmed rate, visit conditions, and booking availability appears on a service page as an answer with a route to details. In a presentation for the responsible person, the same relationship forms part of the argument about readiness for release, with source details in an appendix. In instructions, it becomes a release condition: without confirmation, release only the verified part or use a clarification procedure. Essential relationships and their scope remain traceable in all three projections.

For verification, map units and transitions, including required prerequisites, direct entries, branches, and completion. When reconstructing existing material, first check whether the normal branch leads to the correct outcome, then test a changed condition and a separate return point. Compare formats in relation to purpose and medium. For example, returning to content after an oral presentation requires an available handout or an addressable slide if the person needs to check its basis afterward.

**Direct entry into an installment of a series.** For each installment, identify the question a reader might bring when following a direct or forwarded link, and what they need to learn there. Introduce the subject and the condition that matters, then deliver the promised outcome. If an action requires preparation, specify what the reader needs to establish and where to do so. An announcement succeeds when readers can decide whether to open the full material. An analysis or a reference sheet answers its question within the installment itself.

Test the series in two ways. First, open a middle installment on its own. For example, a card about approving a design for a façade clock should tell readers where to stand to check that the dial is legible. Then read the installments together and identify what each adds to the overall task. A card about positioning the brand mark supplies another criterion for reviewing the design. A short link label lets readers decide whether they need that criterion now.

When a section demands substantially more work, indicate why before readers enter the detail. “The next section examines three conditions under which the usual solution changes” gives readers a basis for choosing how deeply to read. A short overview should retain the condition that affects the next decision.

### 2.4. Units of Meaning and Depth of Disclosure

A unit of meaning is an addressable portion of knowledge sufficient to advance one question or carry out one operation in a given episode. Its boundary is determined by the working relationship needed. If a claim depends on an essential condition outside the visible material, the unit cannot support the decision at that depth. When a block combines two independent questions, it can have separate entry points that preserve the domain relationship.

A working description of a unit records the entry question, main answer, applicable condition, basis, available action, and resumption point. These details describe functions. The task determines their presentation. A short reference may use one line with a source to serve several functions. Explaining a mechanism may require a diagram, a distinction between cases, and a verification task. An exception requires an explicit criterion and a permissible exit.

| Depth | Purpose | Condition for preserving meaning |
| --- | --- | --- |
| Brief | Quickly identify the subject, answer, or permissibility of the next step. | Any condition that can change the decision is available before action. |
| Working | Assemble sufficient connections for explanation, choice, or execution. | The person can distinguish options and exceptions, understand the order, and verify the outcome. |
| Supporting | Recover a source, evidence, detailed example, history, or related model. | The person can see what the transition offers, how to return, and which constraints carry over. |

Check whether readers can connect an aspect treated in depth to the rest of the model at the point where they need the connection. When one of several comparable aspects receives more explanation or examples, indicate which additional cases warrant them. If the basis for a connection has yet to be established, identify the open question before drawing a conclusion that depends on it.

Test whether compression is reversible by asking whether the relationships required for the task can be recovered. Further disclosure must recover omitted reasoning, conditions, and the provenance of the claim. For example, “estimate after diagnosis” preserves uncertainty about price. The working depth explains why parts compatibility and the scope of the work affect the price. The supporting depth offers a request preparation checklist and a sample estimate. If the main answer gives a specific price without its condition, a later qualification cannot repair a decision already made.

| Unit | Core | Verification |
| --- | --- | --- |
| Choice | Comparable attributes and a condition that constrains the choice | Change one condition and check whether the person can adjust the choice with the available support. |
| Explanation | Claim, causal or other relationship, example, and scope of that relationship | Provide a case with a changed premise and ask the person to explain the difference. |
| Operation | Initial state, action, response, and permissible exception | Check a normal outcome and a situation requiring a stop or a handoff. |

Design transitions between units with what needs to remain in the working model in view. Repeated essential supports can be made available in multiple places from one source content unit. An addressable unit makes it possible to return to a question without searching long material and to see its context when entering from outside.

#### Unit Contract

The contract records what IA hands off for the design of the unit itself. It defines required relationships and conditions for a sufficient answer. Entities, function assignments, and relationships are described using the standalone CgXS. The applied system determines how to express them, including visual conventions and identity.

| Field | Contract content |
| --- | --- |
| Address and version | Which unit and state of its conditions are handed off |
| Question and task | What brings the person to the unit and which distinction they need |
| Intended recipient and prerequisites | Role, situation, prior knowledge, and available supports |
| Required outcome | What the person must understand, decide, do, or recover |
| Content and sources | References to the answer, grounds, and known and unknown conditions |
| Critical dependencies | Conditions that affect whether the next decision is permissible |
| Depths of disclosure | What is sufficient in brief, working, and supporting modes |
| Entry and continuation | General and direct entries, next permissible step, and return |
| Work state | What is confirmed, open, or needs a current check |
| Presentation constraints | Supported media, channels, contact duration, and requirements for preserving meaning |

Revisit the boundary if a sufficient answer would require conflating independent tasks. Where the boundary and content are sufficient, refer any issue with presentation within the unit to the CgX Schema owner.

### 2.5. Handoff of the Contract to CgXS

The contract describes domain entities, occurrences, function assignments, groups, context, essential relationships, and permissible order. The applied system develops the forms of presentation. [CgX Schema, §§2–8](methodology-cgxs-full.md#2-core-entities) gives the definitions and rules. IA uses them through the input contract and the verified output.

| Handoff | Input | Accepted output |
| --- | --- | --- |
| IA → CgXS | Contract version, content, first required operation, and presentation conditions | Entities, functions, relationships, and record |
| CgXS → IA | Issue with a missing condition, incompatible tasks, or a boundary | Revised contract and list of dependent units |
| Verification → design | Contract and presentation versions, scenario, and evidence | Targeted correction by the owner of the content, route, composition, or implementation |

[Appendix 1 of CgX Schema](methodology-cgxs-full.md#appendix-1-example-description-and-its-presentations) gives a complete example of markup within a unit. Appendix 2 specifies cross-field constraints and the formal grammar. In IA, verification establishes that the presentation belongs to the version handed off and preserves the required conditions, outcome, and route.

## 3. Cross-Cutting Design Decisions and Architectural Patterns

A page describing a service should make a material restriction available before someone submits a request. The description identifies who the restriction applies to. The structure determines where the answer belongs. The user journey keeps the condition accessible when someone arrives directly at the form or returns after a pause. Cross-cutting patterns help keep these decisions aligned.

### 3.1. Progressive Disclosure, Motivation, and Focus

Progressive disclosure relates the order of answers to changes in the person’s working model. Start with the entry question, identify the immediate decision, and check what next step becomes appropriate once it has been answered. Demand frequency is one input to priority. An important prohibition or condition of applicability must come before the decision even if few people ask about it explicitly. At an entry people revisit frequently, place the key answer next to a recognizable label and make its basis accessible.

A sequence of answerable questions helps sustain interest. A kicker supplies context, a heading names a question or distinction, an example lets people test an expectation, and visual emphasis directs attention to an important condition. In THM’s motivational account, these supports help people recognize why a step matters and hold on to the working goal. A reader encountering difficult new material may benefit from a complete explanation and brief reflection pause that make visible which distinction they have mastered. Someone with a defined task may obtain the same benefit from a quick and precise answer. Transitions based entirely on prominence can distract from unfinished work. Verify that separately from how many people noticed the element.

| Condition | Design decision | Verification |
| --- | --- | --- |
| Entry with an unclear question | Briefly identify the subject, relevant situations, and outcomes. Offer a few distinguishable next steps. | The person selects an appropriate branch and can explain its purpose. |
| Entry with a defined criterion | Show the applicable answer and the condition that changes the choice immediately. | A reader who enters directly can find the condition and use it to decide correctly whether to continue or stop. |
| A new explanation with a high maintenance cost | Divide the relationships into complete steps, using a diagram, an example, and interim recall. | The person explains why the outcome changes when one condition changes. |
| Several next steps are noticeable at the same time | Separate prompts, secondary actions, and offers by timing and role. | The person can complete the primary task even when skipping the secondary branch. |

Design the three depths of coverage together. The brief answer sets out the critical limits, the working level reconstructs the causal or procedural relationship, and the supporting level gives access to the full grounds. For new material, depth also depends on prerequisites. A conclusion presented before its connection to an example is clear can give an impression of understanding. To check understanding, change a premise and examine the person’s answer, allowing whatever support the target setting permits. See THM, §§4–6 and 8.11, and DMF, §3.7 and Part B, section D.

### 3.2. Self-Regulation, Pausing, and Reentry

Self-regulation includes choosing how much work to do, assessing understanding, altering the pace, and recovering after a break. IA can make conditions visible and provide a way to stop. A reading-time estimate is helpful when the scope is clear, including whether an exercise is counted. A difficulty estimate is helpful if it explains the prerequisites. Present an assessment of general attention or readiness to continue as a self-assessment or explicitly bounded signal. Time spent interacting or number of scrolls cannot establish a person’s internal state.

| Support | When to use | What the person controls |
| --- | --- | --- |
| Time, difficulty, and visible scope | Before selecting a depth or starting a new major step | Relate the work to available time, prior experience, and the task. |
| Pause for reflection | After completing a new distinction and before adding demands | Reconstruct the relationship or flag a lack of understanding. |
| Suggestion to take a break | At a suitable boundary during sustained work or on request | Decide whether to pause immediately or finish a short step. |
| Resumption cue | When switching, stopping, or resuming | See the question, last state, criterion, and nearest next step. |
| Version change | When returning to an answer or condition that changed | Check which change affects the previous decision. |

A suggestion to take a break fits a boundary from which the material conditions can be recovered. After an unexpected interruption, a prior trace helps: the current question, option considered, and nearest unfinished step. Editors should be able to check whether the person can obtain this information at a normal entry, from a saved state, and after a material change in conditions. An address or scroll position gives access to the location. Check recovery of meaning by whether the person resumes correctly. Preparation for interruption and the role of task state have experimental support, while event comparability and the format of support are determined for the application. [Trafton et al., 2003](https://doi.org/10.1016/S1071-5819(03)00023-5)

Support can transfer work from the person to the environment. Faster reentry has value for the current task. In learning, it can also change the person’s ability to assess the state, recover the line of work, and apply a rule independently. If independence is part of the goal, compare the complete supported episode with a representative next episode in which support is reduced. In engineering, organizational, or everyday work, continuing support can be a normal part of the process. Verify the permissibility of the action and its robustness to changed conditions. See THM, §§5.4 and 14.8, and Cross-Scale Cognitive Mechanics, A4.3–A4.4.

#### Resumption When State Can Change

After a break, recover what the person intended to do and which conditions are confirmed now. Distinguish the intention, object identity, observation at the time of the pause, and grounds that are current on return. Information about an earlier version is useful for comparison. If a form, record, or external source changes during the break, the earlier status provides no grounds for resuming with the same action. The risk increases if a familiar composition, name, or button remains visible. The familiar cue helps reconstruct the working model and may preserve a relationship that is no longer valid. See THM, §§4.2, 5.4, 15.4, 20.4, and 22.5.

| What changes during the break | What helps the person resume | Verification |
| --- | --- | --- |
| Object position in a list or displayed name | Preserve a stable identifier in the work item. On return, check it against the object in the working view. If the view shows the identifier, a separate search is needed only when the value differs or is missing. | Reorder the list and add a similar name. Then remove the original object. Check for correct selection or, if the object is absent, a correct stop. |
| A state another participant can change or data that depend on a current source | Recover the intention and reference to the original evidence. Base the current decision on a check of the grounds, only at the depth required for the next step. | Leave the old card unchanged while changing the form version, record, or station at the source. Repeat with the source unchanged. |
| Interruption before an outcome is recorded | Use available routine traces, such as version history and a save confirmation. Explicitly leave open the part of the task for which no trace is available. | Interrupt before confirmation appears. Check that an export is recognized as distinct from the object being recovered and that any candidate is verified. |

An additional note is justified when a routine trace omits part of the model, such as the local intention or its link to evidence. Consider the cost of making the note together with the cost of reentry. Moving one action to before the break can shorten reentry. To establish a reduction in total operations, compare the sum of operations in comparable episodes. Where possible, reread the source in the working view in which the person will continue. Use a separate check if the relevant identifier, version, or outcome is unavailable there. See THM, §§5.4 and 14.8.

Compare how well the support works in an ordinary pause, a sudden interruption, and a state change. A structural walkthrough establishes whether evidence is available and how many times it must be accessed. Time, subjective effort, and human errors require observation of the work.

#### Checking the Basis Before Proceeding

A sudden interruption can stop the work before a person has time to record the intention, object, and last confirmed state. On reentry, a familiar name, position, or button can help recover the prior task. The currency of its basis has to be established separately. When recognition gives the impression that the basis is sufficient, an available check prompt can become another cue that is missed. This sequence follows from reconstruction of the working state and premature closure of verification in THM. See §§4.2, 5.4, 8.11, and 20.4.

When the cost of error is high and a condition may have changed, verification is part of the transition to action. Preserve the intention in the working view and show how to check only the decisive fact: a matching object, a current version, an applicable source, or the outcome of the operation. Use reliable evidence already visible first. If it is missing, provide direct access to the source. The transition has three outcomes. A confirmed basis allows the person to continue. A discrepancy calls for another branch. If the basis is unavailable, the action remains open. Opening a log or pressing a button establishes only that the step was taken. See THM, §§8.11, 15.3–15.4, and 22.5.

An explicit boundary is needed where skipping the check changes whether the action is permissible. For a reversible step or a reliable current status shown in the same view, separate confirmation can consume unnecessary resources. In a comparison, give both versions the same sources, the same status for the verification action, and the same access to the “clarification needed” outcome. Then test whether the placement of the evidence affects the number of accesses at equal accuracy. Present changed, unchanged, and unavailable states separately. Success means selecting the branch warranted by the basis, including stopping with grounds. See THM, §§14.8 and 15.3.

#### Entry for Different Levels of Preparation and Modes of Work

Record prior preparation for a specific operation in the User Map. Familiarity with the subject helps people recognize a rule while leaving the current state to be verified. Distinguish first-time learning, direct access to a familiar rule, resumption after a break, and entry under time pressure. The first scenario requires prerequisites, an example, and a check. The second calls for an addressable rule, parameters, and conditions. The third needs the last confirmed state, an open condition, and the next permissible step. Under time pressure, present the decision boundary and an appropriate route to more detail first.

All entries must lead to the current version of the rule and preserve its essential constraints. Further disclosure and return allow people to change modes on their own initiative. For example, an experienced reader opens the exact Git setting by name, while a newcomer first learns which file and scope of configuration will change. After a break, both need to verify whether the command was run and in what context. In THM, preparation changes the amount of reconstruction required, while a pause changes the availability and currency of its parts. In experiments by Kalyuga and colleagues, the usefulness of explanatory text accompanying instructional diagrams varied with prior preparation. Transfer to reference material and procedures is checked against observed decisions in each scenario. See THM, §§4.4, 5.4, and 15.4. [Kalyuga et al., 1998](https://doi.org/10.1518/001872098779480587).

### 3.3. Practice, Action, and Feedback

In a learning architecture, practice builds the working model through explanation, analysis of an example, an independently produced solution, and feedback. Working through the example shows relevant features and the reasoning behind the choice. An independent solution provides the first opportunity to apply the model and discover a mistake. Transfer requires a new case with a material condition changed, even if surface features remain similar. Feedback should show which distinction affected the outcome so the reader can update the model and try again. See THM, §8.11, and DMF, §3.6 and Appendix B.

For example, a causal inference chapter first works through a case in which a prior difference between groups explains the observed discrepancy. Readers then receive a different case with the same effect and different comparison conditions. They must choose the admissible conclusion and identify the missing check. Feedback shows which alternative has to be ruled out and what would change the answer. On the next attempt, preserve the criterion for distinguishing cases while changing the wording and domain details. This tests application beyond recognition of the worked example.

In a commercial route, practice takes the form of comparison or verification where the decision requires it. A service page can include an example estimate showing pricing factors or applicability limits. People need to prepare information for an inquiry when they actually want to submit one. A task measuring understanding of a resource belongs in research on IA quality. Include it in the published resource only if it serves a user task.

| Purpose | What is checked when working with the material | Appropriate feedback |
| --- | --- | --- |
| Choice | Ability to compare permissible options and see the decisive condition | A visible change in attributes or outcome when a criterion changes |
| Execution | Correct branch, step, stop, or escalation | An unambiguous indication of completion, error, or need for clarification |
| Learning | Explanation and application of the critical distinction | Identification of the missing relationship and a chance to retry and transfer |
| Handoff | Recipient’s recovery of the question, state, and next action | Confirmation of the state accepted and visibility of open conditions |

Define the task for verifying the architecture separately from evaluating the person. A structural walkthrough confirms the availability of conditions, feedback, and a varied case. Conclusions about transfer require observation of the person’s solution, accounting for prior preparation and permitted supports.

### 3.4. Reconstructing and Verifying Architectural Patterns

A pattern describes a recurring way to organize material or interaction for a task. Its historical formulation, use in design, and proposed mechanism have their own grounds. Reconstruction starts with the original practice: whose work it supported, which elements were stable, and under what conditions the result changes. Then specify a possible explanation using THM, permissible variants, a counterexample, and a testable outcome. For a widespread pattern, identify at least one example where a different order supports the task better. This helps establish its scope.

| Pattern | Original function | Interpretation for design using THM | Limits and verification |
| --- | --- | --- | --- |
| AIDA | Organize a sales or advertising message around attention, interest, desire, and action. | Orientation and a relevant question provide entry. Interest is sustained by building a model of the offer. Action becomes appropriate after a motive is formed and conditions are verified. | These moments can repeat and change order. For direct entry through a price question, lead with the verifiable answer. Compare entries with different prior knowledge by understanding and decision quality. |
| Inverted pyramid | Present the main information first, followed by details and background. | Brief entry reduces initial reconstruction. Working depth makes it possible to recover the grounds needed to continue. | Put a critical condition in the brief answer. If a fact only makes sense given a prerequisite, learning may need a different order. Test the decision at the brief depth and whether the full basis is recoverable. |
| Hub and spokes | A shared overview and network of subject branches. | The overview offers external support for choosing a direction and reduces search effort. Distinguishable labels help predict branch content. | A section can support a strong direct entry that bypasses the hub. Check transitions between neighboring questions and recovery of orientation. |
| Faceted selection | Search and compare using several independent attributes. | Making criteria external helps maintain a working model for choosing and shows changes in the option set. | Hidden dependencies, unknown values, and unexplained empty results increase interpretation cost. Verify that attributes are independent in the domain model and walk through a case with incomplete information. |

AIDA originates in sales practice. For IA, it provides design questions about recognizing the significance of an offer, sustaining interest, forming a criterion for choice, and making action available. A cycle may be needed in which the person returns to an earlier question, looks for grounds, or postpones a decision. Intention, an individual click, and a completed action are distinct outcomes. Keep historical attribution separate from application, as source studies debate the early formulations and origin of the four-part sequence. [Strong, 1925](https://books.google.com/books/about/The_Psychology_of_Selling_and_Advertisin.html?id=AufcSRlxnJQC) · [Study of early AIDA sources](https://ojs.library.carleton.ca/index.php/pcharm/article/download/4340/3310)

The inverted pyramid makes the main fact available before details. In a news or reference task, this lowers entry cost. To reconstruct its applicability to IA, establish what counts as the main fact for the role and which minimum conditions make it usable. For example, an announcement that booking is open and one that enrollment is closed call for different initial actions even if key facts about the session are the same. In learning, a decisive distinction can be introduced early and the causal model and examples can follow in prerequisite order. Brief orientation and deeper learning each serve their own functions. [Study of the origin and genre of the inverted pyramid](https://www.tandfonline.com/doi/abs/10.1080/1461670032000136596)

A pattern reconstruction produces a record with a source, unit of composition, task, scope, proposed mechanism, counterexample, and means of checking it. For a design pattern, record how the next episode would change if a support were removed or the order changed. Two patterns can be combined when they serve different questions or jointly support one outcome. For example, an entry unit can give a brief answer about applicability, and later option selection can use facets. Establish the benefit on materials with comparable tasks, depth, and data.

The working register distinguishes a pattern’s domain, navigation, composition, and visual roles. Matching the name of a term on another level gives no evidence of a shared mechanism. Retain the new interpretation alongside the original application and verification. A local benchmark can clarify conditions, identify a boundary case, or change the design procedure within the area checked.

#### Verifying a Cue, State, and Outcome

When working with external knowledge, a person links an observed cue to an object, fills in missing relationships, and determines a permissible next step. The architecture determines which connections people have to recover themselves. If a general label yields a plausible answer, the check may end before its applicability is known. Find the break by asking whether the outcome could change while the surface cue still looks similar. See THM, §§4.2–4.3, 7.4.8, and 20.4.

| Operation | Risk when a relationship is lost | Design decision |
| --- | --- | --- |
| Establish the scope of a cue | Information about a record is extended to a file, and membership in a family is mistaken for information about a specific version. | Link the cue, specific object, version or presentation, intended action, and source. Make the distinction visible where it changes a permission, decision, or action. |
| Check competing states | A common symptom or convenient proxy supports several incompatible explanations. | Choose an observation that distinguishes the working alternatives under the actual conditions. Show what the check pertains to, how to interpret the result, and what to do when data are insufficient. |
| Establish the outcome after a transition | Sending a command is treated as a change of state. A domain answer is treated as task completion even though application depends on another location, participant, or system. | Specify an observable completion cue, where it appears, what remains in effect pending confirmation, and the next step if the outcome is missing. |

In the first case, check transfer between presentations of the same subject. For example, the openness of a collection’s metadata and the terms of using a specific image are distinct domain claims. In the second, the check must make a difference to the working conclusion. Two pairs of numerical estimates can have overlapping intervals and yield different outcomes when a difference is tested. In the third, follow the external transition. A request for an extension and a notice that it was granted provide different grounds for calculating a deadline. The domain model specifies sources and scope. See THM, §§5.4, 7.4.2, 8.11, and 15.4.

Test a design decision using a counter-scenario in which a prominent cue is preserved while its scope, a discriminating observation, or the confirmed state changes. If both versions still lead to the same answer, check the domain model and access to the necessary evidence. If evidence is unavailable, the architecture must show the open branch and how it can be resolved. This check can substantiate a design hypothesis about workload and likely error. Its behavioral effect is measured separately.

### 3.5. Aligning Presentations with CgX Schema

IA establishes which questions, objects, conditions, and states must remain recognizable between units. Designers use [CgX Schema, §§3–7](methodology-cgxs-full.md#3-cognitive-functions-of-elements) for compositions within a unit and their functional cues. Terms, conditions, and available next steps retain consistent meanings throughout the resource.

For a unit, hand off the first required operation and conditions affecting presentation. For a connection between units, record the subject, purpose of the transition, context carried across, and return address. If a comparison requires simultaneous access to several records, include that requirement in the contract. Verify its particular presentation using CgX Schema.

For multiple media, IA specifies the available tasks and transitions. CgXS describes entities, functions, relationships, and the conditions for preserving them across presentations. The applied system develops presentation methods and a methodology for visual conventions and identity. The output includes the contract version, the address of the functional description and record, open conditions, and verification outcomes.

A change in a domain condition calls for a check of the answers and routes that depend on it. Refer a composition error within a unit to CgX Schema. Refer an error specific to an implementation to the implementation owner. [CgX Schema, §10](methodology-cgxs-full.md#10-applying-and-verifying-the-model) gives outcome criteria and limits of observation.

### 3.6. Predictability of Routes

A predictable route lets people understand before a transition where it leads, what it will require, and what state they will be in if they continue or return. Expectations come from the displayed map and learned behavior of familiar elements. In THM, these cues help build a working model. A discrepancy requires revising it. If the connection to the previous task is lost or a material change is concealed, people may search again, take the wrong route, or stop. See THM, §§4.3, 5.4, and 15.4.

| Entry or medium | What is stated before entry | What is supported along the way and at the end |
| --- | --- | --- |
| Resource home page | Available tasks, distinguishable entries, and the expected outcome of each route | Current area, switching between tasks, and preservation of essential context |
| Direct entry | Local answer, location in the overall structure, and immediate next step | Ability to open the overview and recover a missing prerequisite |
| Presentation | At the start, the question, main parts of the analysis, and expected outcome | At boundaries, the link to the overall map. At the end, an overview of what was covered, conclusions, a next step, and a way to return to the grounds |
| Service before ordering | Stages, roles, required details, when price and timing become clear, and where the customer confirms the decision | Actual request status, known and open conditions, both parties’ next actions, and access to confirmation |

The map previews differences that change choices and expectations. Mark branches and uncertain stages where the intended recipient might otherwise read them as required steps or promised outcomes. Keep the stage names consistent between the map, the current marker, and the outcome message.

Functional cues for elements are described in CgX Schema, §4. IA checks whether the expected transition matches the route and the actual domain procedure. Check familiar patterns in the environment of the intended audience. A link sets the expected destination, “Back” sets the expected state on return, and “Saved” signals the ability to recover particular work. Disclose material deviations before the transition and check them at the point of decision. Following a changed condition or direct entry, people need a route for clarification. For example, the sequence of diagnosis and estimation can be disclosed before the request is submitted, together with the information that the decision to order follows the estimate. Verify the stated sequence against the actual domain procedure.

The evaluator records the expectation before the transition and then the observed outcome. Check the destination screen’s purpose, required information, consequences of acting, and recovery of prior context. Compare designs with the same scenario, including an incorrect expectation based on a familiar cue and a legitimate exception. Record return, retry, and declining to proceed as distinct outcomes.

## 4. Building, Verifying, and Applying the Architecture

A test brings decisions made at different scales together in a single reader action. In the service example, observe whether people find the condition that applies to them, understand the consequences of submitting a request, and can continue after an interruption. If people misunderstand, begin by examining how the condition is worded. If they miss it, check where and when it appears along the way.

### 4.1. A Reproducible Design Process

Begin by specifying the outcome and the resource boundary. The initial statement answers three questions: what outcome people need, what the owner must provide, and at what scale the current decision is being made. For a modernization project, record the version of the materials being used, the relevant domain source, and the parts that share context. For a new resource, specify the conditions under which a proposed structure will need to be tested.

Research collects evidence about situations, language, questions, and ways to act. Domain reconstruction establishes available answers, essential conditions, and the owners of facts that can change. Record these results in a User Map and domain model. The match between a question and an answer produces a design requirement. For example, showing conditions before an inquiry has two grounds: people check applicability before providing data, and the domain condition changes which option is permissible. A change to either basis triggers a check of the design decision.

| Stage | Working result | Readiness criterion |
| --- | --- | --- |
| Definition | Goal, outcome type, scale, constraints, and an episode to verify | The design decision can be matched to both the person’s task and the owner’s objective. |
| Research | Observations, inferences, versions, sources, and gaps | An important inference can be recovered from its basis and scope. |
| Artifact assembly | User Map, domain model, and map of entries and routes | The path from question to answer and next action is visible. Uncertainty changes a specific design decision or verification task. |
| Design scales | Boundaries, entries, and transitions at the relevant levels, composition of material and units, and element markup | The necessary outcome is reachable from general and direct entry. Essential conditions survive disclosure and changes of medium. |
| Verification and release | Version, completed scenarios, defects, evidence, and owners responsible for updates | Verification boundaries are documented, critical errors have been corrected, and handoff and updates can be checked. |

Placing the project in the purpose × scale matrix determines the work required. The orchestrator selects protocols for research, building working artifacts, and designing by scale and task type. For deep changes, the orchestrator establishes a top-down order. For a bounded correction, work can start locally if adjacent interfaces are available and material conditions are preserved. Separate protocols specify their own actions and outputs. Record dependencies between them separately.

Changes to source information are propagated to dependent answers, maps, and projections. Identify the affected route through the source, domain relationship, and User Map entry. A change in an element’s role calls for a local check of composition and condition availability. If the purpose of the resource or the person’s task changes, review the route to the outcome. Recording the version and grounds for the change makes it possible to rerun only the affected checks and compare the results.

### 4.2. End-to-End Walkthroughs

#### Commercial Service

The design walkthrough for office chair repair uses the completed “Chair Back in Service” pilot. It shows how to assemble IA for one scenario. Decisions about the prevalence of questions, volume of demand, or share of people who decline require evidence from actual inquiries and resource use. In the hypothetical case, someone arrives with faulty casters and wants to know whether to request repair and what an estimate will require.

| Scale | Design decision | Check question |
| --- | --- | --- |
| Collection | Distinguish choosing a service, preparing a request, and related information about terms. Allow direct entry from search and preserve the question. | Can a person assess applicability when entering by a symptom or from the general overview? |
| Repair domain | Link faults, permissible work, constraints, and diagnosis rules. | Is the difference between symptom and cause preserved? |
| Material | Organize the service page around the cue, a possible next step, and handoff conditions. | Can a person find the working form, the essential condition, and a way to continue? |
| Unit | Give a short answer about diagnosis, request details, and the relevant basis. | Is the limit of a preliminary estimate apparent before data are submitted? |
| Element | Highlight the symptom, condition, and link with a clear purpose. | Can the person recover the question and next step at direct entry and on return? |

In the pilot, moving from the caster section passes the symptom into the form, while direct form entry leaves it open. This produces two states to verify. In the transition, the original condition that carries over is visible. On direct entry, the visitor needs to understand where to enter it. Returning to the section’s address recovers the point of entry. Check proper resumption separately against the question and domain condition. A counterexample gives a preliminary price without the diagnosis condition and reveals details only after the request is submitted. That route can generate an action while creating a mistaken expectation about the service.

#### Learning Resource

The design walkthrough for a psychology self-study resource uses the distinction between an observed association and a causal explanation. The goal is to apply this distinction to a new situation, recognize the changed condition, and identify the information a conclusion requires.

| Scale | Design decision | Check question |
| --- | --- | --- |
| Federation | Connect concepts, research methods, practice, and reference material. Preserve a recoverable return point from the reference material. | Can the reader enter by subject, prerequisite, or goal and continue the original exercise? |
| Research domain | Distinguish observation, comparison, alternative explanation, and the criterion for an inference. | Can the reader see which distinction determines whether an inference is permitted? |
| Learning chapter | Give an explanation, worked and changed cases, and feedback. | Can the reader recover the prerequisite and check application under a new condition? |
| Example unit | Show the cue, permissible inference, alternative, and verification step. | Can the reader distinguish similar cases that support different inferences? |
| Element | Assign the diagram a role in explaining the relationship and the hint a role in providing external support at a stated depth. | Are the basis, order of meaning, and outcome preserved when the mode changes? |

A counterexample shows a completed diagram with the correct answer while the reader is answering, which enables recognition. This may be the required support in reference use. To assess learning, introduce a new case comparable in its underlying task and check the answer separately with reduced support. After feedback, the person gets another opportunity to examine the change and retry the task. A design that includes these steps supports a constructive walkthrough. A claim of transfer requires observation.

#### Mixed Entry

An article with an offer or a self-study resource with reference material combines distinct episodes. In the route table, record the primary outcome, permissible switching point, information handed off, and criterion for returning. For example, readers can open a definition from a chapter on causal inference while preserving the name of the factor under discussion and the exercise state. State a separate objective for the added branch. The design criterion is that the main result remains reachable when the branch is skipped, and someone who takes the branch can recover the applicable step without reconstructing the entire context.

### 4.3. Testing the Method on Existing Materials

A check specifies the question, conditions, materials for comparison, expected result, and observation criteria. For a local check, choose one question, such as whether the conditions for an answer are accessible on direct entry. For an end-to-end check, specify all inputs, branches, expected outcomes, and acceptance criteria.

| Type of check | What it establishes | What is recorded |
| --- | --- | --- |
| Constructive reconstruction | Availability of entry, structure, conditions, grounds, transition, accessible state, and outcome criterion | Material version, initial scenario, sequence, and observed structural answer. |
| Expert or synthetic walkthrough | Possible breaks, non-obvious dependencies, counterexamples, and limits of applicability | Initial assumptions, reconstruction logic, competing explanations, and where to revise. |
| Observation with people | Understanding, focus, motivation, correctness of action, resumption, transfer, and measured effort under specified conditions | Task, prior knowledge, measurement, errors, differences between versions, and limits of extrapolation. |

For external comparisons, use existing sites, presentations, or other materials serving comparable tasks. The underlying models may differ. For example, two providers may have different actual booking conditions. Compare the architectural function: whether the applicable condition is visible before the decision, from which entry, and at what cost. To isolate the contribution of one design parameter, compare variants of a single fragment while holding the offer, task, and essential conditions constant. Relate the observed effect to the component that actually changed.

Return a finding to the method in a record with the material’s address, exact task, expected and actual outcomes, type of check, limitation, and affected rule. If someone can leave an article for an offer and lose their original criterion, refine the transition and return contract. If an unconfirmed service fact caused the problem, update the domain source and check dependent answers. If the problem occurs in only one medium, refine the implementation of elements and the conditions of presentation. The benchmark gives grounds to revise the relevant link and repeat the affected scenario.

In constructive verification, record attainability of outcomes, completeness of conditions, reproducibility, and whether links can be verified. Claims about real reductions in workload, greater motivation, changes in conversion, or transfer require corresponding evidence.

For a document as a whole, choose one question that runs through several sections. Trace where readers learn about an essential condition, where they see an example of its effect, and where they must first apply it for themselves.

**Conditions for comparison.** When comparing variants, retain the selected configuration, the unit in which the attribute is measured, and the qualification given by the source. For course materials, separately check whether the relevant part is accessible in the presentation and whether the learning outcome can be achieved by following the full route. In a procedure, a state that changes whether an action is permissible needs a verifiable branch before execution. When constructing a User Map, record the market signal separately from the status of a domain fact so the reasoning behind the design decision can be checked.

#### Comparability and Rechecking

For each pair, record the person’s initial state, domain conditions, task, and available tools. Begin with a representative direct entry and include a normal branch, an exception, and resumption. If one option has a current source for state or interactive feedback, record that capability separately. Check static explanation and transition to a tool as separate operations. In the tool itself, check whether the current state is available and whether the action has completed.

Tie checks to the moment of decision. Before the first irreversible action, the person must see the applicable condition and permissible branch. When a general rule and a specific condition lead to different answers, show the object, scope of the condition, verifiable basis, and means of resolving the discrepancy next to the choice. After a break, entry uses the state of the subject of work and leads to the next complete operation. In handoff, distinguish naming a recipient, confirming receipt, and transferring ownership. The recipient can access the grounds for the action already taken and the open condition on which continuation depends. Link confirmation of receipt to the identity and version of the result, the receiving role, and available evidence. The previously specified owner remains responsible until the transfer condition is met. Confirmation of an earlier version leaves handoff of a new version open. If an essential condition changes, check whether earlier confirmation still applies and obtain a new one where necessary. This preserves the correspondence between observed evidence, handoff state, and the available continuation. See THM, §§14.8 and 15.4.

After correction, check both the original and new cases. In an independent series, set the criteria before reconstruction. When benchmarking a strong example, preserve every critical check it passed and examine the measures on which the new design shows improvement. Leave unavailable observations unknown. Assessing typical performance requires a sample of comparable materials from different providers. Time, effort, errors, and transfer to a new task are evaluated separately by observing task performance.

#### Focused Checks of Structure, Visual Supports, and Routes

For a hierarchy, list, or diagram, establish the required outcome in advance: the right branch, a located or compared record, or a recovered relationship. Use the same names, domain data, and cases when comparing breadth and depth. Test a long homogeneous list with targeted search separately. For a diagram, check readability at the working size of the medium, whether a branch can be followed, and whether the overall relationship can be recovered after drilling into a detail. Use variants around five branches and twenty nodes to select test cases.

Compare visual supports with the data and purpose held constant. For a pictogram, check whether people recognize its meaning and take a permissible action with and without a label. For a diagram and animation, preserve content and compare whether people can construct an explanation after stopping and without motion. For an image, record the intended association and a possible misinterpretation. Check status on reentry with an earlier state, a changed state, and an unconfirmed state.

Check predictability before the transition: what comes next, what will be required, and how context will be recovered. Compare expectations and actual outcomes at the home page and direct entry, in the opening and closing maps of a presentation, and before ordering a service. For a familiar pattern, test a scenario in which expected behavior changes and verify advance disclosure and reversibility. In a synthetic walkthrough, record incorrect transitions, source accesses, and stops with grounds. The results apply to the traces and assumptions tested.

Give readers two similar cases in which the relevant condition differs. Record separately which detail they recalled, which relationship they used, and whether their conclusion changed. To test navigation, ask readers to locate a particular entry and, separately, to compare several entries. To test predictability, ask what work they expect before entering a more detailed section and compare their answer with what they actually encounter.

#### Checking a Choice after Conditions Change

For a consequential decision, test whether the person can recover the grounds, see the applicable constraint, challenge a suggested branch, and move to a suitable alternative. A predefined route preserves a way to report a condition it does not cover.

Compare three episodes: reaching the original outcome, repeating the task under the same conditions, and performing it after a material change. Initially preserve the available supports in the last episode. Test reduced assistance separately. Observe quality, time, errors, access to grounds, and the ability to rebuild the route. In the event of failure, distinguish element error, route design, and initial task definition. Estimate correction cost at the affected level.

| Purpose of the check | Conditions for using supports | Observable criterion |
| --- | --- | --- |
| Complete the current task | Retain the sources and tools provided by the resource | Permissible outcome, verifiable basis, time and cost of use, and ability to revise |
| Resume work | Retain the traces actually available. For a sudden interruption, do not assume a note was made in advance | The subject, condition, last confirmed state, and next permissible step are recovered |
| Master a method | Specify available help, a reduction in help, and a material change separately | The person explains the basis, detects the change, and applies or revises the method in a new case |

In a learning transfer check, specify the changed condition and which prior conclusion ceased to apply. Repeating an answer with the same example available measures a different outcome. In distributed work, determine which participant or shared process is responsible for recovering the basis and revising the decision. See THM, §§17.4, 39.4, and 40.1.

## Appendix 1. Design Worksheets

### A1.1. Map of Foundations

| Method question | Main grounds | Scope of inference |
| --- | --- | --- |
| Working model, priority, and context preservation | THM, §§4–6, 8.11, and 14.8. Pirolli and Card, 1999. Trafton et al., 2003. | THM offers a model-based explanation. The publications support specific assumptions about search and task resumption. |
| Domain model, projections, and independent application | DMF, §§3.2–3.4 and 3.6, Part A §1.8, and Part B, section C. Koriat and Bjork, 2005. | Supported application and learning require different criteria. |
| Identifying questions and roles | PCS materials on observations, the User Map, the competitive field, and working sources for Escalada. | The public sample and design decisions have different statuses. Frequency in the sample requires verification before generalizing to the market. |
| Transition between reading and a commercial branch | Edwards, Li, and Lee, 2002. Goldstein et al., 2014. Goldfarb and Tucker, 2011. | Applicability to a particular article and effects on a brand require separate observations. |
| Element type, contextual role, and grouping | CgX Schema, §§2–8. Palmer, 1992. | Grouping is observable. Verify understanding of the relationship and quality of action against the episode outcome. |

### A1.2. Purpose and Scale Matrix

| Scale | Use of knowledge | Mastery of knowledge |
| --- | --- | --- |
| Federation | General and direct entries, neighboring tasks, and coordination of conditions and owners | Areas and prerequisites, practice, reference, and routes to more independent work |
| Domain | Questions, search objects, facets, and conditions for choice or execution | Concepts, mechanisms, critical distinctions, examples, and changed situations |
| Material | Applicable answer, decision sequence, branches, and exceptions | Goal, explanation, worked example, practice, feedback, and transfer |
| Unit | Answer, condition that changes the decision, action, and basis | Distinction, coherent explanation, local example, and verification step |
| Element | Purpose relative to the current question, visibility of conditions, and control of transitions | Purpose in an explanation or practice, depth of assistance, and preservation of the ability to check |

### A1.3. Working Artifact Templates

| Artifact | Minimum entry | Handoff check |
| --- | --- | --- |
| User Map | ID, role, situation, prior knowledge, question, criterion, obstacle, action, source, and status of grounds | The entry shows which requirement follows for the resource and what could change it. |
| Domain model | ID, entity, relationship, condition, variant, grounds, owner, and version | The answer and essential condition can be recovered from the sources. |
| Map of entries and routes | ID, User Map entry, entry state, answer, transition condition, outcome, return, and grounds | The route works from general and direct entries. A neighboring area receives sufficient context. |
| Unit map | ID, question, claim, condition, working depth, support or source, and continuation | Changing the depth preserves the critical condition and makes the basis recoverable on request. |
| Output of the CgX Schema handoff | Contract version, address of the composition and record, supported projections, and verification result | The question, critical conditions, and next step are preserved. Occurrence fields are defined in CgXS, §9. |

### A1.4. Pattern Reconstruction Worksheet

Record the original practice, task, unit of organization, observed implementation, possible THM mechanism, scope, counterexample, and check. For the inverted pyramid, for example, test whether the main answer and condition are available before a transition and whether details and their basis can be recovered when needed. If a learning task requires understanding a prerequisite, compare a quick orientation with a sequence that supports reconstruction and transfer.

### A1.5. Verification Scenario Worksheet

1. Record the material and version, scale, purpose, user, prior knowledge, and condition.
2. Set the expected outcome, comparable entry, and permissible depth.
3. Walk the route, recording the answer, transitions, lost information, and handled exception.
4. Record the type of check, limitations, and observed outcome.
5. Link the finding to a provision of the method, a domain source, or an implementation element. When making a correction, retain the reason and rerun the affected route.

For a question about repair cost, the expected result includes the limit of the preliminary answer and the ability to prepare an inquiry. For learning the difference between an association and a cause, it includes explaining a permissible inference in a changed case. A structural walkthrough checks the availability of supports and actions. The person’s result is confirmed through task execution.

| Scenario field | What to record |
|---|---|
| Work expected before entry | The reader’s estimate, if requested. |
| Essential condition | The feature on which the conclusion depends. |
| Observed answer in the changed case | The conclusion the reader reached and the grounds they gave. |

### A1.6. Map of Design Factors

The map connects a design decision to a scenario in which it can be checked. The scale is the first point at which the factor changes the architecture. Repeat the check at neighboring scales where necessary. Topic coverage requires an explanation, rule, counterexample, and verification case. Behavioral effects require corresponding empirical checks.

| Factor | Where it appears | Decision affected | Typical failure | How to check | Owner of the detailed rule |
| --- | --- | --- | --- | --- | --- |
| Decomposition by meaning | Federation, domain, material, diagram | Choice of hierarchy, list, or network | Search crosses unnecessary levels, or a node loses its overall context | Test direct entry, comparison of branches, and return to the overview | IA, §§2.1–2.4. Integrity and decomposition: CgX Schema, §§5.3 and 6.4 |
| Task and first presentation | Material, unit | What a person must recognize first | A photo of a different option, or an image in place of a decisive attribute | Change the task with the same data and preserve identity and condition | Contract: IA. Presentation: CgX Schema, §§2–3 |
| Priority and block roles | Unit, element | What starts, explains, or continues the work | An optional image hides the answer, or a link leads to another question | Remove the support and check the answer and final address | CgX Schema, §§2–6 |
| Alignment, grouping, and rhythm | Material, unit, element | How to show a boundary, membership, or transition | Identical labels and alignment associate elements from different groups | Test a single-column layout, linear reading, and a scenario with competing cues | CgX Schema, §§4.3 and 5.3 |
| Visual weight and density | Unit, element | Where emphasis is needed and how many elements should be distinguishable at once | One of many emphases hides a condition, or excessive spacing breaks a relationship | Hold count and content constant and vary emphasis or spacing | CgX Schema, §§3–4 |
| Perceiving cues together | Material, unit | Which cues to place together or synchronize | A caption lags behind the frame, or a criterion disappears during comparison | Match cues at the required step and repeat after a break | CgX Schema, §8.4 |
| Change of channel and format | Material, unit, element | Which relationships must survive an alternative presentation | A condition disappears without color, images, or audio, or when the order changes | Restrict the channel and check meaningful sequence, working transition, and focus | CgX Schema, §§8.3 and 8.5 |
| Reading direction | Material, unit, element | Where the logical start lies and which order to preserve | Mirroring the layout changes a causal or temporal relationship | Compare LTR, RTL, and a single column with the domain relationship held constant | CgX Schema, §§5.1 and 8.1 |
| Data form and comparability | Domain, material, unit | Table, chart, diagram, or exact value | Denominator lost, scale shifted, or a maximum presented as an exact value | Check one criterion, scale, unit, selected option, and boundary case | Subject and criterion: IA. Comparison and obtaining a value: CgX Schema, §3, role 10, and §6.5. The applied system determines the form. |
| Language and cultural interpretation | Federation, domain, material, element | Names, search variants, translation, symbols, and associations | A query finds no answer, or two concepts are conflated | Try an alternative query, related term, and localized route | Names and routes: IA. Cues: CgX Schema, §§4 and 7 |
| Preparation and work mode | Domain, material, unit | Prerequisites, direct address, return, and disclosure | Entry assumes missing knowledge or a stale state | Walk through as a newcomer, experienced user, and returning user while preserving eligibility conditions | IA, §§1.3–1.4 and 3.2 |
| Route and state control | Federation, domain, material, unit | Stage preview, expectation of action, and ability to return | A marker promises a transition that changes state | Predict the outcome before action, verify afterward, and repeat after a change in grounds | Route: IA, §3.6. Element: CgX Schema, §§6 and 8 |
| Motivation and self-regulation | Material, unit | Task rhythm, pace, depth choice, and pause | Presentation holds attention on an incidental cue or leads to action without understanding | Check interest, understanding, and the ability to recover progress separately | Requirements: IA, §3.2. Elements: CgX Schema, §§4–7 |
| Action, practice, and transfer | Material, unit | Check of understanding, feedback, and exception | The person recognizes a simple example and overlooks a changed condition | Ask the person to explain the relationship and apply it in a new case | Scenario: IA, §3.3. Presentation: CgX Schema, §§5–8 |

For a consequential decision, record the condition of applicability, basis of the choice, available alternative, and way to return to verification. For a route change, record the owner, expected result, transition cost, and sign that enough of the work has been recovered to continue. Include the information the intended recipient needs to make the decision.

## Appendix 2. Additional Design Materials

The supplementary tables and examples provide further guidance on audience questions, cognitive supports, and verification.

### A2.1. Audience Information and Prioritization

Design begins with the purpose of the resource and the outcome the person needs. A commercial resource discloses the service model in stages in response to customers’ actual questions. The answers together explain the purpose of the service, whether it applies, the terms and price of the solution, how the work proceeds, the expected outcome, and the next step. Sequence takes account of changing interest, prior knowledge, and possible direct entry to any page.

#### Sources and Quality of Observations

| Source | What to extract | Condition for interpretation |
| --- | --- | --- |
| Search statistics and internal analytics | Query vocabulary, frequency, transitions, repeated searches, and exit points. | Take into account period, channel, segment, data availability, and the possible influence of the current structure on behavior. |
| Inquiries, interviews, and observation | Questions before a decision, actual obstacles, choice criteria, and language people understand. | Distinguish a question people state, an action observed, and the researcher’s inference. |
| Desk research and social media discussions | Variants of situations, recurring misunderstandings, vocabulary, and signs of emerging or underrepresented questions. | A public sample reflects people on a specific platform. Frequencies require verification against other data. |
| Analysis of competitors and related resources | Ways of answering, ways of presenting evidence, common entries, and omissions. | Repeated design choices show industry practice. Check applicability against the project’s own audience and facts. |
| Contractual, technical, and domain sources | Correct answers, restrictions, exceptions, areas of uncertainty, and authority to make a promise. | For each essential condition, record the source, owner, and when it is updated. |

Record a question in the audience’s wording and connect it to the situation, upcoming decision, and domain answer. Combine formulations when they share a task and conditions for answering. Retain separate entries when the segment or scenario differs. Mark missing information about interest as uncertainty and give preliminary priorities a verifiable basis.

#### Prioritization

First identify questions and conditions on which correct action depends. Make them visible before the corresponding decision, even if they arise rarely. Order the other questions by prevalence in the segment, stage of decision-making, importance of the outcome, cost of an incorrect answer, and relationship to subsequent questions. When signals disagree, record the grounds for the choice and which data could change it.

For example, in office chair repair, the general entry can answer a question about the service, and a direct entry can answer a question about a particular symptom. A minimum batch restriction, if it exists, belongs next to the offer and before the inquiry. Disclose cost and timing at a depth the evidence supports. If they depend on diagnosis, show the condition for an estimate and what information the customer needs to provide to start it.

### A2.2. Supports for Motivation and Attention

IA supports the emergence and development of interest by connecting material to a person’s task. In terms of the THM M-contour, significance influences priority, mobilization, executive control, and maintenance of the working horizon. Architecture provides external supports for this chain. It makes significance visible, identifies an achievable intermediate outcome, and helps preserve the subject through a transition. The result depends on the task, experience, the person’s state, and competing load.

| Design decision | Intended function | What to check |
| --- | --- | --- |
| Entry through a question or familiar situation | Connect material to the current task. | Does the person recognize their situation and choose an appropriate entry? |
| Sequence of question → answer → basis → next question | Provide a rhythm for understanding and manageable steps into greater depth. | Can the reader explain the relationship and choose how to continue? |
| Visual emphasis on a claim, condition, or action | Direct attention according to importance for the task. | Do people notice the condition before acting, and is order preserved without color? |
| Example, contrast, or diagram | Show the consequence of a distinction and provide grounds to continue. | Does the reader distinguish the situations, and does the example preserve the initial conditions? |

Choose visual and narrative supports by function. A kicker aids context recognition, an image can help people identify the subject quickly, and contrast can point to an important condition. Points of emphasis compete. Verify whether the sequence is sufficient by checking its meaning and whether it offers choices, including the option to finish reading. Clicks and viewing time supply behavioral signals. Interest, understanding, and the outcome of an action require separate assessment.

Hidi and Renninger’s model distinguishes triggering and maintaining situational interest in learning. For IA, it gives grounds to distinguish entry and continuation decisions. Transfer to a commercial scenario remains a design hypothesis. Neurophysiological explanations of changes in attention require separate research. [Hidi and Renninger, The Four-Phase Model of Interest Development](https://doi.org/10.1207/s15326985ep4102_4).

### A2.3. Supports for Self-Regulation and Return

In IA, self-regulation means being able to choose a goal, pace, depth, and way to continue, assess understanding, and manage effort. Reducing searching and reentry of data reduces avoidable work. Preserving essential distinctions, points of choice, criteria, and feedback lets the person control the decision and master the method.

| Support | When to use it | Condition for appropriate use |
| --- | --- | --- |
| Estimate of time and difficulty | Before independent work, reading a difficult section, or practice. | Show reading and action time separately. Relate difficulty to prerequisites and the required operation. |
| Estimate of attention required | On a long route containing tasks of varying demand. | Show the scope and stages. Base the estimate on task properties and observations, taking account of differences in experience. |
| Pause for reflection | After a new relationship, mechanism, or difficult unit. | Specify a subject for reflection and a clear way to continue. |
| Recovery break | During extended work, at a natural stopping point. | Allow a choice and consider the type of work, state, and time available. |
| Return point | At a break in the work, a change of medium, or in a lengthy task. | Recover the question, confirmed step, essential conditions, version where needed, and next action. |
| Visible criteria and feedback | When a smooth route can conceal a decision, dependence on a hint, or an error. | The user can explain the chosen action and verify its outcome with an appropriate level of support. |

When a person returns after the material has changed, present a critical change before action resumes. If progress is saved, show exactly what was saved and provide a way back to the original information. For a brief inquiry, a stable address and visible carryover of the selected attribute can suffice. Extended work requires explicit information about its state and how to recover it.

In Altmann and Trafton’s experimental task, external cues available before interruption helped people resume. Mayer and Chandler studied pacing in instructional animation. Albulescu and colleagues’ meta-analysis found small effects of short breaks on vigor and fatigue, while the overall estimate for performance did not reach statistical significance. These results support designing testable supports for different tasks. Calibrate specific timing, length of pause, and expected effect in the context of use. [Altmann and Trafton](https://gregtrafton.com/papers/task_interruption.pdf), [Mayer and Chandler](https://tecfa.unige.ch/tecfa/teaching/methodo/Mayer_Chandler01.pdf), [Albulescu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9432722/).

### A2.4. Examples of Action and Feedback

IA designs an action that fits the resource’s purpose. For a service, it can be checking applicability, preparing an inquiry, reaching agreement, or receiving a result. For learning, it can be reconstructing a model, explaining critical distinctions, and applying them to a changed case. For an operating procedure, it is carrying out the procedure, checking state, and escalating an exception.

An example in a commercial resource can show how estimates change under different conditions or what a customer received. A real case identifies where the observations came from. A hypothetical scenario explains how the service works with an explicit boundary between known information and assumptions. Questions about whether people understood the service conditions belong in research testing. An interface check is appropriate when the decision itself requires it, for example when confirming information before submitting an inquiry.

Where the resource is meant to develop mastery of a model, practice forms a sequence. A worked example shows the input data, applicable principle, solution, and limits. The next example leaves one material operation for the participant. An independent case changes a condition that could affect the choice. Feedback matches action to the criterion, indicates the error, and takes the person back to the relevant basis. Assess explanation quality, outcome, amount of support, and transfer separately.

Atkinson, Renkl, and Merrill compared learning conditions with gradual removal of completed steps and prompts for self-explanation. The result supports testing the combination when teaching problem solving. Applicability depends on prior knowledge, complexity, and the character of transfer. [Atkinson, Renkl, and Merrill](https://doi.org/10.1037/0022-0663.95.4.774).

### A2.5. Further Example of Unit Markup

The [complete record for “What does an initial inquiry establish?”](methodology-cgxs-full.md#a11-complete-record) shows how to distinguish contacting the workshop from obtaining a diagnosis or determining the final price. The specification defines the elements, role assignments, composition, and formal grammar.

On the IA side, the example specifies the customer’s question, the limit of a preliminary estimate, necessary details, brief and working disclosure, the available transition, and a return point. These conditions form the contract. CgX Schema uses it to build digital and physical presentations and preserves the distinction between a form opening and confirmation of receipt.

IA acceptance checks the contract version, preservation of the critical condition, and availability of the next appropriate step. [CgX Schema, §10](methodology-cgxs-full.md#10-applying-and-verifying-the-model) describes checks on the composition of the record. [Appendix 2](methodology-cgxs-full.md#appendix-2-formal-grammar-and-constraints) sets out the formal constraints.

### A2.6. Constructive Verification Criteria

Start a check with the audience question, the correct answer or action, and the conditions under which it is permissible. Use these to specify the entries and successful outcome. Architectural verification checks whether the answer exists and has a stable address, whether people can reach its grounds, how many steps are required, and whether context is preserved. Testing with users assesses time, errors, understanding, interest, recovery, and transfer in the selected scenario.

| Criterion | Check |
| --- | --- |
| Completeness and correctness | Material questions have answers or an explicit status of uncertainty. Conditions and grounds are available before a dependent action. |
| Orientation and disclosure | From general and direct entries, the person can choose the appropriate route, obtain a sufficient answer, and go deeper. |
| Significance and focus | The subject, value of the next step, and main relationship are visible. Separate tasks and observations assess understanding and interest. |
| Self-regulation and return | The person can choose depth and pace, recover the task, and detect changed conditions. |
| Action and transfer | The decision is correct under the stated conditions. For a learning goal, assess explanation and application to a changed case. |
| Maintainability | A change to a material fact can be traced through every affected unit and presentation. |
| Proportionate coverage of aspects across the material | Aspects with comparable roles provide the conditions and examples needed to make the decision they share. Readers can see why depth differs substantially before reaching a conclusion that depends on it. |


Benchmark existing materials. Begin by reconstructing their purpose, audience, and audience questions. Then record observable entries, answers, conditions, routes, units, and elements. If the reason behind a design decision is unknown, record it as an assumption. Select external examples with similar tasks, conditions, and stages of decision-making. The same tasks reveal strong designs and omissions. Differences in content, reliability, or service scope remain part of the interpretation.

To test the influence of one IA decision, compare variants of a fragment using the same facts, question, medium, and task. For structural evaluation, use number of steps, availability of actions, and presence of conditions. Effects on people require observation or research with suitable participants. For each result, record the source, method, limits of transfer, and the change it can support.
