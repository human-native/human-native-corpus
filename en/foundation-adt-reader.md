---
version: "3.0"
---

# Adaptation Threshold Dynamics and Systemic Effects of Distributed Cognition. Reader

This reader presents the main ideas of *Adaptation Threshold Dynamics and Systemic Effects of Distributed Cognition* (ATD). Throughout the full text, ATD abbreviates *Adaptation Threshold Dynamics*. How can an organization work faster today yet find it increasingly difficult to cope with change tomorrow? To answer, we need to follow a decision beyond its first successful outcome. Which elements of the approach can someone repeat, pass on to a colleague, and revise when a relevant condition changes?

Several aspects of the problem are well studied. Research on cognitive load explains why people under pressure choose a readily available course of action. Research on distributed cognition shows how people solve problems with the help of others, records, and tools. Research on organizational learning traces how experience takes root in practice. Each perspective suggests a different question about the same success. How much attention did it free up? Where did the understanding of the decision reside? Could the next person use it?

ATD connects these questions over time. The environment makes demands on a system. People, tools, and arrangements for working together determine how much of that demand it can accommodate. The way the system handles today's workload changes what it can do tomorrow. Consider a hypothetical repair network that needs to select replacement parts.



## What remains after the work is done

The network introduces a catalog with an artificial intelligence (AI) assistant. Given the equipment model, year of manufacture, and reported fault, the assistant recommends a compatible part. A technician who used to compare entries and sometimes call a colleague now receives a recommendation that appears well explained. When the part fits, the customer receives the order sooner and the technician can serve the next person. The time saved in that encounter is real.

The job can produce more than one result. The first is the replacement itself. The second is knowledge of the conditions under which it works. Suppose two otherwise identical machines in the same series have different connectors. A technician can attach a photo of the marking to the order and record the feature that distinguishes the variants. A month later, another technician can check that feature on a different machine. An order that records only the part number is reproducible for as long as the same conditions hold. The first exception forces someone to work out the reason for the original choice again. Two cycles are involved. In one, the technician puts a machine back into service. In the other, the network changes how it will handle the next repair. The second cycle can remain open after the first has ended. The **decision trace** is what the next person has to work with. Its adequacy becomes apparent as they use it.

This illustrates the difference between breadth and depth of knowledge. The catalog lets the technician recognize many more parts. Depth shows up when the technician can identify a condition under which yesterday's suitable part would fail today. A shared library of such distinctions helps workshops exchange experience. A longer list of part numbers can expand the choice while leaving the differences just as hard to verify.

ATD uses **systematization debt** for the accumulated work of recovering grounds, dependencies, and exceptions that mattered to an action but remained unavailable for reuse. The number of completed orders can conceal this debt for a long time. It becomes apparent when dozens of employees separately investigate the same reason for a return. If only one expert knows the answer, that person's time can limit the capacity of the entire network even when the average workshop workload looks manageable.

![How incomplete adaptation adds to debt, raises cognitive pressure, and reduces effective available capacity](resources/figures/ATD-debt.en.png)

*Figure 1. How debt creates new work. Two arrows leave the accumulated-debt node. Rework raises the demands on the network and occupies people who could otherwise investigate new cases.*



## The adaptation threshold and spare capacity

Choosing a part means identifying the variant, checking any supplier restrictions, and passing on the order without losing either piece of information. Interruptions, coordination, and repeated checks add to the task. Together they determine **effective pressure**, the demands the network actually has to meet. **Available capacity** describes what people and their external supports can accomplish under these conditions. One experienced technician with time to investigate exceptions may give the network more capacity than several available employees who cannot access delivery records. A head count misses the difference.

In ATD, the **Gap** equals effective pressure minus available capacity. The calculation puts the two on a comparable scale. A positive Gap means that demand exceeds what the system can accommodate. Zero means balance with no reserve. A negative Gap indicates spare capacity. An order counter cannot directly measure either side of this balance. We need to know what counts as a completed outcome and who bears the cost.

Suppose the catalog shortens the queue at the service desk but increases the time the central warehouse spends investigating returns. The service desk has genuinely experienced relief. To assess the network, follow an order from the first request through to the installation of a compatible part, including the work of the technician, warehouse, and returns desk. If a comparable mix of orders also frees time for the expert who handles exceptions, there is evidence of a gain for the network. Assessing durability requires following that balance over time.

For long-term calculations ATD distinguishes **first closure** from **durable closure**. First closure requires five consecutive years with a Gap at or below zero. Durable closure requires the Gap to remain at or below zero from the specified year through the end of the selected period. A short illustrative series shows why the two criteria matter.

| Illustrative year | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Network Gap, arbitrary units | +2 | 0 | −1 | −1 | 0 | −1 | +1 | 0 |

*Years two through six meet the first-closure criterion. The deficit returns in year seven, so closure from year two does not persist through year eight.* Had the network retained one unit of spare capacity in year seven, closure from year two would have lasted through year eight. The figures illustrate the criterion. In a workshop it makes sense to monitor returns over a period appropriate to the supply and repair cycle. The five-year rule serves to compare long-term ATD scenarios.



## How a network learns a new way to coordinate

A network has two ways to speed up part selection. It can give each technician a faster search tool. It can also reorganize the work. Suppose it establishes common rules for identifying machines, keeps track of supplier exceptions, and gives workshops a way to share a verified substitution. The result of one operation then provides reliable input for the next. Technicians can reuse information about a series, and the expert sees precisely the cases for which standard checks proved inadequate.

ATD calls the ability to coordinate previously separate decision flows as one reproducible whole an **increase in orchestration order**. The transition can be tested. Can another workshop adopt the method? If an error occurs, can people trace the chain and find where a condition of compatibility was lost? A single dispatcher who resolves every exception through memory and personal contacts gives the network something valuable. Transferring that capability to another branch requires identifying the dependencies the dispatcher tracked and finding a way to reproduce them.

Agency has a practical meaning here. Who can inspect the equipment on site? Who can challenge a recommendation, put an order on hold, and initiate revision? Who can independently verify the grounds and secure a change to the shared rule? These functions can be distributed. A mechanic spots a different connector, a procurement expert identifies the affected batch, and the catalog team checks the rule against installation records. Together they can detect the change before a series of identical failures accumulates.

A ready-made answer changes the costs of choosing. Even when the answer is equally good, choosing and adapting a part independently takes more attention now and gives the technician experience comparing alternatives. A suitable answer delivered immediately makes it easy to skip that comparison, especially with another customer waiting. How long the gain lasts depends on the design of the work. Investigating rare cases and updating the shared catalog can turn a good recommendation into time for further learning. If the same expert quietly fixes every exception, faster service can increase dependence on that person.



## One case, three tests

The supplier now changes the connector design for part of a batch while retaining the product code. The catalog still works. The error affects orders for an identifiable series, while other recommendations remain valid. Can the network recognize the limits of its own decision?

| What is being tested | What to observe in the same flow of orders | What the result supports |
|---|---|---|
| **Immediate relief** | The technician spends less time selecting parts. The network knows how many orders were accepted and which tasks moved to the warehouse or an expert. | We can identify who experienced relief and at which operation. The next exception will test the ability to investigate. |
| **Durable Gap closure** | Over the selected interval the network handles the whole flow, including verification, returns, and learning. The modeled Gap stays at or below zero through the end of the interval. | Available capacity was sufficient under the conditions the network encountered. Specifying the period gives the finding its meaning. |
| **Recovery after conditions change** | With the catalog functioning, the network detects the incompatibility, identifies the affected series, changes the rule, and resumes reliable selection. | We can identify the function restored, the time and cost of recovery, and who could initiate revision. |

For the third test, define success in advance. Here it means selecting and installing a compatible part. How many incorrect installations preceded detection? How much time and verification did the transition take? Did quality hold in subsequent orders? Check a neighboring series and a batch for which only the packaging color changed. Stopping all deliveries would quickly prevent further mistakes, but it would also prevent valid orders. Successful revision restores both accuracy and the ability to distinguish affected cases.

Imagine that the mechanic checks the marking, procurement identifies the affected batch, and the workshops resume selecting the right connector. The warehouse still has a backlog of returns. The decision works again even though the network lacks capacity for the full flow. The reverse can also happen. The warehouse clears its queue, yet a rare variant continues to receive the wrong part. After conditions change, record two dates: when selection quality recovered and when the overall Gap closed again.

Does the network need alternatives in reserve? Two services that copy the same incorrect supplier record will give matching advice. A retained method for checking markings, a sample part, or an expert who can test physical compatibility provides a **reserve of alternatives** with independent grounds. Maintaining that reserve costs the network something even in months when the available answer is correct. Its value emerges during a transition. At first it costs less to check one order. As exceptions recur and individual checks cease to pay off, revising the identification rule for an entire series becomes worthwhile. This requires information from the workshops and the authority to change the shared rule. The scope of revision and the orchestration order describe different properties. A network can revise its common compatibility rule while preserving the division of work between warehouse and workshop.

In the ATD experiment that changes a material condition, retaining the functions of detection, evaluation, and revision allows the decision to be rebuilt in **two model steps**. An external system yields comparable recovery when it actually performs these functions. Recovery takes **nine steps** in the variant without an available reserve. Recovery time runs from the change in conditions to the first of three consecutive steps in which the loss of applicability of the solution is below 0.25 model points. In a workshop one would measure time from the specification change to a sustained return to correct installations. Switching the catalog off would test a different capability: working after a support has been lost.

If orders decline after an overload, technicians immediately regain time. An ability to recognize incompatibilities lost during the overload may take much longer to recover. ATD describes this dependence on the path taken as **hysteresis**. A reactive mode may first take hold at one service desk while the rest of the network corrects its mistakes. If quick answers begin to settle selection, coordination, and verification alike, a single supplier error can propagate across the network. A problem once corrected by one technician on site may then require investigation and replacements across many branches.



## How pressure shows up in the data

In a workshop, start with orders, returns, and case handoffs between employees. Taken together, these observations help distinguish overload of one scarce expert from an overall shortage of people or a bad catalog entry. Average order time smooths over a few exceptionally costly cases. Sampling only difficult orders overlooks work that the network completes successfully without intervention. ATD therefore combines observations of flow volume and composition, concentration of workload, rework, and access to the grounds for a decision. The approach carries across domains. Each domain has its own completion criteria and costs of error.

Different traces are available at the national level. ATD uses **CDI** to assess digital pressure, **CWCI** as a composite indicator of adverse outcomes at work, and **SDI_obs** as a proxy for pressure and uncertainty in the wider environment. The series are related in meaningful ways. When more effort goes into reconstructing context, the same volume of work can cost more. An external shock can also raise workloads and increase working days lost. An annual movement in CWCI raises a question about its causes. Distinguishing them requires independent evidence.

![Annual UK CWCI, 2019–2025, showing a decline between the last two observations](resources/figures/CWCI-observed.en.svg)

*Figure 2. UK CWCI using data available on November 19, 2026. The figure shows the full annual series. The last three observations show a small rise in 2024 followed by a decline in 2025.*

Full CWCI was **114.00** in 2024 and **110.70** in 2025. The decline of **3.30 points** is calculated from seven components. Five refer to the calendar year in the United Kingdom. Two refer to the 2025/26 reporting year in England, Scotland, and Wales and are assigned to its starting year. The UK Health and Safety Executive reports that neither of its two indicators showed a statistically significant year-on-year change. A comparable full annual CDI for 2026 was still unavailable on the assessment date.

What can we conclude? The composite indicator of adverse outcomes at work declined over the year. Two annual observations cannot establish the respective contributions of working conditions, external shocks, and AI use. Faster access to an answer and mastery of a method can move in different directions. Distinguishing them requires observations at the site of adoption, a start date, comparable tasks, and the outcome of subsequent revision.



## What can be tested against the past

ATD examines how cheaper access to ready-made solutions changes the choice between searching, checking independently, and borrowing. A delay follows naturally. The time saved is visible as soon as the answer arrives. The consequences of an omitted check emerge when a condition changes or the next person must make the same choice. A habit of checking also depends on how people acquire it. Are practitioners still available? Does a newcomer see their work and trust it enough to adopt the practice?

In the repair network this distinction becomes especially clear as the composition of a team changes. If a ready-made answer usually sufficed during education and early working life, a technician under pressure may select the part and overlook a dependency that will matter later. An experienced colleague may spot the exception and return the order for verification. The team can maintain quality even though the individual, working alone, would postpone the check to serve the next customer. For a sustained change of course, the question is whether independent checks continue once people have made the initial effort and the benefits still lie ahead.

In the global demographic projection, **Generations Z and Alpha together account for 51.8% of the population aged 15–64 in 2034**. ATD accounts separately for each cohort's weight and the assumed influence of formative experience on the average complexity of the work decisions people make independently. Under the central assumption linking this experience to behavior, **2037** is the first year in which a majority of people aged 15–64 would need external motivation to sustain a change of course already under way. Moderate variation in this assumption yields a **2034–2041 window**. With partial support from older colleagues, the same deficit would emerge later in joint work, in **2044** in the central example. Support can sustain performance while it is available. Whether people can reproduce the practice independently requires a separate check.

![Shares of Generations Z and Alpha in the population aged 15–64 and the scenario window for independently sustaining a change of course](resources/figures/ATD-cohort-course.en.png)

*Figure 3. The upper panel shows demographic change. Zero in the lower panel represents the conditional majority threshold. Above zero, under the specified assumptions, a majority would need external motivation to sustain a change of course. A separate line shows performance in joint work with partial support from older colleagues.* [§10.5. Cohort replacement](foundation-adt-full.md#105-cohort-replacement-and-the-ability-to-sustain-a-change-of-course-independently)

Two comparisons are relevant to the quantitative model. First, its coefficients are fitted to the available historical series. Over 2009–2024, the root mean squared error of the fit to CWCI was **1.88 points**. Next, start from several past dates, estimate the model using only the preceding years each time, and test how accurately it reproduces later values. Larger discrepancies are to be expected. The question is whether the model improves on a simple alternative available at the time.

| Root mean squared error, CWCI points | One year ahead, 8 tests | Three years ahead, 6 tests |
|---|---:|---:|
| ATD model | 3.68 | 3.66 |
| Last observed value carried forward | 4.18 | 6.58 |
| Continuation of the preceding five-year trend | 4.10 | 5.44 |

The model had lower error over these intervals, especially three years ahead. The three-year estimates nevertheless averaged 2.93 points below the values subsequently observed. A further test is to compare new observations with a calculation dated before they became available. This shows how a forecast fares when genuinely new data arrive.

A separate scenario experiment isolates the AI mechanism while holding answer quality constant. In one variant a person accepts a ready-made solution. In the other, the person selects and adapts it independently. The latter is assumed to consume a quarter of the immediate time saving and yield sufficient understanding in half of the implementations that would otherwise proceed without it. Under these assumptions, an implementation that leaves the solution insufficiently understood incurs debt at adoption. Its contribution to CWCI appears one or two years later. In three of the four scenarios, a ready-made answer produces **both lower CWCI and more accumulated debt** by 2030 than independent adaptation. In the diffusion scenario without an increase in coordination order, both measures are higher. This distinction explains why subsequent revision quality matters alongside time spent selecting a part.



## Four trajectories and the continuation of recent dynamics

Technology can spread in all four scenarios. The trajectories diverge according to **who retains the decision model and can change the way work is coordinated**. In ATD, ownership resides with whoever can actually access the grounds, verify the decision, and revise it. Formal authority to approve a recommendation says little by itself about those capabilities.

Transition takes time. Under the central assumptions, half the work moves to the new practice within five years. The clock for consolidation starts when each group adopts the practice. Within seven years the group consolidates half of the modeled change in its norm. Initially, all four trajectories remain close to a continuation of recent dynamics. They diverge as adoption proceeds. These two timescales refer to adoption and consolidation. The cohort window in Figure 3 concerns independent support for a change of course.

| Work arrangement | How decisions are made and revised | Gap in the central scenario |
|---|---|---|
| Human ownership | People retain the grounds and use tools to coordinate more complex decision flows. | Closed from 2054 through the end of the calculation in 2100 |
| Joint ownership | People and the external system divide the functions. People retain the ability to carry out substantive checks and revisions. | Closed from 2055 through 2100 |
| External ownership | An information-intellectual system holds the dependencies and reorganizes the flow. People's ability to reconstruct the decision independently can become very limited. | Closed from 2060 through 2094 inclusive. The deficit reopens in 2095 |
| Technology diffusion without a rise in coordination order | Individual operations speed up while the overall coordination arrangement stays the same. | The deficit persists through 2100 |

External ownership shows why first closure and durable closure are tested separately. The interval 2060–2064 already meets the five-year criterion. Capacity remains sufficient for another three decades, but by 2100 demand once again exceeds it by about 0.50 model units. Alongside “Can the system cope?” we can therefore ask “Whose functions allow it to cope, on what does that performance depend, and for how long?”

![Four adaptation-gap trajectories with gradual adoption and the continuation of recent dynamics. Orange line: Decision ownership transferred to the IIS](resources/figures/ATD-practice-gap.ownership.en.png)

*Figure 4. Zero separates a capacity deficit from a reserve. The colored curves pass through the annual scenario results, which are used to assess closure. The short dashed continuation shows where recent changes in demand and capacity would lead if they persisted for a time.* [§12.2. Results of the four trajectories](foundation-adt-full.md#122-central-results-of-the-four-trajectories)

Using comparable inputs through 2025, continuing the median change over the last three annual intervals gives a rise in the Gap from **5.64 in 2025 to 10.23 in 2030**. This continuation was calculated on **November 16, 2026**. The band around the dashed line through 2030 shows sensitivity to the length of the historical interval. In the four gradual-adoption scenarios the Gap in 2030 ranges from **8.66 to 9.52**. In the long view, an illustrative system response slows the growth of the continuation after 2030. The observed decline in CWCI in Figure 2 is compatible with the calculated rise in the Gap in Figure 4. One describes outcomes at work. The other reconstructs the balance between demand and capacity.



## Applying the model and reading further

In your own practice, first specify what counts as a completed outcome and which material condition might make yesterday's decision unsuitable. Follow a class of tasks across its handoffs until you reach the point where the cost of an error becomes visible. Who gained time? Where did the verification work go? Who has the information and authority to change the method? Choose the period over which to monitor the balance and specify in advance what would count as recovery after conditions change. A single report of faster work then gives rise to three separate judgments about today's workload, available reserves over the selected period, and the ability to reorganize.

This reader shows how to distinguish these outcomes. The full model examines cases in which they diverge. Sections 2–6 trace how a condition lost from a single decision creates rework across a system and why the cost of reorganization depends on its history. Sections 8–10 connect this mechanism to observable signs and time series. Sections 11–12 trace which assumptions change the scenario results. For readers who want to check the calculation, Appendix P11g7 sets it out and P11g8 shows how to test independent reconstruction and recovery of function. Together these sections help identify where the ability to handle the next change will persist, even when two systems have the same throughput and speed today. [Full text of *Adaptation Threshold Dynamics and Systemic Effects of Distributed Cognition*](foundation-adt-full.md)
