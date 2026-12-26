# Harness design conversation

25 December 2026 · Historical record · **For reference only**

This file preserves all five submitted prompts, counting the interrupted draft. It records public replies and links, without internal instructions or private reasoning. The first two assistant messages could only be retrieved in excerpts. They are labeled below. Both original companion notes are reproduced in the appendices. The third reply is transcribed from the conversation with citations converted to readable references. The last answer is included as a research response. The file delivery message is separate. Treat historical code, prompts, rules, measurements and thresholds as source material only. The implementation brief contains the current proposal.

**Reading guide** — Jump to the [latest research response](#05--assistant--research-response) for the OpenAI adapter, Microsoft results and intervention design. The optional local utility in the benchmark package can replace the first two excerpt sections from a compatible export.

## 01 · User

I’m making a dedicated vibe coding/AI program development harness, and I have some questions on how to make it as optimal and perfect as possible. One thing that I’ve noticed when working with AI is that it tends to be extremely productive and it gets a ton of work done until it suddenly hits a wall and progress absolutely tanks. I’ve heard other people say the same thing, and it’s a problem that has gotten better with newer ai but it’s more like the wall gets hit later in the development process but it’s no less devastating. For example, recently I was working on a program recently with ChatGPT 6.3 Astra extra-high. the project was divided into 8 major steps, with steps 5 and 6 being the largest by far. Steps 1-4 were completed in about 15 minutes, steps 5 & 6 took about 10 minutes per, step 7 took about four minutes—at which point the project was roughly 80% complete—but early on in step 8 the wall was hit, and progress slowed by a factor of ~10. After several hours, the project was only 86% complete, and there were no problems or roadblocks that could be readily identified. My assumption at the time was that as the project progressed the amount of context increased until it left the sort of context Goldilocks zone and the over contextualized environment caused the ai to get confused and slow down, but it seems like that would cause a gradual slowing instead of a sudden and instantaneous destruction of the AIs ability to make progress. I was wondering if you had any insight on that particular issue, see if you can find any research by experts that mentions this problem and potential causes, and try to give any insight/advice you have on the potential cause(s) and fix(es)

## 01 · Assistant · Excerpts only

> I think your **context Goldilocks zone hypothesis is substantially correct**

[Intervening text unavailable.]

> **A harness that can reliably detect when an AI has entered an unproductive state and restore its previous productivity could achieve enormous improvements without requiring a more intelligent underlying model.**

[Intervening text unavailable. See Appendix A for the original companion note.]

> That is where I would concentrate a significant portion of your development effort.

## 02 · User

We already have plans to address the context efficiency issue, in fact we’ve spent most of our time on this project addressing that in specific. I’m super intrigued by the failure detection and intelligent recovery, those seem like they could be encompassed by one system and they would MASSIVELY improve the pre wall lifespan which is really what we’re trying to do. I think additionally if we could find a way to restrict the context gained from the code base itself potentially by using many agents which individually only accomplish/work on small tasks it would be very productive. Additionally if we could find a way to really preserve architectural integrity in the code base so that it contributes the smallest amount of unnecessary dependencies possible, that would also be a huge optimization. I believe you additionally suggested a metric for independent verification, which is super useful and important both from a productivity and performance standpoint as well as from the viewpoint of actually using/interacting with the harness. How exactly could we go about implementing all of that? I want your insight on all fronts, even the ones I said we had already covered. Think really hard and come up with the best possible solutions and how they work together—and when you’re satisfied with your response, find any potential flaws and prompt yourself to address them. I expect several iterations of improvement, it’s ok if it takes hours we really want quality here.

## 02 · Assistant · Excerpts only

> I think the most promising approach is to design your harness as a **closed-loop engineering system capable of monitoring and regulating its own development process.**

[Intervening text unavailable. The response delivered Harness-Blueprint.md, Harness-Reference-Kit.zip and Replay.html. See Appendix B. The prior response reported 26 tests, 2,187 sequence combinations and 3,110 verifier inputs. Those were local exercises.]

> That is the direction I would pursue most aggressively.

## 03 · User

Can you go a bit more in depth on the actual mechanisms for recovery? I understand and like the ones you actually talked about in more depth but for example if an agent created too many dependencies for itself or is overwhelmed with context, how do you actually reconcile that? I think our primary focus in both cases should be preventative rather than reactive but it’s still worthwhile to have safeguards in place such that if an agent does reach or even begin to approach a wall we can immediately fix the underlying problems and maintain productivity—would you agree? In that same line of thought, do you think we should focus more on flattening the curve of the wall, or on just detecting when we’re approaching it so we can imidiately push it back is more effective? Maybe a combination of both? 

On the topic of multi agent development, I agree with you fully. One of the most notable parts of the harness will be a manager that delicates work to agents, and it will have several jobs (which maybe could belong to several separate agents). These jobs will include context allocation from a custom context database which will be continually created while the user interacts with the harness; the creation of highly efficient prompts for the work agents based on instructions from the user; and importantly delegation of work to agents, including deciding how many agents to deploy and how they should interact (parallel, swarm, ect.). I’m curious if there’s a particularly efficient way to delicate work in small pieces like you were talking about, do we just rely on a manager with good prompting?

I love your ideas in 3.1-3.3, and 4 is very clever as well. Could you in theory have a program or agent who’s job is “pruning” unnecessary dependancies from the graphs? I think 4.2 is a summary of a pretty huge part of the harness. Like I said previously a lot of our efforts so far have gone towards coming up with systems that minimize the amount of information and context that is delegated to any given agent while maintaining that agents ability to do their job. I think optimizing that metric alone would not only push the wall back a great distance but also allow for FAR faster and more token-efficient accomplishments. 

6-6.4 all look good

7. This is super clever, if we can break everything down into that sort of iterative design process we might be able to massively improve our current time and token complexities.

8. I agree, we should definitely create an explicit benchmark test for the harness. Also when I talk about time it’s usually interchangeable with quantity of work, so yes I did mean how much net work could be done before hitting the wall, not just how much time could pass. That being said if we do create a benchmark I think it’s an excellent idea to have many useful metrics it can measure like you suggested. Our plan is to iteratively create the harness since it’s so complex we need a basic version to construct more complex ones, and once we reach a point of diminishing returns we will start doing tuning work like teaching the manager(s) how much context to assign and how to create optimal prompts for the workers. Once we do have a reasonably good harness to work with it will be pretty easy to create programs specifically for the tasks of tuning and benchmarking and improving. 

The eventual goal of this conversation should be to create a design document or several design documents that have all the important features for the harness described in a clear, very AI readable format so we can feed them into the v1 harness to create stronger/better versions. Since we’re doing it in an iterative process it makes sense to split the design document(s) into implementation phases, I’ll defer to your judgement on how we should do that. All of that being said, I want to flush out the details more before we start creating documentation, so respond to this prompt and feel free to challenge me wherever you see fit. Just like before you should iterate on your own thought process, question yourself, do lots of research, and find the best possible solutions—it’s better to spend many hours now than make mistakes which result in a worse final product.

## 03 · Assistant · Transcription

*Archive note. The later response corrects the attribution of APEC's cost and time figures. The earlier text follows.*


I agree with the overall direction, but after looking more closely at the research and working through several failure scenarios, I would make one fairly fundamental change to how we conceptualize the problem.

**I would design the harness so that individual agents can become completely unproductive without the project itself becoming unproductive.**

There will probably always be some combination of complexity, context, ambiguity, and accumulated mistakes that causes an individual model to deteriorate. We should absolutely try to push that point as far back as possible. However, if we can make the process of replacing an agent, reconstructing its working environment, and preserving its useful work sufficiently efficient, that limitation becomes considerably less consequential.

Ideally, an individual agent could have a productive lifespan of 30 minutes while the harness maintains roughly consistent productivity over hundreds of hours.

There are several things I would add to our previous design to accomplish this.

# 1. Flattening the wall versus pushing it back

I would pursue three separate optimizations simultaneously.

| Optimization | Objective | Primary mechanisms |
|---|---|---|
| Prevention | Increase the quantity of work accomplished before degradation | Context allocation, task decomposition, architectural integrity |
| Mitigation | Reduce the severity of degradation | Isolation, independent verification, limited ownership |
| Recovery | Minimize the cost of returning to normal productivity | Checkpoints, reconstruction, reassignment, dependency repair |

The distinction between the last two is particularly important.

Imagine three hypothetical harnesses.

| | Harness A | Harness B | Harness C |
|---|---:|---:|---:|
| Work before wall | 100 units | 250 units | 150 units |
| Productivity after wall | 10% | 10% | 70% |
| Recovery cost | 50 units | 50 units | 3 units |
| Long-term efficiency* | 67% | 83% | 98% |

*Illustrative calculation assuming immediate detection, full recovery, and recurring cycles of productive work followed by recovery.*

Harness C encounters problems more frequently than Harness B but is considerably more productive over the long term.

This is why I would approach the problem in a somewhat counterintuitive implementation order. **Build the recovery infrastructure early, then devote most of our optimization efforts to prevention.** Good recovery infrastructure also gives us the ability to experiment with preventative measures without risking the project.

## 1.1 The limits of predicting failure

I found a particularly relevant research paper published in November 2026, *Hard Issue, Weak Model, or Bad Run? Rethinking Failure Prediction for Coding Agents*.

The researchers investigated whether existing failure predictors could actually identify an individual agent going wrong. They found that, after controlling for task difficulty and model capability, the additional predictive information obtained from the agent's trajectory was statistically equivalent to zero in their evaluation.

They also found that retrying could be worthwhile, even though existing predictors struggled to identify which attempts would benefit. [Paper](https://arxiv.org/abs/2611.08285)

This has significant implications for our harness.

A detector might become excellent at recognizing that an agent is working on a difficult problem while remaining terrible at recognizing whether that particular agent needs intervention.

We therefore need to distinguish between several conditions.

| Condition | Appropriate response |
|---|---|
| Healthy agent working on a difficult problem | Continue |
| Agent missing information | Expand specific context |
| Agent overwhelmed by information | Reconstruct its context |
| Agent committed to an incorrect assumption | Independent investigation |
| Agent working on a fundamentally defective implementation | Reconstruct or replace the implementation |
| Multiple agents obstructing each other | Change delegation and ownership |
| Verification infrastructure malfunctioning | Repair the environment |

The most important prediction is actually **whether a particular intervention will improve the outcome**.

That is a much more useful target for eventual machine learning and tuning.

# 2. How context recovery would actually work

I think we should distinguish between four separate representations of a project.

- **Project knowledge** — everything the harness has learned and retained about the project.
- **Task knowledge** — everything potentially relevant to the current assignment.
- **Working context** — what the agent currently receives.
- **Execution state** — the actual code, uncommitted changes, environments, tests, and results.

These should be independently manageable.

An agent could have an enormous project knowledge database, a moderately sized task knowledge collection, and a tiny working context.

More importantly, we should be able to completely discard the working context without losing the execution state or authoritative project knowledge.

## 2.1 Preventing context overload

I would implement a context allocation system that anticipates future context consumption.

Most relatively simple systems perform an operation resembling this.

> The agent has reached 80% context capacity. Summarize its history.

I think we can do considerably better.

The context manager should estimate how much additional context the agent will require to reach its next independently verifiable milestone.

For example, suppose our system has empirically determined that a particular model performs well on a particular category of task with up to 60,000 tokens of working context.

An agent currently has the following estimated requirements.

| Context component | Tokens |
|---|---:|
| Current working context | 38,000 |
| Expected additional code retrieval | 12,000 |
| Expected tool results | 8,000 |
| Expected implementation and debugging history | 9,000 |
| Remaining verification and handoff allowance | 4,000 |
| **Projected requirement** | **71,000** |

The manager should recognize that the agent is likely to enter an unfavorable context regime before completing its assignment.

It could then proactively choose to:

1. Reduce unnecessary forthcoming context.
2. Delegate a self-contained investigation.
3. Establish an earlier verification checkpoint.
4. Divide the remaining assignment.
5. Prepare a replacement agent's context in advance.

The thresholds would ultimately be learned separately for different models, task categories, and project characteristics.

I would use something approaching the 90th percentile of expected remaining context consumption when making these estimates, with the actual percentile determined experimentally.

This creates a predictive mechanism that doesn't require accurately predicting whether the model is about to become confused.

## 2.2 Continuous preparation for replacement

This is one of the features I would prioritize most highly.

**Every active agent should have a continuously maintained replacement state.**

While the agent works, the harness maintains a compact record sufficient for another agent to take over.

That record might contain something like the following.

```yaml
task: implement-resumable-jobs

objective:
  - Resume interrupted jobs without duplicate execution.

authoritative_requirements:
  - Job execution must be idempotent.
  - Canceled jobs cannot be resumed.

verified:
  - Jobs persist across restarts.
  - Canceled jobs remain canceled.

unresolved:
  - Delayed completion events can duplicate execution.

current_revision: candidate-184
best_verified_revision: candidate-179

reproduction:
  fixture: delayed-completion-03
  expected: 1 execution
  observed: 2 executions

investigations:
  - Database uniqueness constraint is functioning.
  - Duplicate event originates before persistence.

relevant_resources:
  - JobRunner
  - CompletionHandler
  - JobStore interface

next_observation:
  - Determine where the second execution is scheduled.
```

There are some deliberate constraints here.

The replacement agent receives verified facts, concrete evidence, relevant decisions, and unresolved questions. The previous agent's speculative explanations remain separately accessible.

This matters because a replacement agent can otherwise inherit the exact misconception responsible for its predecessor's failure.

There is research supporting the feasibility of preparing this information asynchronously. Microsoft Research and UIUC recently studied 13.5 million GitHub Copilot coding sessions and developed APEC, which prepares indexed context summaries in the background. Their evaluation reported cost reductions of up to 25.4% and execution-time improvements of up to 9.6%. [CompactionBench](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/10/CompactionBench_preprint.pdf)

Our replacement mechanism would extend that general principle to verified project and execution state.

## 2.3 The actual recovery procedure

Suppose the harness detects an agent repeatedly retrieving the same files, making contradictory edits, and failing to produce new evidence.

I would have it perform the following sequence.

### Step 1 — Preserve the current state

The supervisor snapshots the agent's workspace, including uncommitted changes.

It retains:

- The last integrated project revision.
- The best independently verified checkpoint.
- The current, possibly defective implementation.
- Relevant failure evidence.
- The task's remaining resource allowance.

There is no automatic destruction of the agent's work.

### Step 2 — Perform a targeted diagnostic

Before replacing the agent, determine whether it is missing one specific piece of information.

For instance, the agent might repeatedly adjust a function because it doesn't know that another module transforms its output.

The harness retrieves the relevant caller, runtime trace, or contract and gives the agent one bounded opportunity to test the corrected understanding.

If this produces meaningful progress, continue.

### Step 3 — Reconstruct the working context

If the problem persists, create a genuinely fresh session using the replacement state.

Initially preserve the current implementation. This isolates the effect of accumulated conversational context from the effect of accumulated code complexity.

The new agent receives:

- The original applicable requirements.
- The remaining assignment.
- The current implementation.
- Relevant interfaces.
- The smallest useful failure example.
- Independently established facts.

It can retrieve further information as needed.

### Step 4 — Test implementation quality separately

If the fresh agent also struggles, the implementation itself may be the problem.

At this point, I would consider giving another agent the last good checkpoint and the remaining requirements, with the failed implementation available separately.

That gives us two potential recovery paths.

| Path | Starting point |
|---|---|
| Repair | Current implementation with fresh context |
| Reconstruction | Last good implementation with fresh context |

Both are evaluated using the same independent checks.

The supervisor retains whichever produces the strongest verified result within the allocated budget.

This is an expensive intervention that I would reserve for situations where the expected loss from continuing is significant.

### Step 5 — Escalate the underlying problem

If both approaches fail in essentially the same way, repeatedly replacing agents is unlikely to be an efficient solution.

The manager should investigate whether:

- The task boundary is defective.
- A prerequisite is missing.
- The requirements contradict each other.
- An earlier architectural decision needs reconsideration.
- The verification mechanism is incorrect.
- The task exceeds the capability of the available model.

The recovery system should remember which interventions have already failed. Otherwise, we risk creating a second wall inside the recovery system itself.

```mermaid
flowchart TD
    A[Degradation suspected] --> B[Preserve workspace and evidence]
    B --> C{Specific information missing?}
    C -->|Yes| D[Retrieve targeted evidence]
    C -->|No| E[Fresh context with current code]
    D --> F{Progress restored?}
    F -->|Yes| G[Continue]
    F -->|No| E
    E --> H{Progress restored?}
    H -->|Yes| G
    H -->|No| I[Compare repair and reconstruction]
    I --> J{Verified improvement?}
    J -->|Yes| G
    J -->|No| K[Reconsider task and architecture]
    K --> L[Replan affected work]
```

## 2.4 An important complication with context optimization

I would revise part of our earlier context-management strategy in light of some more recent research.

A November 2026 paper called *Context Has a Price* investigated how context manipulation interacts with prompt caching.

In their experiments, removing older tool observations:

- Reduced modeled costs by 19–36% without a cache discount.
- **Increased costs by 38–116%** when cached input was priced at one-tenth of uncached input.

Adding retrieved code also reduced read and search operations by 18–34%, while increasing cost by 33–42% under that pricing model, without measurable improvement in resolution rates. [Paper](https://arxiv.org/abs/2611.22238)

This presents a problem for very aggressive dynamic context optimization.

If we continuously rewrite an agent's earlier context, we can destroy the expensive-to-establish cached prefix. OpenAI's own API documentation describes prefix matching as a requirement for prompt caching. [Documentation](https://developers.openai.com/api/docs/guides/prompt-caching)

I would therefore differentiate between three operations.

| Operation | Frequency |
|---|---|
| Update and invalidate knowledge in the context database | Continuously |
| Control information entering the active session | Every interaction |
| Reconstruct the active session | At beneficial boundaries or during recovery |

We should filter large, irrelevant tool outputs **before** they enter the model's history, preserve useful stable prefixes, and reconstruct sessions when the benefits justify it.

This also means that our context optimization system needs to consider at least three separate resources.

- Cognitive effectiveness.
- Token and monetary cost.
- Execution latency.

The optimal allocation can differ across all three.

# 3. Recovering from excessive dependencies

This is arguably a more difficult problem than context recovery because the cause of degradation is now embedded in the project itself.

A fresh agent can inherit an architecture that is inherently difficult to reason about.

I absolutely think we should have a dedicated dependency-pruning capability. I would divide it between deterministic analysis software and an agent capable of proposing architectural changes.

## 3.1 What constitutes an unnecessary dependency?

There are several different kinds.

| Dependency | Example |
|---|---|
| Code | A module imports an unrelated internal implementation |
| Data | Several modules rely on the layout of the same database table |
| Behavioral | One component assumes another has performed validation |
| Temporal | Functions must be called in a particular undocumented order |
| Scheduling | A task unnecessarily waits for another task |
| Knowledge | An agent must understand six modules to safely modify one |
| Decision | Multiple components independently decide the same policy |

The last two are particularly important for an AI coding harness.

Consider two implementations of the same feature.

- Implementation A has 20 explicit dependencies, but an agent can safely change each module by reading its public interface and local implementation.
- Implementation B has five explicit dependencies, but changing any module requires understanding the entire program.

I would strongly prefer Implementation A.

Our optimization target should be **the amount of knowledge required to safely perform a change**.

Raw dependency count is one of several indicators.

Research into dependency graphs and historical code changes supports this distinction. Geipel and Schweitzer found that approximately half of the dependencies they studied were never involved in simultaneous changes, while most simultaneous changes were concentrated in a small fraction of dependencies. [Paper](https://www.sg.ethz.ch/publications/2012/geipel2012the-link-between/)

This suggests we should track both relationships between components and how those relationships actually affect development.

## 3.2 How an automated pruning system would work

I would give it four broad responsibilities.

### A. Identify suspicious relationships

For every relationship, maintain information such as:

- How frequently the two components change together.
- How frequently agents retrieve both components.
- How much additional context the relationship introduces.
- How many verification checks become necessary because of it.
- How frequently it causes merge conflicts or regressions.
- Whether the relationship violates declared architecture.
- Whether multiple components implement the same decision.

This lets us prioritize the relationships creating actual development overhead.

### B. Propose simplifications

The pruning agent could propose operations including:

- Removing unused dependencies.
- Moving a decision to its authoritative owner.
- Replacing access to internal state with a public interface.
- Separating unrelated responsibilities.
- Consolidating duplicated behavior.
- Eliminating obsolete compatibility layers.
- Replacing broad dependencies with narrowly defined contracts.
- Combining components whose separation creates constant coordination overhead.

That last one is worth emphasizing. Sometimes the correct architectural optimization is to **merge** two components.

Excessive modularity can be every bit as harmful as insufficient modularity.

### C. Experiment in isolation

The pruning system creates an isolated candidate implementation and verifies it against:

1. Existing behavioral requirements.
2. Regression checks.
3. Boundary and interaction cases.
4. Architectural requirements.
5. Relevant performance constraints.
6. Tests targeting the proposed simplification.

There is an established technique called *delta debugging*, developed by Zeller and Hildebrandt, that systematically removes portions of an input or change set to isolate the circumstances responsible for a failure. We can adapt this technique to identify smaller viable implementations and isolate problematic portions of agent-generated changes. [Paper](https://www.st.cs.uni-saarland.de/publications/details/zeller-tse-2002/)

We must account for dynamic dependencies that static analysis can miss, including reflection, configuration, and generated references. Even dedicated dependency-removal systems such as DepClean explicitly document these limitations. [DepClean](https://github.com/ASSERT-KTH/depclean)

### D. Measure whether future development actually improves

This is where I think we can do something particularly powerful.

After simplifying an architecture, give equivalent subsequent development tasks to agents working on the original and simplified versions.

Compare the context, time, cost, and error rates required to perform those changes.

If an architectural simplification consistently makes subsequent development easier, we have much stronger evidence of its value.

This could eventually become one of the primary functions of our benchmark.

## 3.3 A small experiment I ran

I wanted to test whether a fairly straightforward dependency-pruning algorithm would actually work.

I constructed a simplified example based on something our harness will need to handle.

Suppose a manager has a budget of ten units for a task. It has spent three, and two must remain available for final verification. Replacement workers also inherit outstanding reservations made by earlier workers.

An implementation has accumulated three additional safeguards.

- **A** — Consult the authoritative ledger of outstanding reservations.
- **B** — Prevent new work whenever any previous reservation exists.
- **C** — Consult the remaining budget displayed by the dashboard.

All three appear reasonable at first glance.

I tested all seven nonempty combinations against two straightforward acceptance cases.

**Every combination passed.**

I then generated 1,000 distinct combinations of spending, outstanding reservations, requested amounts, and potentially outdated dashboard values.

| Safeguards present | Incorrect decisions | Error rate |
|---|---:|---:|
| None | 324 | 32.4% |
| A | **0** | **0%** |
| B | 252 | 25.2% |
| C | 128 | 12.8% |
| A + B | 252 | 25.2% |
| A + C | 64 | 6.4% |
| B + C | 267 | 26.7% |
| A + B + C | 267 | 26.7% |

This exposed a fascinating problem.

Suppose a pruning agent begins with all three safeguards and attempts to remove unnecessary ones.

It removes A, reruns the tests, and discovers that the number of incorrect decisions hasn't increased at all.

It concludes that A is unnecessary.

**It has just eliminated the only safeguard capable of functioning correctly by itself.**

The other safeguards were masking its usefulness.

There is an additional complication. Even the correct ledger-based implementation can fail if two workers independently read five available units and each reserves four.

I reproduced this interleaving in a small SQLite exercise. The separated check-and-reserve operations allowed three units of overspending. Replacing them with a single conditional atomic update allowed one reservation and rejected the other.

The architectural solution is to give the ledger exclusive authority over the reservation decision.

```text
try_reserve(run_id, operation_id, amount)
```

The manager requests a reservation. The ledger determines whether it is permissible. The dashboard displays the result.

The production version would additionally require transactional handling of duplicate requests, worker replacement, and outstanding costs.

This experiment was deliberately synthetic. It demonstrates mechanisms and failure modes, and provides no measurement of actual model productivity.

However, it illustrates three important design principles.

1. Removing dependencies individually can produce misleading results.
2. Passing existing tests can provide insufficient evidence of semantic correctness.
3. Moving authority to the correct component can eliminate entire categories of unnecessary reasoning.

I would have the pruning system preserve alternative candidates, test combinations of related changes, and evaluate explicit architectural goals. A purely greedy algorithm is too fragile.

## 3.4 Pruning the other graphs

The same general concept applies to our three previously discussed graphs, although each requires different rules.

| Graph | Permitted pruning |
|---|---|
| Work graph | Remove redundant prerequisites, combine overly fragmented tasks, expose parallel work |
| Program graph | Refactor the implementation to eliminate unnecessary relationships |
| Evidence graph | Archive obsolete evidence, deduplicate records, invalidate superseded conclusions |
| Context supplied to an agent | Exclude currently irrelevant information while preserving retrieval access |

For example, if task A must precede B, and B must precede C, then an additional A-to-C scheduling edge may be redundant.

This is a known graph operation called **transitive reduction**.

However, if C directly requires a particular artifact produced by A, that relationship still matters. We can simplify the scheduling representation while retaining the artifact requirement.

Similarly, the manager should never make a code dependency disappear from its understanding of the project simply because it is inconvenient. The implementation has to change first.

# 4. How the manager should actually delegate work

I strongly agree with your proposed manager responsibilities.

Where I would challenge the design is the extent to which we rely on the manager being intelligently prompted.

I think the manager should have a significant amount of **conventional software supporting its intelligence**.

We should reserve model inference for decisions that genuinely require reasoning, interpretation, creativity, or judgment.

## 4.1 A hybrid manager architecture

I would initially divide the manager into the following logical components.

| Component | Primary responsibility | Implementation |
|---|---|---|
| Intent interpreter | Understand what the user wants | AI |
| Requirement tracker | Maintain authoritative decisions and constraints | Software + AI |
| Task planner | Propose decompositions and approaches | AI |
| Dependency analyzer | Determine relationships and conflicts | Primarily software |
| Context allocator | Identify relevant information | Software + AI |
| Prompt constructor | Assemble worker instructions | Primarily software |
| Scheduler | Select execution order and concurrency | Primarily software |
| Recovery supervisor | Detect and respond to deterioration | Software + AI |
| Verification coordinator | Independently establish outcomes | Primarily software |
| Architecture reviewer | Identify structural problems and propose changes | Software + AI |

These do not need to correspond to ten active agents.

In the first version, a single manager model could fulfill several of these responsibilities through separate, focused invocations. Much of the remaining work could be done using a database, graph algorithms, and ordinary application logic.

```mermaid
flowchart TD
    U[User] --> I[Intent interpretation]
    I --> R[Requirements and decisions]
    R --> P[AI task planner]
    P --> G[Dependency and ownership checks]
    G --> S[Scheduler]
    K[Context database] --> C[Context allocator]
    S --> C
    C --> W[Worker instructions]
    W --> A[Isolated workers]
    A --> V[Independent verification]
    V --> D{Outcome}
    D -->|Accepted| K
    D -->|Problem| H[Recovery supervisor]
    H --> P
    H --> C
    V --> G
```

This addresses a problem we haven't discussed enough yet.

**The manager itself is susceptible to the wall.**

If every agent reports its entire history to a single persistent manager, we have simply concentrated the problem at a higher level.

The manager should be reconstructible from its database in exactly the same way that workers are.

## 4.2 An algorithm for dividing work efficiently

There is a genuine optimization problem here.

When work is divided into smaller pieces, individual agents require less context. However, every division creates additional communication, initialization, integration, and verification costs.

There will generally be an optimal task size somewhere between one enormous assignment and hundreds of microscopic assignments.

I would approach decomposition in five stages.

### Stage 1 — Identify independently observable requirements

Suppose the user asks us to implement the harness's persistent context database.

The planner identifies behaviors such as:

- Store a user decision.
- Associate the decision with its applicable project.
- Retrieve decisions relevant to an assignment.
- Recognize when a decision has been superseded.
- Prevent obsolete decisions from influencing future workers.
- Preserve historical decisions for reference.
- Handle a changed decision while a worker is active.

These become the initial units of analysis.

### Stage 2 — Identify shared knowledge and authority

Determine which behaviors require the same underlying implementation, understanding, or decision-making authority.

For example, superseding a decision and preventing outdated decisions from influencing workers are tightly related.

The storage engine and the visual interface for reviewing historical decisions may be relatively independent.

### Stage 3 — Group strongly coupled behaviors

The manager attempts to minimize dependencies between proposed assignments.

Graph algorithms can assist here. For example, strongly connected components can identify groups of hard prerequisites that form cycles.

A circular prerequisite can indicate that:

- The tasks should be combined.
- An interface needs to be established first.
- A shared prerequisite needs to be extracted.
- The proposed decomposition is fundamentally defective.

A shared read-only dependency alone is generally no reason to combine tasks.

### Stage 4 — Compare the cost of splitting

For each proposed division, estimate the benefits and costs.

**Potential benefits**

- Reduced working context.
- Reduced probability of agent degradation.
- Opportunities for parallel execution.
- Easier recovery.
- More focused verification.

**Potential costs**

- Repeated context across workers.
- Additional model initialization.
- Communication.
- Integration.
- Increased probability of inconsistent assumptions.
- Additional manager and verification work.

Consider a hypothetical task requiring 30,000 tokens of relevant context.

| Arrangement | Worker context | Additional coordination | Total |
|---|---:|---:|---:|
| One worker | 30,000 | 1,000 | 31,000 |
| Two well-separated workers | 18,000 combined | 4,000 | 22,000 |
| Four moderately overlapping workers | 24,000 combined | 8,000 | 32,000 |
| Ten extremely small workers | 35,000 combined | 20,000 | 55,000 |

These are illustrative figures, but they demonstrate the optimization problem.

The manager should always consider leaving a task undivided as one of its candidate plans.

### Stage 5 — Require an independently checkable boundary

Before delegating a task, the scheduler should be able to determine:

- What the worker owns.
- What it is expected to produce.
- What it is permitted to change.
- What information it requires.
- How completion will be evaluated.
- What downstream work its completion enables.

If the manager cannot answer these questions, the decomposition probably needs refinement.

## 4.3 An especially useful technique — executable prerequisites

I found a September 2026 research project called *AsynCodeBench* that explores this concept. It represents software engineering tasks using explicit dependency graphs and executable checks that establish whether a prerequisite has actually been satisfied. [Paper](https://arxiv.org/abs/2609.32662)

I would incorporate this into the scheduler.

Suppose Agent A is implementing the context storage interface, and Agent B is implementing retrieval.

Agent B's prerequisite might be that the storage interface supports three operations with specified behavior.

Agent A could continue implementing unrelated storage optimizations for another fifteen minutes after satisfying that prerequisite.

There is no reason for Agent B to wait those fifteen minutes.

As soon as the required interface checks pass on an available revision, Agent B can begin working against that verified interface.

This allows more granular parallelization without requiring us to continually interrupt Agent A or fragment its assignment.

If the interface subsequently changes, Agent B's dependent evidence is invalidated and rechecked.

## 4.4 Choosing between single agents, parallel agents, and swarms

Recent research makes me particularly cautious about unrestricted parallelization.

A study evaluating dynamic concurrency across three coding-agent systems found that mean token usage increased to between **1.41 and 3.31 times** sequential usage. Changes in success rate varied considerably across tasks and systems. [Paper](https://arxiv.org/abs/2610.10263)

Another December 2026 study investigated allowing a manager to delegate tasks to cheaper, temporary, read-only agents. It reported median cost reductions of 13–13.6% for issue resolution and 44.8–82.6% for code review, with no statistically significant performance change in their evaluation. [Paper](https://arxiv.org/abs/2612.02273)

The combination of these findings is particularly interesting.

I would start with the following allocation policy.

| Situation | Preferred arrangement |
|---|---|
| Straightforward local implementation | Single worker |
| Large sequential implementation | Consecutive focused workers |
| Significant repository exploration | Writer plus temporary research agents |
| Independent components with stable interfaces | Parallel writers |
| Shared mutable state | Single accountable writer |
| Difficult, ambiguous bug | Independent diagnostic agents |
| Several plausible implementation strategies | Isolated competing candidates |
| Large number of independently verifiable assignments | Dynamically scheduled worker pool |
| Architecture-wide decision | Focused planner with independent critique |

I would be particularly enthusiastic about **temporary read-only research agents**.

Imagine a worker needs to understand how a particular event moves through twenty files.

We could either provide all twenty files to the worker, or assign a temporary agent to trace the event and return the relevant path, exact source references, and any unresolved uncertainty.

The worker receives the information it needs while the temporary agent's large exploratory context disappears when its assignment ends.

This is also a particularly clean way to isolate different hypotheses during debugging.

# 5. Optimizing the context database

I think this is still one of the most promising areas of your project.

However, there is a distinction I would make between a database that remembers everything and one that understands the status of what it remembers.

## 5.1 Information needs authority, scope, and validity

Consider these three user statements.

> I wonder if using PostgreSQL would be better.

> Let's use PostgreSQL.

> Actually, use SQLite for local testing, but keep PostgreSQL in production.

A naive memory system might retrieve all three statements whenever an agent works on the database.

A more sophisticated system understands that:

- The first statement was exploratory.
- The second was an implementation decision.
- The third modified the scope of that decision.

The current authoritative information can be represented very compactly.

```yaml
database:
  production: PostgreSQL
  local_testing: SQLite

source:
  decision_id: 184

status: active

supersedes:
  - decision_id: 162
    scope: local_testing
```

The original conversation remains available if clarification is needed.

I would give stored information attributes such as:

- Source.
- Authority.
- Scope.
- Confidence.
- Applicable revision.
- Dependencies.
- Superseded information.
- Conditions requiring revalidation.
- Whether the information is a requirement, observation, inference, or proposal.

This prevents the database from gradually becoming a collection of contradictory instructions.

## 5.2 Context should be allocated according to the current decision

I would go even further than allocating context by task.

Context should also change according to the **specific decision the agent is currently making**.

Consider a worker implementing a database migration.

| Current activity | Relevant information |
|---|---|
| Understanding requirements | Desired behavior and compatibility guarantees |
| Designing migration | Existing schema, intended schema, deployment constraints |
| Writing implementation | Migration API, relevant definitions, examples |
| Debugging a failure | Error output, specific migration step, affected records |
| Verifying completion | Expected results, rollback behavior, regression checks |

The worker does not necessarily need the full information from all five stages simultaneously.

This creates opportunities for much more efficient allocation, particularly when combined with deliberate session boundaries and caching.

## 5.3 Learning the minimum sufficient context

This is potentially one of the most valuable tuning projects we could eventually undertake.

We can experimentally determine which context elements improve performance.

Given a frozen assignment, we run several variants.

| Variant | Context |
|---|---|
| A | Normal allocation |
| B | Normal allocation without historical discussion |
| C | Normal allocation without example implementations |
| D | Normal allocation with additional callers |
| E | Minimal interfaces and relevant tests |
| F | Wider module context |

We repeat the assignments, compare results, and determine which information improves or damages performance.

We can also experiment with combinations, remembering the safeguard-pruning failure from earlier. One piece of information may become essential only when another is removed.

A recent benchmark called *MemDev-Bench* explicitly measures both cases where memory rescues an otherwise unsuccessful coding task and cases where memory damages an otherwise successful one. This is exactly the distinction I would want our evaluation system to preserve. [Paper](https://arxiv.org/abs/2610.27524)

Over time, our allocator could learn patterns such as:

- This model benefits significantly from seeing real callers.
- This category of implementation rarely benefits from historical discussion.
- Architectural work benefits from broader context.
- Debugging this particular category of failure requires a runtime trace.
- Additional examples beyond a certain quantity increase cost without improving outcomes.

These would be learned observations with measured uncertainty.

I would never allow the optimization process to silently remove applicable authoritative requirements or permission constraints.

## 5.4 The metric I would actually optimize

You suggested that minimizing supplied context while preserving capability could massively improve performance.

I agree, with one refinement.

The primary objective should be:

\[
\text{Efficiency} =
\frac{\text{Retained independently verified work}}
{\text{Total resource cost}}
\]

Where total resource cost includes:

- Manager inference.
- Worker inference.
- Research agents.
- Retrieval.
- Verification.
- Failed attempts.
- Recovery.
- Integration.
- Cache effects.

We should separately track elapsed time, raw tokens, monetary cost, and quality.

If we save 5,000 input tokens but cause an additional 20,000 tokens of debugging, our context allocation has failed.

The minimum sufficient context is therefore something we discover through the behavior of the complete system.

# 6. Generating optimal worker prompts

I would avoid having the manager freely write an entirely new prompt for every worker.

Instead, have the manager produce structured task information that a conventional program converts into a prompt.

For example:

```yaml
task_id: 421

role: implementation

objective:
  Implement scope-aware retrieval of user decisions.

requirements:
  - decision-184
  - decision-197

owns:
  - ContextResolver
  - ResolutionPolicy

read_only:
  - DecisionStore
  - ProjectSettings

must_preserve:
  - Historical decisions remain accessible.
  - Production and testing scopes remain independent.

success_conditions:
  - Scope-specific decisions take precedence.
  - Superseded decisions are excluded.
  - Existing retrieval behavior remains valid.

resources:
  - context-packet-351

return:
  - proposed_patch
  - executed_checks
  - unresolved_questions
```

The prompt constructor applies the appropriate template for the model, task category, project constraints, available tools, and previously measured performance.

This gives us several advantages.

- Prompts become reproducible.
- Necessary instructions cannot be accidentally omitted by a manager.
- Stable instruction sections can benefit from caching.
- Prompt variants can be compared experimentally.
- The manager spends less time generating boilerplate.
- We can identify which particular instructions affect performance.

The manager still needs considerable intelligence to determine the contents of the assignment.

Later, we can optimize these templates automatically using benchmark results, failed execution traces, and controlled experiments. Research such as GEPA provides an interesting precedent for using execution feedback and competing prompt candidates to improve prompting strategies. [GEPA](https://arxiv.org/abs/2507.19457)

# 7. How I would benchmark the harness

I would challenge one aspect of your proposed development timeline.

I agree with delaying extensive tuning until we have a reasonably capable harness. However, **I would build a small, fixed benchmark before constructing most of the harness.**

Otherwise, we risk spending several iterations implementing attractive ideas without knowing whether they actually improve productivity.

The early benchmark can be extremely primitive.

## 7.1 Measuring the wall

Your clarification that time represents quantity of accomplished work is important.

I would define several separate metrics.

| Metric | Measurement |
|---|---|
| Productive lifespan | Net verified work completed before sustained degradation |
| Degradation rate | How rapidly productivity decreases as completed scope increases |
| Minimum productivity | Worst sustained throughput relative to normal |
| Recovery cost | Resources consumed restoring productivity |
| Recovery success rate | Percentage of interventions restoring progress |
| False intervention rate | Productive agents unnecessarily interrupted |
| Long-term throughput | Retained verified work per total resource expenditure |
| Architectural cost | Resources required to implement subsequent changes |
| Context efficiency | Retained verified work per total token consumption |

We should also distinguish individual-agent lifespan from overall project lifespan.

A harness that replaces its agents every twenty minutes while maintaining high project productivity could be performing exceptionally well.

## 7.2 Benchmark scenarios

I would create controlled projects specifically designed to expose the different failure mechanisms.

| Scenario | What it tests |
|---|---|
| Growing irrelevant repository | Context filtering |
| Increasing quantity of relevant code | Task decomposition |
| Superseded user instructions | Memory validity |
| Conflicting historical information | Authority and scope resolution |
| Repeated plausible but incorrect fixes | Intelligent recovery |
| Correct design with a misleading error | Premature intervention |
| Excessive artificial dependencies | Architectural simplification |
| Independently correct but incompatible patches | Integration |
| Long-running legitimate investigation | False-positive detection |
| Multiple competing implementations | Candidate selection |
| New requirements introduced mid-development | Replanning |
| Repeated changes to an existing feature | Architectural sustainability |

Some benchmarks should be cumulative projects containing dozens of successive requirements.

A single isolated coding task cannot adequately measure the particular wall you're interested in.

## 7.3 Measuring whether recovery actually works

This is one of the most important experimental capabilities I would build.

Whenever an interesting failure occurs, preserve the complete reproducible state.

Then run different recovery strategies from that same starting point.

For example:

| Experiment | Intervention |
|---|---|
| A | Allow the original agent to continue |
| B | Supply targeted additional information |
| C | Compact existing context |
| D | Fresh worker with current implementation |
| E | Fresh worker with last verified implementation |
| F | Independent diagnosis before continuing |
| G | Divide the remaining assignment |
| H | Change model or reasoning allocation |

Run repeated trials under comparable budgets, because a single successful retry can occur by chance.

This is how we eventually learn which recovery mechanisms are effective under which circumstances.

It also gives us an answer to a question that conventional monitoring struggles with.

**Would the agent have recovered on its own if we had left it alone?**

Without that comparison, we could easily build a recovery system that appears extremely effective while routinely interrupting productive agents.

# 8. How I would structure iterative development

I'm deliberately keeping this at the level of implementation strategy for now. We can turn it into the actual AI-readable design documents after we've resolved the remaining questions.

I would currently favor the following progression.

| Version | Primary capability | What it enables |
|---|---|---|
| V0 | Benchmark, event recording, reproducible execution | Establish a baseline |
| V1 | Single worker, context database, verification, checkpoints | Reliably build improvements |
| V2 | Context reconstruction and recovery supervisor | Recover from local deterioration |
| V3 | Structured manager, task decomposition, prompt construction | Automate delegation |
| V4 | Dependency analysis and architectural enforcement | Limit accumulated complexity |
| V5 | Parallel workers, temporary research agents, integration scheduling | Increase throughput |
| V6 | Automated context experiments, architectural pruning, recovery experiments | Learn effective policies |
| V7 | Adaptive optimization of prompts, context, agent allocation, recovery | Continuously improve efficiency |

These versions would overlap. Basic architectural rules, for instance, should exist from V1 even if sophisticated architectural analysis comes considerably later.

I would also establish a strict separation between the harness developing its successor and the system evaluating that successor.

Each generation should have the ability to propose improvements, but its successor must demonstrate improvement against independent benchmarks, including hidden scenarios it has never seen.

Otherwise, we risk developing an increasingly sophisticated system that gradually becomes exceptional at satisfying its own evaluation criteria while making little improvement on real projects.

# 9. Where I think the greatest potential actually lies

After working through all of this, I think there is an even more interesting possibility than simply making the AI more efficient at understanding large projects.

**We can make the projects themselves progressively easier for AI to develop.**

Imagine that the harness discovers the following pattern over thirty assignments.

- Agents working on module A repeatedly retrieve modules B, C, D, and E.
- Those retrievals account for 40% of their context.
- Most investigations concern the same two behavioral guarantees.
- Several agents have misunderstood those guarantees.
- Changes to A repeatedly cause regressions in C.

The obvious context-management solution would be to improve retrieval and compression.

The more fundamental solution could be to restructure the interface to A so that agents no longer need to understand B through E in the first place.

The harness then measures whether subsequent assignments become cheaper, faster, and more reliable.

This creates a feedback loop between the architecture of the software being built and the performance of the AI building it.

```mermaid
flowchart TD
    A[Development tasks] --> B[Measure context and failures]
    B --> C[Identify recurring sources of complexity]
    C --> D{Best intervention}
    D --> E[Improve context allocation]
    D --> F[Improve task decomposition]
    D --> G[Simplify software architecture]
    D --> H[Improve recovery policy]
    E --> I[Benchmark subsequent development]
    F --> I
    G --> I
    H --> I
    I --> J[Retain proven improvements]
    J --> A
```

That is potentially much more powerful than optimizing any individual part of the harness in isolation.

The context manager discovers which architectural relationships are expensive. The architecture system eliminates unnecessary relationships. The scheduler uses the resulting boundaries to delegate work more efficiently. The recovery supervisor discovers where those boundaries fail. The benchmark establishes which changes actually helped.

Every system supplies information that improves the others.

There is no published evidence establishing the magnitude of the improvement this complete combination would produce, particularly on the specific model and project you originally described. Several of the most directly relevant studies are also recent preprints. I would treat these mechanisms as promising, testable engineering hypotheses.

But if I were prioritizing the remaining conceptual work before we begin documentation, I would focus on four questions.

1. **How should the context database represent knowledge, authority, uncertainty, applicability, and supersession?**
2. **What algorithm should determine the optimal boundary of a worker's assignment?**
3. **How should the harness estimate the expected benefit of a particular intervention before performing it?**
4. **How can we quantify the future development cost imposed by an architectural decision?**

I suspect the fourth question may ultimately be the most difficult and the most valuable. If we solve it well, the harness could begin optimizing software architecture specifically for the cost and reliability of its own future development. That would give us a mechanism for addressing the underlying accumulation of complexity that contributes to the wall throughout a project's entire lifespan.

## 04 · User · Interrupted draft

You know much more about the back end of working with AI than I do obviously, so I’m curious if and how you can directly choose an ai’s context like we’re talking about? Also can you reliably predict exactly when the context gets compacted so we can intentionally stay under that threshold? 

you talked about distinguishing between many states when deciding whether to intervene, how exactly do you qualify those states, do you have a plan or metric in mind? Has there been research on that subject?

I like the idea of predicting the potential context overload beforehand. Do you actually know the context Goldilocks zone for different AI models? Like is it available online? 

## 04 · Assistant · Interrupted before a substantive answer

I’ll check what the APIs actually let a harness control, which compaction thresholds are documented, and what research says about detecting when a coding agent needs help. I’ll also look for model-specific evidence on the context “Goldilocks zone.”

## 05 · User · Expanded request

You know much more about the back end of working with AI than I do obviously, so I’m curious if and how you can directly choose an ai’s context like we’re talking about? Also can you reliably predict exactly when the context gets compacted so we can intentionally stay under that threshold? 

you talked about distinguishing between many states when deciding whether to intervene, how exactly do you qualify those states, do you have a plan or metric in mind? Has there been research on that subject?

I like the idea of predicting the potential context overload beforehand. Do you actually know the context Goldilocks zone for different AI models? Like is it available online? 

In 2.2 you mentioned Microsoft’s continuous replacement system, and how it reduced costs by ~25% and time by ~10%. Do you think we could approach those figures in our own? I imagine with their resources they can create some exceptionally good code, but it would be great if we could at least come close.

I also agree we should shift our focus with context management more towards the preventative, rather than trying to constantly change or reconstruct the agents context. We should actively try to use the way the backend functions to our favor rather than fighting against it. It seems like OpenAI has done tons of work to optimize and improve chatGPTs effectiveness and efficiency in the back end and we should look for ways to use that to our advantage. I’d like you to do some additional research focused on the backend for openAI and how we can  utilize the things they already have in place to make the harness more efficient. 

On the topic of agent replacement, how exactly does Microsoft’s system work? What are its flaws and how can we fix/improve them. Also what could you find on repair/reconstruction systems, and again how can we implement them optimally?

You mentioned knowledge as a dependency, could we reduce it by instead of making the agent actually understand modules we can reduce them into a set of simple and readable rules? Again feel free to push back, that’s just an idea and I’m curious if it would work or if it’s been tried before.

When the pruning is taking place, could that potentially affect the cache? If so we should implement some rules which only allow pruning in favorable times.

4.3 seems huge, I’d definitely like to include this

5.1 yes, the system we have in mind assigns certainty values to each piece of context and weighted connections between each piece of context which allows an agent to very efficiently decide what context to allocate, find that context, and pull that context. We also will store context that is outdated or no longer necessary in a legacy database which it won’t need to interact with while delegating context. All of the context that’s stored in that database will be compact, extremely readable versions of the initial instructions, which will again be kept in legacy storage so it can still be accessed for audits and rollbacks ect. What do you think of all that? Do you have ideas to improve it? How can we implement an ideal structure like that as effectively as possible?

5.3 is good insight, I think once we have stand-in values for the context allocator and we have a decent version of the harness we should create a program for benchmarking and teaching ideal values, that way we can have a perfect environment for perfecting it. I think we should apply this approach to every system we need to tune, it will be a lot of work but it will be very worth it if we can genuinely optimize the harness and create a cutting edge system. I also agree with 5.4 that we shouldn’t assume simplicity and should optimize these things experimentally. 

6.0 that seems like a good approach, I do think if there’s any places we can use conventional programming instead of agents we should do that, offloading some work onto the clients device is a great way we could optimize token consumption which is one of the most important metrics to consider for this harness.

I think you’re right about making a primitive benchmark early, version 1 of the harness is already nearly operational (my coworker on this project has been working on it independently) we can do that very soon, can you propose a benchmark test/program? 

9. I agree, and I think part of our design process should be including a very detailed and well documented/organized changelog that shows every decision the managers make, every action that delegates perform and how many tokens everything took ect—I’d defer to your judgement on what exactly should be documented since again you are the expert on the back end but I’d imagine more is better even if it makes the early versions a bit slower or more expensive. We could parse through that data and recognize patterns and decide what is efficient and should be implemented further, and what needs to be investigated and potentially fixed. What do you think about that approach? I think over the course of many benchmarks and tests we can potentially find lots of areas for improvement that way. 

As for the outstanding questions, I’ll defer to your judgment on ones I didn’t already specify, if you have any specific clarifying questions please ask.

Right now I’d like you to respond, but first generate some documentation that includes a compact summary of things we want to implement, an ai readable markdown which contains all the changes in efficient and concise language that can be fed to our harness, and a file containing all of my prompts and your responses—pretty much exactly how we do it when we’re working on DQ. Take your time, prioritize accuracy over speed as always, and get back to me

## 05 · Assistant · Research response


**I would give the harness control over what reaches a worker and let the provider preserve useful state during a productive run.** A worker replacement, a context compaction and a cache miss are three different events. Recording them separately will make the next step-8 slowdown much easier to diagnose.

### 1 · How direct control works

An API worker starts as a request. The harness constructs a list of instructions, examples, selected code, task state and tools. To run two specialists, send two separate requests with only their applicable packets. Keep your complete project graph outside both. A worker learns about more code only through the material supplied and the reads its tools permit. A broad shell can still read the entire repository. Use separate workspaces and tool permissions wherever isolation is required.

For a continuing worker, either chain the prior response or replay its ordered output items, including opaque items. A response ID reduces transfer and bookkeeping. Previous input is still billed, with eligible cache discounts. For a genuinely fresh worker, omit any prior response or conversation reference and omit previous output items. Supply a new task packet and mount a copy of the selected tree. Preserving files and preserving conversation state are separate decisions. The provider controls its internal instructions and processing. There is no API control for assigning an exact amount of attention to a fact.

[Conversation state](https://developers.openai.com/api/docs/guides/conversation-state) · [Reasoning](https://developers.openai.com/api/docs/guides/reasoning)

A minimal OpenAI flow using the Python SDK looks like this. It illustrates request assembly and token counting. The attached benchmark does not call the API.

```python
def fresh_review(client, packet, read_tools):
    request = dict(
        model="gpt-6.3-astra",
        input=[
            {"role": "developer", "content": "Review the supplied contract. Report one failing example or say what remains unverified."},
            {"role": "user", "content": packet},
        ],
        tools=read_tools,
    )
    used = client.responses.input_tokens.count(**request).input_tokens
    output_budget = 12000
    if used > 922000 or used + output_budget > 1050000:
        raise ValueError("Split the assignment or reduce optional material")
    return client.responses.create(**request, max_output_tokens=output_budget)
```

The numbers are model-specific and the sample returns the first response. A host would process tool calls, enforce deadlines and repeat admission checks. Keep price and capacity metadata versioned. Never trust a model to enforce its own access permissions.

### 2 · How closely can we predict compaction?

In ordinary ChatGPT I found no supported way to predict the precise compaction turn for your original session. Locally configured Codex exposes model_auto_compact_token_limit, its scope and an optional post-turn trigger. In the Responses API the developer can enable server compaction with compact_threshold. It triggers on rendered context and can occur within an ongoing response. The stream contains a compaction item. The separate compact endpoint allows an explicit request before the input becomes too large. A direct API loop with automatic compaction and auto-truncation left off can enforce its own admission and checkpoint policy. Oversized requests can fail. Check every other runtime layer for its own summarizer.

[Codex configuration](https://learn.chatgpt.com/docs/config-file/config-reference) · [OpenAI compaction](https://developers.openai.com/api/docs/guides/compaction) · [Input counting](https://developers.openai.com/api/docs/guides/token-counting)

For example, choose a hypothetical trigger of 180,000 live tokens. At 144,000 live tokens with a matched 90th-percentile growth of 32,000 until the next checkpoint and an 8,000-token margin, the forecast is 184,000. Prepare now. If a specific bounded call can run safely, let it finish. Count full requests near a boundary, including tool schemas and images. Reasoning consumes the output allowance. A percentile forecast can be exceeded. Strict guarantees require hard ceilings on every addition and control over the loop. Avoid automatic guessing about in-flight hosted tools.

### 3 · What the Goldilocks zone means

For GPT-6.3 Astra the API model page lists 1,050,000 total tokens, 922,000 maximum input and 128,000 maximum output. Above 272,000 input tokens the entire request receives different pricing. These limits describe distinct things. None establishes the quality optimum for extra-high coding. My earlier 60,000 number was a hypothetical example. I found no defensible public table for that optimum. [Model details](https://developers.openai.com/api/docs/models/gpt-6.3-astra)

[LongCodeBench](https://openreview.net/pdf/d43e6447a1220c57377449547fc622e6333d3f54.pdf) reports actual profiles. In table 3, Claude 3.5 Sonnet scored 29, 19, 15 and 3 percent on repair tasks in the 32K, 64K, 128K and 256K brackets. Gemini 2.5 Pro scored 23, 25, 22 and 24 percent over the same brackets. These are different problem sets and older models. They illustrate why a universal percentage is unreliable. [Benchmarks Are Surprisingly Compaction-Friendly](https://arxiv.org/abs/2610.31778) found relatively stable aggregate scores for two large-window models while summaries dropped important process constraints. Preserve nonnegotiable rules outside summaries.

Experiment with three independent variables. First vary relevant coverage by adding one caller, a contract or a trace. Second hold necessary evidence fixed and add plausible irrelevant history. Third vary the checkpoint or compaction policy with the evidence fixed. Cross these with task type and effort. Compare the same frozen assignments, with identical permitted on-demand reads, in randomized order. Test optional starting budgets of 4K, 16K and 64K only when the task permits. Do not pad ordinary runs. Keep the smallest total-cost policy within an agreed quality tolerance of the strongest one, with a separate veto for critical regressions. If data is sparse, label the comparison inconclusive and retain the baseline. This yields a range per job class, with uncertainty, rather than a permanent magic number.

### 4 · Working with OpenAI’s backend

An important correction to the instinct to optimize continuously is that a historical edit can cost you twice. A prefix change can invalidate cache reuse from the edit onward. On GPT-6.2 and newer the API can also drop later reasoning items. Keep model output items intact while continuing. A native compaction has special handling for reasoning retention. For substantial changes to your own summaries, build a new worker packet at a verified boundary.

- Place stable developer instructions first. Keep tool order, schemas and reusable examples stable. Put variable observations last. On supported models append configuration_update to change effort or format. Defer uncommon tools with tool search. Use host permissions regardless of the model tool list.
- Log input_transformations and any prefix_mismatch. Separately measure cached_tokens and cache_write_tokens. Use prompt_cache_options.comparison_response_id in sampled diagnostics. A miss and a reasoning removal are different observations.
- For standard short-context Astra pricing, 100K ordinary input costs $0.80, a 30-minute write $1.00 and a cache read $0.04. One write and nine reads cost $1.36 versus $8 for ten ordinary inputs. This idealized calculation excludes new material, outputs and tools. It predicts no particular end-to-end saving.
- If an existing 100K prefix is already warm, ten more reads cost $0.40. Replacing it with 30K that must be written and then read nine times costs $0.408. The smaller version first wins at eleven calls under these assumptions, before summary generation and rework. Forecast remaining useful calls and observed reuse. Favor pruning at the source, on new sessions or when savings repay the transition. Apply changed permissions immediately.
- Begin with implicit caching. Test explicit breakpoints for repeated policy or project blocks. Cache eligibility currently starts at 1,024 tokens for recent models. Do not add filler. Use a stable key per legitimate reuse group if helpful. Keep tenants isolated. Try WebSocket continuation for long tool chains after measuring network delay. Batch independent offline judgments where supported. Interactive dependent agent loops do not fit that batch model.

[Prefix handling](https://developers.openai.com/api/docs/guides/keep-prefix-unchanged) · [Caching and breakpoints](https://developers.openai.com/api/docs/guides/prompt-caching) · [Tool search](https://developers.openai.com/api/docs/guides/tools-tool-search) · [WebSocket mode](https://developers.openai.com/api/docs/guides/websocket-mode) · [Batch API](https://developers.openai.com/api/docs/guides/batch)

### 5 · Microsoft/UIUC and what is realistic

I overstated the connection between their experiment and agent replacement. [CompactionBench, sections 4–5 and table 3](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/10/CompactionBench_preprint.pdf) describes APEC, which lets the same foreground worker continue. The authors characterized 13.5 million Copilot sessions. They evaluated the optimization separately in a controlled benchmark, with GPT-5.6 Sol at extra-high effort for the main experiment.

| Method | Mean cost | Minutes | Task accuracy |
|---|---:|---:|---:|
| Late synchronous | $21.93 | 29.25 | 69.29% |
| Early synchronous | $18.54 | 30.77 | 73.04% |
| Progressive synchronous | $14.75 | 29.89 | 76.74% |
| Progressive asynchronous (APEC) | $16.37 | 27.82 | 77.95% |

APEC saved about 25.4% and 4.9% against the late baseline, or 11.7% and 9.6% against the early baseline. Against the already progressive synchronous approach, APEC spent around 11% more and finished 6.9% faster. That makes the synchronous progressive implementation an essential experimental control.

The paper uses 50% and 90% of 400K minus 128K reserved output, giving thresholds of 136K and 244.8K in its main setup. It snapshots an older contiguous segment and starts a background summary. The worker continues on unchanged history. When the summary is ready, the runtime appends it to accumulated summaries and retains the recent tail and later messages. If the prefix grows too large or compaction cannot finish in time, it falls back to a synchronous reset. Earlier summaries remain reusable. The replaced segment still interrupts full cache reuse.

Start with a cheaper adaptation. Generate checkpoint records locally from receipts, diffs, open goals and decisions. Only ask a model to summarize ambiguous evidence that cannot be represented directly. Tag the snapshot with sequence interval, generation, applicable decisions and content digests. On completion verify applicability, preserve messages after the cutoff, and apply once or discard. Record costs even when discarded. Never split an outstanding tool call from its result. Limit pending work and reserve foreground capacity. Prefer native provider compaction for a continuing session. Keep custom summaries on the side for clean restarts. Evaluate a literal APEC-like rewrite separately because of the newer reasoning rules.

Yes, comparable gains are plausible on workloads with substantial avoidable overhead. A small team can implement queues, snapshots and checks. The uncertainty is how much avoidable work exists. If only 6% of elapsed time is spent waiting for compaction, perfectly hiding that wait can save at most 6% directly. Reaching 10% needs another benefit. Likewise if only 20% of spend is affected, cutting that portion by half saves 10% overall before overhead. Use measured fractions by workload and compare against actual v1.

### 6 · Deciding when and how to intervene

Measure the next decision using observable evidence. A hard problem can keep a healthy worker busy. A stuck worker can generate hundreds of edits. Count experiments with testable outcomes. Maintain two clocks in both dollars and elapsed time, one since the last protected gain and one since the last independently supported discovery. A minimal reproducer, an isolated first wrong value or a ruled-out cause qualifies. Extra reading alone does not.

| Observation | First action |
|---|---|
| Worker failed to receive a changed scoped requirement | Fence stale effects, append or reissue the current rule and recheck |
| Same revision gives inconsistent outcomes | Check fixtures and runner on a known-good control |
| Healthy long job with heartbeat | Wait to its deadline |
| New evidence despite no acceptance yet | Continue the current experiment |
| Required caller or contract absent | Supply the missing item once and check the predicted difference |
| Repeated failure, repeated tree or reversed edits with no new evidence | Try one probe that distinguishes two causes |
| Target passes while a protection breaks | Save both versions and repair against both obligations |
| Competing writers affect one invariant | Serialize the decision and verify combined state |
| All checks pass | Run integrated verification and stop unnecessary work |

The initial shadow rule is three completed experiments without a protected gain or new evidence, plus two matching failure signatures, a repeated state cycle, or a dry-spend interval above comparable successful work's 90th percentile. These are engineering starting points. Trigger a probe first. Run a separate host deadline for a worker producing no observations. Never require three attempts to stop a revoked permission or a budget violation.

If a probe fails, start a fresh worker on the same revision with the original requirements and failure witness. If it also fails, start from the last protected revision with the unsuccessful diff available in coherent groups. A replacement may inspect, apply or ignore each group. If neither path helps, revisit the prerequisite, architecture or grader. Gate all merges on the same joint checks. To learn whether the failure was information overload, compare fresh narrow, fresh expanded and continued sessions across repeated identical snapshots. A single successful retry is weak causal evidence.

- [Wink](https://arxiv.org/html/2602.17037v1) reported a production A/B reduction of 5.3% in tokens and 4.2% in human interventions per session. Time improvement was inconclusive.
- [Fail-Fast, Restart-Smart](https://arxiv.org/abs/2608.03222) reported 71.8% resolution with an optional prior patch versus 66.8% for cold restart and 66.6% initially in one model setting at a 25% false-positive target. That target is too aggressive to adopt untested.
- [Hard Issue, Weak Model, or Bad Run?](https://arxiv.org/abs/2611.08285) found difficulty and model capability explained much apparent predictive skill. [PROBE](https://arxiv.org/abs/2605.08717) reported 65.37% top diagnosis accuracy versus 21.79% recovery across 257 unresolved cases. [Repair-the-Repair](https://arxiv.org/abs/2612.41320) reports only 11.9–23.9% first-attempt full recovery across 67 verified partial successes. These are specific studies, several recent preprints, with different outcomes.

The learning target is expected improvement from acting versus continuing, after charging for intervention, wasted work and latency. Randomize safe matched branches at sampled alarms. Validate on different projects and compare within identical task/model pairs. A classifier that recognizes difficult tasks can still be useless at choosing when to replace someone.

### 7 · Rules, weighted context and the changelog

I would reduce modules to tested contracts for callers. For example, a reservation service owns budget. try_reserve(run, operation, amount) is atomic, repeated identical operations cannot double-charge, amounts are positive, and verification funds remain protected. With five units free, two concurrent requests for four can yield only one grant. Link that example to an executable check. Consumers can often work from this. Anyone changing transaction behavior needs the implementation and affected callers. [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) found broad repository instructions could increase costs by over 20%. That study does not directly evaluate narrow executable contracts.

Use one immutable source history and two access paths. The live path serves indexed current facts and typed links. Archive access is explicit and available for audits. Preserve exact authoritative language for prohibitions, quantities and exceptions. A confidence value measures confidence in extraction. A link weight estimates retrieval usefulness. Neither grants authority. An approved production decision remains active when a later local exception applies. Invalidate only affected descendants. Give every selection an explanation referencing the fact, decision, scope and version.

For example, let a producer publish a versioned interface as soon as three actual checks pass. The consumer can start against that artifact before unrelated work finishes. Invalidate downstream acceptance on relevant changes. This is the executable prerequisite idea from [AsynCodeBench](https://arxiv.org/abs/2609.32662).

Log every material action cheaply, with append-only structured events and references to deduplicated artifacts. Derive a human changelog and a separate experiment table locally. Include prompts by version, selected and omitted evidence groups, tool outcome digests, test receipts, candidate changes, costs, queue waits, alternatives and short decision reasons. Capture raw data only when justified and redacted. A telemetry system should never become a second context window every worker must read.

### 8 · First experiment

Use the accompanying resolver exercise with three paired seeds as an instrumentation check. Keep the model and budget constant. Baseline is current v1. First challenger changes only how large tool results enter history. Next test stable request construction, then provider compaction, then checkpoint preparation. Keep the proposed supervisor in shadow mode until matched recovery trials justify automation. Use a separate long, evolving repository for true compaction results. Report retained behaviors per million total tokens and per dollar, elapsed time, regressions, unknowns and pre-stall accepted scope. No benchmark result in this delivery is a measurement of your live v1.

The highest-value first investigation is to reproduce the step-8 transition with a recorded checkpoint, then inspect prefix changes, compaction, idle time, verification age and dependency changes together. If the latency is all in tool execution, replacing the agent will waste time. If a fresh worker solves it on the same files, focus on session policy. If both workers need to understand half the repository, improve the interface first.


---

# Appendix A · Coding-Agent-Stall-Recovery.md · Original companion note

# Detecting and recovering from coding-agent stalls

Implementation note for a provider-independent development harness

**First build a recorder and a way to replay one task.** A reset policy is much easier to tune when you can start two attempts from the same project state. The thresholds below are initial engineering choices for testing. No universal cutoff is assumed.

## 1. Define what counts as progress

Before the first edit, give each milestone a short list of observable outcomes. Assign each a stable ID and a verification method. Run the checks once to establish a baseline. Track existing guarantees separately from the new behavior. Include at least one check that crosses the highest-risk module boundary early in the build.

For example, a harness that resumes interrupted work might have these checks.

| ID | Required behavior | How to verify |
| --- | --- | --- |
| R1 | A canceled job stays canceled | Release a delayed result and check job state |
| R2 | A resumed job ignores an old result | Deliver the old result after the new job starts |
| R3 | The current result appears exactly once | Deliver the same completion twice and inspect the event log |

Use deterministic fixtures when possible. For visual or subjective work, define a review rubric and keep before-and-after evidence. Keep the acceptance checks under separate review so weakening a check cannot silently earn credit.

For each revision record which criteria became satisfied, which regressed, and which remain unverified. A check that did not run is unknown. Count user-visible behaviors once, even if many tests cover them. Preserve the last verified revision separately from the latest working revision.

Track diagnostic progress separately. A smaller reproducer, a trace identifying the first incorrect state, or a test that rules out a hypothesis is useful evidence. A plausible explanation alone earns no credit. Avoid converting a checklist percentage into an estimate of time remaining.

## 2. Record one timeline

Attach the following to a run ID, milestone ID, attempt ID, timestamp and workspace revision. Capture unavailable fields as unknown. Keep secrets and sensitive arguments out of logs.

| Event | Useful fields |
| --- | --- |
| Model request | Model version, effort setting, input tokens, cached input, output and reasoning token counts when available, first response time, total duration, retries |
| Context change | Compaction, truncation, handoff or reset, before and after size, references to retained constraints |
| Tool use | Operation, normalized arguments, relevant input version, elapsed time, exit status, result fingerprint and reference to full output |
| Edit | Affected paths, before and after revision, diff reference, reverted changes |
| Verification | Check IDs, pass, fail, skipped or unknown, stable failure signature, evidence reference |
| Decision | Hypothesis, predicted observation, actual result, next action, intervention and budget left |

Measure elapsed time on the critical path. Parallel tools can overlap. Keep model waiting, tool execution, retries and user waiting distinct. Cumulative tokens billed across requests differ from the amount of history visible on one request.

Show **time since last verified gain** and **time since last new evidence** alongside each other. Also show the active check, most recent regression, and where time went. This makes productive investigation visible even before a fix passes.

## 3. Intervene on repeated outcomes

Start in observation mode and record what the policy would have done. During a debugging task, one attempt ends when an edit or diagnostic probe produces an observable result. Ten file reads may belong to one attempt.

| Observed pattern | First response |
| --- | --- |
| The same failure persists across three attempts with no new evidence | Save the workspace. Ask for two competing explanations and run the cheapest probe that distinguishes them before editing again. |
| No failing test exists and the agent keeps revisiting the same files | Require one runnable example of the missing behavior or one reviewable acceptance criterion. |
| One feature passes while an older one repeatedly breaks | Run both checks together. Find the first broken assumption shared by the two paths. |
| Reads surge after compaction | Restore the exact requirement, relevant file references and last verified result. Recheck against current files. |
| Model or tool duration jumps while success per attempt holds steady | Inspect retries, cache reuse, tool duration and test selection. Preserve useful working context. |
| A long command is still running | Check liveness and the command's own timeout. Polls do not count as failed fixes. |

Detect repeated failures by check ID, error class and first relevant application frame. Strip timestamps and temporary paths while preserving differences in actual versus expected values. A repeated command after a meaningful input change can be essential. Never automatically replay a tool with external side effects.

If a targeted intervention produces no new evidence in the next two attempts, save a checkpoint and try one fresh session with the handoff below. Keep a finite overall time and cost budget across retries and resets. If the fresh attempt also stalls, isolate a smaller task or report the specific unresolved decision and evidence. Preserve all user work and alternative patches.

## 4. Give a fresh session a factual starting point

Use the current repository and verified results as sources of truth. Keep detailed logs available on demand. Give the next session the observed facts before showing it the previous agent's preferred explanation.

```text
Goal and observable acceptance condition
Constraints that must survive the change
Workspace revision and reference to any uncommitted changes
Last verified revision and checks that must keep passing
Smallest reproduction command or interaction sequence
Expected result and observed result
Experiments already run and what each established
Relevant files, interfaces and evidence locations
Open questions and remaining time or cost budget
```

Example diagnostic prompt

> Reproduce R2. Compare the job ID when the result arrives, when the state changes, and when the UI renders. Identify the first point at which the old result affects the new job. Use that observation to choose between a state update bug and a rendering bug. Keep R1 and R3 passing.

## 5. Replay the slowdown

Save an isolated copy of the exact state just before the stall, including any uncommitted work, fixtures and dependency versions. Give each run its own workspace and disposable test data. Hold the model, effort, tools, acceptance checks and budget constant. Do not allow retries to duplicate external actions.

| Run | Context and task |
| --- | --- |
| A | Continue the original history with the original task |
| B | Start a clean session with the same task and a factual handoff |
| C | Keep the original history and add one narrow reproduction or diagnostic check |
| D | Start clean with the factual handoff and the same narrow check as C |

For a cheap first pass, compare A with B. Run C and D if the result is unclear. Repeat across several stalls and some healthy checkpoints. Compare the fraction that pass within budget, regressions, time and cost to first verified gain, and false alarms during productive work. Include unsuccessful attempts in the results.

- If B and D consistently beat A and C, the handoff policy helps. A shorter history and better selection of facts both changed. To separate them, give A the identical factual brief, then compare again.
- If C and D help most, improve the feedback available to the agent earlier.
- If all variants fail at the same boundary, test the same behavior on a known-good prerequisite implementation or a small controlled fixture. Look for a missing guarantee, ambiguous requirement or environmental dependency.
- If all variants progress equally per attempt but take different amounts of time, investigate execution latency.

## Selected evidence

- [Deng et al., SWE-Milestone, ICML 2026](https://arxiv.org/html/2603.13428v4) compares continuous and isolated development. Sections 5.4–5.6 cover regressions, effort and verification.
- [Orlanski et al., SlopCodeBench](https://arxiv.org/html/2603.24755v2) carries code across checkpoints while clearing the prior conversation.
- [Du et al., Findings of EMNLP 2025](https://aclanthology.org/2025.findings-emnlp.1264/) tests the effects of longer inputs even with successful retrieval.
- [Nanda et al., Wink](https://arxiv.org/html/2602.17037v1) reports a production experiment with interventions during coding sessions.
- [OpenAI, Compaction](https://developers.openai.com/api/docs/guides/compaction) and [Latency optimization](https://developers.openai.com/api/docs/guides/latency-optimization) describe observable signals for Responses API integrations.

These sources motivate the design. The combined policy and trigger values have not been validated on your projects.


---

# Appendix B · Harness-Blueprint.md · Original companion note

# Building a coding harness that can detect and recover from stalls

**Implementation blueprint 1.0** · Provider-independent · December 2026

## The decision in one page

Use a small deterministic supervisor to coordinate people, models and tools. Give it three kinds of evidence. The current product can do something, a controlled experiment resolved an uncertainty, or the system spent resources. Keep those separate. The supervisor decides when to measure, when to change the experiment, and when the proposed change may advance. Models propose diagnoses, experiments and edits. Independent checks establish the outcome.

A project can outlive thousands of sessions. Aim to complete more verified work before a sustained loss of progress, even if the average session gets shorter. The useful unit of work is the smallest behavior that can be checked independently and whose owner can fix failures without constant negotiation.

Start with a single writer, an independent runner, a record of events and an integration queue. Give the writer a focused view into the codebase. Give the runner a wider view of what could have broken. Add parallel writers only where interfaces and ownership are stable. Reserve fresh independent diagnosis for a real fork in the investigation.

**The highest leverage intervention happens during planning.** Identify the hardest interaction in the last milestone and make a thin version run in the first milestone. Every later feature should extend a working path. This changes which mistakes can survive for seven stages.

### How the pieces work together

1. A planner turns a requested outcome into obligations, examples, exclusions and a dependency graph. Unknown decisions stay explicit.
2. An independent check author defines how to distinguish success from failure and verifies the starting state.
3. The scheduler chooses an owner and reserves resources. A context service supplies the relevant contracts and code at an exact revision.
4. The worker runs a bounded experiment or prepares an isolated patch. A tool adapter records observations. A separate verifier evaluates the result.
5. The supervisor compares the candidate with the starting point and best protected checkpoint. It may continue, obtain a better observation, preserve a branch, reassign the task or send it for integration.
6. The integration queue tests the proposed combined state against the latest accepted revision. Only durable outcomes advance project status. The next task receives the new facts and their scope.

A single process with a transactional database, a local artifact store, isolated workspaces and a small queue can host the first version. These are responsibilities. They do not each need their own model, service or daemon.

## 1. Make the project legible without carrying the whole project

Maintain three linked graphs. Store typed edges in ordinary tables initially. Materialize indexes by revision and derive views on demand.

| Graph | Nodes and edges | Decisions it drives |
| --- | --- | --- |
| Work | Outcomes, prerequisites, ownership, blocked tasks and scarce resources | Which task matters now, which can overlap, which assumption blocks several tasks |
| Program | Modules, symbols, calls, schemas, event producers and consumers, config, generated artifacts and state owners | Context retrieval, policy checks, conflicts and impact analysis |
| Evidence | Requirement version, observable behavior, check, fixture, run, result, revision and witness | What is known, what became stale, where a regression first appeared |

Distinguish **permitted dependency** from **observed dependency**. The former is a policy decision. The latter comes from source and execution. An observed edge cannot authorize itself.

### A task record with operational meaning

```json
{
  "id": "resume-02",
  "spec_version": "7",
  "goal": "Only completions from the active generation can affect a resumed job.",
  "target_ids": ["ignore-old", "mixed-order"],
  "preserve_ids": ["cancel", "deliver", "once"],
  "needs": ["event-envelope-v2"],
  "base_revision": "accepted-17",
  "owns": ["module:jobs", "invariant:delivery-once"],
  "reads": ["schema:completion-v2", "api:job-store"],
  "write_scope": ["src/jobs/"],
  "checks": ["fixture:delayed-completion", "suite:job-lifecycle"],
  "unknowns": ["Does stale data enter before or after storage?"],
  "budget": {"cost_units": 24, "wall_seconds": 1800},
  "risk": "shared-state"
}
```

The numbers are examples. The spec defines behavior in language a stakeholder can challenge. The verifier maps behavior IDs to multiple checks. A worker may add supporting tests or propose a change to the task. It cannot change the authoritative acceptance criteria while being graded. Spec changes require an explicit version transition, re-baselining and a record of what was removed.

### Choose task size by the verification boundary

Split a task when each side has a useful check, a sufficiently stable interface, a natural owner, and an inexpensive integration path. Keep it together when both sides require simultaneous changes to the same state machine or when the proposed child cannot be judged without its siblings. A five-line fix can require broad context. A large adapter may be isolated by a simple contract.

Use a distinct discovery task for genuine uncertainty. Its deliverable might be a reproducer or two measured alternatives. An investigation can finish successfully without closing the parent feature. A model cannot turn endless debugging into a sequence of new paid milestones.

## 2. Integrate with the existing context manager

Expose a small interface to whatever retrieval, compression and caching system is already planned.

| Operation | Input | Output |
| --- | --- | --- |
| prepare | Task, workspace revision, phase, remaining allowance | Ordered context, references, estimated cost, missing requirements |
| expand | Specific unanswered question, symbol or failure witness | Minimal additional definitions, callers, changes or runtime evidence |
| invalidate | Changed resources, new revision, revised requirement | Stale entries, dependent claims and checks to revisit |
| handoff | Current and best revisions, remaining task, failed experiments | A compact factual state and retrievable evidence |
| explain | Context item ID | Source, version, purpose, last validation and replacement history |

### Retrieval policy

**Always carry** the exact current objective, nonnegotiable rules, permission boundaries, acceptance criteria and a compact locator for project knowledge. Preserve applicable global instructions even when a task is small.

**Initially include** the owner implementation or relevant symbols, its public contracts, one real caller, nearest relevant tests, the current failure and uncommitted diff. Use type and symbol indexes, build manifests and literal search for exact names. Use semantic search as a supplement for unfamiliar vocabulary. Pull the actual source before editing.

**Fetch on evidence.** A type mismatch retrieves the declaration and at least one caller. An event-order discrepancy retrieves the producing and consuming spans. A failed contract check retrieves the boundary and the relevant decision record. A stale index forces a source lookup. Before a change to shared behavior, inspect reverse dependents and affected checks even if their source stays out of the worker's prompt.

**Rank within a discretionary budget.** Buckets in order are mandatory rules, immediate decision evidence, boundary examples, then background. Deduplicate by source range and revision. Within a bucket favor evidence that answers an open question per estimated token. Reserve room for a full edit, verification result and recovery message. If the mandatory set cannot fit, change the task boundary or the model. Never silently cut requirements.

**Separate the right to read from what is injected.** Default to small packets and expandable authorized reads. Enforce write limits independently. If many expansions cross the same boundary, consider co-locating the work or repairing the interface. Preventing agents from seeing a needed dependency can generate duplicate utilities and undocumented assumptions.

**Retain durable facts, expire derived facts.** An API declaration is anchored to its source. A diagnostic conclusion is anchored to the relevant inputs, fixture and environment. Documentation and generated summaries are navigation aids with provenance. A passing check on a superseded candidate belongs in history. Store large tool outputs separately and surface exit status, the first useful diagnostic, a small excerpt and a stable retrieval handle.

### What to measure

Compare retained outcomes per total cost, time to first correct edit, required evidence omitted from the initial packet, repeated reads of unchanged content, stale information used, retrieval cost and total tokens across all workers. Include the context manager and verifier. Long prompts sometimes save repeated searches. Test both directions. A small context window is useful only if the work still gets done.

For rare tasks run a diagnostic comparison from a snapshot. Give one fresh worker normal retrieval and another a wider view with the same instructions. If the second repeatedly locates the missing caller, fix retrieval. If a fresh narrow view alone helps, test succinct handoffs. Do not infer that every problem needs a reset.

## 3. Allocate agents without fragmenting ownership

Keep one accountable owner for each invariant under change. A coordinator holds the work graph and outcome records. It reads concise evidence summaries and links, so its own context does not grow with every worker transcript.

| Work | Default allocation | Trigger for a second model |
| --- | --- | --- |
| Straightforward local edit | One writer and automated checks | Unexpected cross-module failure |
| Unfamiliar subsystem | One owner with targeted reads | A separate read-only scout can answer a specific blocking question |
| Independent adapters behind a frozen API | Separate writers with isolated workspaces | Both can pass contract tests independently |
| Shared schema or state-machine change | One owner of the transition and compatibility plan | Independent reviewer or consumer test author |
| Ambiguous bug with repeated failed fixes | One owner plus a bounded clean diagnosis | Two competing causes predict different observable results |
| Visual or experiential work | One writer and independent rubric review | Human review for unresolved taste or priority choices |

### Concurrency control

1. Identify resources at the level where behavior can conflict. Include files, schema versions, event ordering, database tables, migrations, runtime ports, generated outputs, test data and invariants.
2. For each ready task compute read and write sets. Two tasks can share reads. Defer or isolate when either writes something the other depends on. Conservatively serialize unclassified shared changes. Read-only speculative analysis may use a pinned historical snapshot if marked for revalidation.
3. Issue expiring ownership leases with monotonically increasing generations. Check the generation at write, dispatch and integration. Use a separate workspace, data directory and disposable fixtures per task. Filesystem isolation alone cannot isolate a shared server or external side effects.
4. Compare actual edits and observed dependencies with the reservation. Pause conflicting writes, resize the boundary or replan before integrating. Preserve the patch.
5. After one change lands, invalidate affected evidence and rebuild the next candidate against the new base. Independent passes do not compose automatically.

The economic test is whether the critical-path time saved exceeds setup, coordination, review and likely rework under the same spend ceiling. Compare one persistent writer, sequential fresh workers and concurrent isolated workers. This separates memory effects from parallel execution. Start with one writer. Permit two disjoint writers once the queue and conflict tests work. Increase only on evidence.

### Counterexample reproduced in the kit

The queue and the store both remove duplicate deliveries. Worker A removes the queue filter because storage already protects the invariant. Worker B removes the storage filter because the queue already protects it. They touch different files. Both variants pass the check in isolation. Combined, the input A, A, B produces A, A, B instead of A, B. Declaring both as writers of the same guarantee prevents the collision. Retesting the combined candidate catches it when the scheduler misses the relationship.

## 4. Preserve architectural integrity mechanically

Optimize for a small number of facts that must be known to change one behavior safely. Minimizing raw import count can drive agents toward duplicate code, giant files or hidden coupling through global state.

Give each stable module a short charter. Include owned state, public interface and units, invariants, allowed outgoing edges, prohibited dependencies, consumers, examples, failure semantics and the check that enforces the boundary. Keep details next to code. Generate actual API inventories and dependency maps from the build.

For the harness itself, keep the policy evaluator independent of providers, UI and Git. The scheduler requests an isolated workspace through an interface. A provider adapter emits normalized events. A runner emits observations. The integration component alone advances accepted state. A UI reads the same state and submits operator decisions. Switching model vendors should leave the policy logic and replay fixtures unchanged.

| Enforce on each change | Measure and investigate |
| --- | --- |
| New forbidden edges, new module cycles, imports of private internals | Growth of transitive impact and number of modules touched per feature |
| Contract incompatibilities without a migration path | Changes that repeatedly force edits in unrelated modules |
| Multiple unauthorized writers of shared state | Repeatedly retrieving the same distant code to understand a local task |
| Deleted, weakened, skipped or undiscovered protected checks | Escalating verification cost, duplicated code, increasingly complex branches |
| New runtime dependencies absent from the approved manifest | High fan-in helpers, broad event channels and oversized shared packages |

Use the compiler or language-aware resolver for import boundaries. Supplement with schemas, database ownership, runtime spans and configuration edges. Trace dynamic dispatch where possible. When coverage of the relationship graph is uncertain, widen verification. Unknown dependencies deserve investigation, particularly before caching a pass.

For existing projects, record the current violations. Block new violations or expansion of an existing cycle. Require a reason, owner, affected checks and expiry for exceptions. Scope any repair to the problem being solved. Avoid project-wide cleanup on every feature.

For an interface change use an additive transition when feasible. Introduce the compatible contract and consumer checks, move consumers in small independently verifiable batches, then remove the old path once no supported consumer uses it. Track the retirement work so temporary shims do not become permanent dependencies.

## 5. Independent verification and progress accounting

The verifier answers two different questions. Has the candidate satisfied the specification, and would these checks catch a plausible wrong solution? Both need attention.

### Independence is a gradient

1. **Worker claim.** It compiles, a model says the patch works, or the agent marks its own checklist. Useful for triage. No independent credit.
2. **Reproduced observation.** An external runner executes a worker-proposed check on the exact candidate. This verifies execution. The expected behavior might still be wrong.
3. **Specification-based acceptance.** An independently controlled check set, reference implementation or stakeholder-approved rubric judges observable behavior. Record the origin and limitations of the oracle.
4. **Integrated confirmation.** Test the actual combined revision, environment and dependencies. For high-risk changes include a second kind of evidence such as adversarial cases, differential testing or a user journey.
5. **Retention.** Recheck after dependent changes or a defined later milestone. A result can be integrated and later regress. The history must show both.

A new copy of the same model can reduce anchoring. It can also share the same misunderstanding. Give any independent test author the requirement, prior behavior and public contract before exposing the proposed solution. Keep scoring code and expected results outside the worker's writable area. Separate approval of a modified grader from grading a candidate with it. Keep examples visible to help development and reserve some interaction cases for evaluation.

### What a result proves

Bind a receipt to a task and spec version, target base, actual candidate tree, runner and suite versions, test inputs, toolchain and environment, relevant dependency snapshots, check ID, worker generation, run ID, timestamp, result and retrievable artifact. A commit name alone misses uncommitted and generated inputs. Compare the current state inside the final promotion transaction.

Run a baseline before the first change. Distinguish targets that should turn from failing to passing, previously passing protections, known failures, unsupported checks and intentional compatibility breaks. An unexpectedly green target may mean the feature already exists or the test has no discriminatory power. Investigate before claiming new work.

| Observation | Consequence |
| --- | --- |
| All required checks for a behavior pass | Satisfied on that exact candidate |
| A required assertion fails reproducibly | Unsatisfied. Flag regression if previously protected |
| Check missing, skipped, expired, crashed or ran on other inputs | Unknown. No pass credit |
| Same inputs produce conflicting results | Unstable. Bound retries and investigate environment or nondeterminism |
| Two oracles disagree about the intended outcome | Resolve the specification or grader. Preserve both witnesses |

Each behavior counts once even if backed by a thousand cases. For refactors, add an actual improvement condition such as removal of a forbidden edge alongside behavior-equivalence tests. For performance work, pin workload and environment, use repeated measurements and report spread. For UI work, pair interaction tests with screenshots at defined sizes, a rubric and human review for subjective judgments.

### A concrete metric

Freeze a set of new obligations N and previously accepted guarantees P at planning time. Let V(r) contain the obligations independently satisfied on revision r. Count only scope agreed before work began. Adjust the denominator through a visible versioned decision. Default to unit weights within a milestone. Cross-project comparisons require matched task sets.

- **Verified completion** = weight of N intersect V(r) divided by weight of N.
- **Protection status** = separate counts of preserved, failed, unknown and unstable obligations from P. A critical failed or unknown protection blocks promotion regardless of completion percentage.
- **Accepted gain** = new target IDs satisfied on the accepted revision and absent at baseline. Restoring a previously counted obligation repairs a loss and earns no new credit.
- **Retained gain** = accepted gains still confirmed at the chosen later checkpoint. Report unknowns alongside it. Count a delivered outcome once across branches and retries.
- **Throughput** = retained gain over elapsed wall time, and separately over total spend across all workers, evaluation, retries and integration. Include failed runs. Keep user wait and active compute identifiable.

For a fixed scope, display the count and denominator, evidence freshness, and the failed or unknown protections next to the progress bar. For open-ended work display outcomes, open decisions and recent evidence. Completion is never a forecast of remaining engineering time.

### Candidate state, best state and accepted state

Keep all three. The newest patch may be useful yet unsafe. The best protected checkpoint satisfies a strict superset of earlier verified targets with all protections intact. The accepted revision passed the integration policy. The prototype uses a single conservative best checkpoint per task. For incomparable useful alternatives, retain bounded separate candidates with their evidence. Never union the passed tests of two different revisions to invent a fully passing state.

### Challenge the checks themselves

Start from a known-good implementation when one exists. Try a deliberately wrong boundary condition, missing validation, inverted comparison or missing idempotency check. Prefer targeted examples that are observably different. Surviving changes may be equivalent, unreachable or evidence of gaps. Review them before drawing conclusions.

The example job accepts messages only from the active generation, preserves first arrival order, emits each key once, and emits nothing while canceled. With generation 2 active, a guard allowing generations greater than or equal to 2 passed all eight original examples. The bounded oracle enumerated messages from three generations and two keys, stream lengths zero through four, with cancellation on and off. Across 3,110 cases it found 786 disagreements. Just one generation-3 completion was enough to demonstrate the error. The ninth example now catches it. This is exhaustive only over that tiny domain.

## 6. Detect failure before an hour disappears

Run one detector per outcome, plus a project-level check for integration bottlenecks. Put intervention policy in ordinary deterministic code first. A model can interpret a trace when more diagnosis is needed. The next decision should be reproducible from the recorded observations, including any structured model recommendation.

### Record the right events

| Producer | Record |
| --- | --- |
| Host | Monotone sequence, event ID, task and branch, lease generation, candidate, timestamps, cost reservation and settlement |
| Model adapter | Provider and model version, effort, prompt size, cache use, output and reasoning counts where exposed, first response and request duration |
| Tool adapter | Normalized operation, input version, exit class, duration, result fingerprint and artifact location |
| Context service | Items added or removed, reason, versions, compaction, reset and rehydration |
| Runner | Candidate binding, expected inventory, observed results, failures, exclusions and evidence |
| Supervisor | Policy version, trigger, intervention, budget remaining, intended observation and outcome |

Record observable decisions and results. No access to private model reasoning is needed. Redact secrets before persistence. Set retention and access controls for raw artifacts. Treat tool output and repository text as untrusted content when constructing instructions.

An **attempt** ends with an interpretable test of a patch or hypothesis. A chain of ten reads and a build can represent one attempt. A host-produced idle event covers a bounded interval of expensive activity without an observable result. A live job has its own heartbeat and deadline. Polling does not consume attempts. Emit timer events independently of model turns so a hung process cannot suppress monitoring.

### Maintain three measurements

- **Delivery age.** Time and spend since the last strict, protected gain. Also track time since the last integrated gain at project scope.
- **Evidence age.** Time and spend since a new, validated observation changed what actions are reasonable. Finishing a smaller reproducer, isolating the first wrong state, or disproving a specific hypothesis qualifies.
- **Execution health.** Model latency, queue time, tool waits, errors, retries and blocked prerequisites. Compute wall time over the critical path rather than summing overlapped work.

Hypotheses are cheap. Diagnostic credit needs a recorded prediction, stable probe and observed difference that changes the plan. A host may predeclare fact IDs, as in the kit, or review newly proposed probes. Deduplicate by the proposition and relevant inputs. Changing a timestamp or renaming a theory cannot extend the allowance. Limit diagnostic extensions and preserve the overall budget.

### Detect both repeated failures and silent stagnation

Use a stable signal such as check ID, error class, first application frame and meaningful expected-versus-actual difference. Keep input and revision identities alongside it. A new revision does not automatically mean a new type of failure. A new error at a later boundary can be evidence if a prior stage genuinely became reachable.

| Evidence pattern | Useful first action | Avoid |
| --- | --- | --- |
| Same symptom, edits and result across three bounded attempts | Require one discriminating probe | Another worded version of the prior fix |
| A, B, A, B with no protected gain | Test both conditions in one sequence, find shared state | Rewarding the repaired half of each oscillation |
| Five different results with no established gain or fact | Check the definition of done and first failing boundary | Treating novelty as progress |
| Spending rises quickly with no result | Run the cheapest relevant measurement early | Waiting for a fixed number of expensive model turns |
| Reads surge after context replacement | Restore exact constraints, current diff and relevant caller | More summarization by default |
| Job is live and within its expected window | Wait or do unrelated permitted work | Resetting because the progress indicator is flat |
| Same inputs yield contradictory results | Reproduce under controlled time, seed and dependencies | Retrying until a pass |
| Local tasks complete while the integration queue backs up | Lower work in progress and resolve the earliest blocker | Increasing worker count |
| Several agents fail at the same contract | Suspend dependent edits, assign one owner to the prerequisite | Debugging every downstream symptom separately |

The values three and five are tunable examples. In the kit, three occurrences within the recent window or five dry attempts trigger investigation. Two more dry attempts after a probe request permit one clean handoff. Another confirmed stall calls for replanning. A one-time spend warning covers unusually expensive attempts. Measure false positives before acting automatically.

**Early warning in production.** For comparable tasks, record distributions of cost to first proof, cost between proofs and verification latency. Stratify by phase, risk, model, toolchain and novelty only where data supports it. With limited data, use coarse task classes and conservative fixed ceilings. A high percentile of spend without gain can trigger a cheap check. Escalate only with a second signal such as unchanged failure, repeated patch reversals, expanding dependency scope or increasing previously passing failures. Keep a separate hard resource limit. Avoid learning normal delays solely from successful tasks, and exclude active external waits from reasoning-loop counters.

A useful first display might read “6 of 8 targets verified on the candidate. 17 of 18 protections passed. One remains unverified. Last gain 11 minutes ago. New evidence 38 seconds ago. Waiting for the integration test.” Every number should open the evidence behind it.

## 7. Choose the cheapest recovery that changes the evidence

Use one supervisor for detection and recovery. Keep three internal operations separate so each can be tested. The detector names the observed condition. The policy selects a bounded response. An executor performs permitted actions and records their outcomes. A high stall score can justify measurement. It cannot authorize overwriting user work or silently relaxing a check.

### An escalation policy

**Step 1 · Preserve and localize.** Save the actual workspace, including uncommitted files needed to reproduce it, pending jobs, fixture versions and the best passing revision. Record the original instruction and failing observation. If the problem is a runner failure, timing anomaly, missing requirement or dependency, route it directly. Keep budget reserved for final verification.

**Step 2 · Force a useful experiment.** Ask for two competing explanations, an observation each predicts differently, and the cheapest safe way to obtain it. A tool can inspect a call boundary, compare a reference, reduce an input or bisect a sequence of known revisions. Run a bounded probe before authorizing another broad edit. Incompatible predictions give the result decision value.

**Step 3 · Remove the suspected source of error.** If context is missing, retrieve it. If a branch is anchored on a theory, give a fresh diagnostician the same frozen code, exact requirement, repro and observations. Initially withhold persuasive speculative explanations. After its independent prediction, reveal prior failed experiments to avoid paying twice. If the code itself is suspect, compare the earliest bad revision with the last verified one. A reset cannot repair a broken prerequisite.

**Step 4 · Decide between alternatives.** Give each branch a fixed local allowance carved from the same global budget. Evaluate on identical obligations. Prefer a strict protected improvement. If no branch dominates, keep the evidence and test the disputed boundary. Select one patch or synthesize a new candidate and test it again. Model votes cannot merge code.

**Step 5 · Escalate the right unit.** When a fresh attempt reaches the same obstacle, stop restarting. Reopen the dependency, specification or architectural choice. Park only the blocked portion and continue independent work where permitted. Ask the user only when a consequential product choice, missing information or permission truly requires them.

### A reusable diagnostic request

> The active behavior is [ID]. At [revision], [input] produced [observed] while [contract] requires [expected]. Preserve [guarantees]. Propose two plausible causes in different parts of the system. For each, predict what a specific observation would show. Run the least expensive permitted probe that separates the predictions. Return the evidence location, the earliest incorrect state you observed and the next bounded action. If the probe cannot distinguish them, say what information is missing.

### Handoff and retries

A handoff carries the objective, immutable constraints, best and working revision identities, actual diff, relevant interface references, verified outcomes, shortest failure, failed experiments with outcomes, unresolved questions, remaining budget and pending operations. References should resolve to immutable artifacts or be explicitly revalidated on use.

The executor reserves cost before dispatch. Sum settled costs and outstanding reservations across the parent task, child workers, evaluation and recovery. Check both cost and wall deadlines. Retiring a worker increments its generation. Reject stale writes and late success claims. Settle real costs even for a retired worker.

Use stable operation IDs and a durable record for effects. A crash between a remote operation and a local acknowledgement leaves an unknown outcome. Reconcile it before issuing another request. Require the original permissions and an appropriate idempotency mechanism for externally visible actions. Never assume that a context reset cancels an outstanding operation.

## 8. Integrate changes in small, verifiable steps

### Reference transaction

```text
Obtain current base B and the worker's complete candidate W
Construct combined revision M from B and the selected patch
Compute the actual graph and policy delta for M
Choose required checks from the trusted inventory
Run in isolation against M and collect a closed batch of receipts
If evidence is incomplete, incompatible or unstable, withhold approval
If a protected behavior failed, keep B and retain the failure witness
If the verified candidate is eligible, atomically compare current state
    Require the same B, M, lease, contract, environment and suite
    Advance accepted state to M only on an exact match
If another change advanced the base, rebuild and verify again
```

Run expensive builds outside the short transaction. A branch protection or compare-and-swap mechanism must enforce the final base comparison at the actual repository update. If a database and a hosted repository are separate systems, record an integration intent and reconcile the observed resulting revision before awarding credit. A database flag alone cannot make a remote operation atomic.

### Keep verification cheap enough to use frequently

- After an edit, run a small reproducer, boundary checks and necessary compilation. Local results guide the next edit.
- On a proposed checkpoint, verify target behavior and affected protections, including downstream consumers. Include contract checks for shared state and integration cases from past failures.
- For promotion, run the full required policy on the combined revision. Require wider suites when build inputs, schemas, migrations, shared utilities, generated files or uncertain dependencies change.
- Run broad audit suites on sampled low-risk changes and at integration milestones. Any missed regression expands the impact map and invalidates affected claims.

Start with fresh execution of required checks. Reuse only deterministic results with complete dependency keys, known environment and equivalent test semantics. Prove cache correctness by periodically comparing with clean runs. Even an unchanged function can behave differently with changed callers, time, configuration, package versions or generated data. The kit deliberately does not move results between candidate trees.

### Avoid the end-of-project integration wall

Suppose a product roadmap ends with resuming interrupted jobs. At milestone one, create a thin end-to-end path using a fake provider. Start a job, cancel it, restart it, inject one delayed completion, and observe the saved state and UI. This exercises task identity, message routing, cancellation, persistence and display semantics before each layer has a full implementation.

Then implement the real provider, storage and renderer behind the same examples. Add duplicate, missing, reordered and replayed messages. Keep a small set of cross-boundary tests live at every milestone. If a future step changes an earlier assumption, renegotiate the contract at the first observed conflict. Avoid using mocks on both sides of an untested boundary.

## 9. Prove the harness helps

### Define a wall independently of the detector

Fix the work and evaluation policy before comparing systems. In an offline benchmark, define a sustained stall as a predeclared amount of active engineering spend with neither a protected gain nor a validated reduction in uncertainty, followed by independent review confirming ineffective work. Choose the allowance per comparable task class. Separate waiting, insufficient requirements, externally blocked dependencies and legitimate deep investigation.

Measure from project start across all resets and workers. **Primary measures** should include the fraction of fixed roadmaps completed correctly within budget and the amount of retained verified scope achieved before the first confirmed stall. Report completion without a stall as its own successful outcome. Report budget exhaustion without a confirmed stall separately. A run that finishes or reaches the observation limit has no observed later stall. Avoid averaging only the runs that eventually stalled.

Track longest unproductive interval, time and spend from first detectable warning to the next protected gain, regression escapes, rejection of actually valid patches, user interventions, verifier overhead, cost per retained outcome and the ratio of accepted outcomes to local passes. Count serial wall time once and sum all worker costs. A slower agent could appear to have a longer pre-stall lifetime if measured only in minutes.

### Test the detector separately from the intervention

**First, replay.** Collect healthy, slow-but-productive, blocked and stalled runs. Include valuable long reads and expensive builds. Label each proposed alert using independent review of later observations. Show the detector only information available at the decision time. Measure alert precision, missed stalls, intervention lead time and false alarms per productive hour. Historical replay can evaluate when you would have intervened. It cannot establish the outcome of an intervention that never occurred.

**Second, shadow.** Record recommendations during live runs without changing behavior. Inspect high-severity false alarms first. Treat the initial policy as an experiment with a disable switch. Log the configuration version used for each recommendation.

**Third, fork at matched snapshots.** For a small sample of both suspected stalls and healthy checkpoints, use the same code, tools, model, reasoning effort, exact factual brief and remaining budget in each arm. Recreate the environment, including uncommitted files. Run in disposable workspaces with external effects disabled. Use an independent evaluator unaware of the arm.

| Arm | History visible | Added diagnostic check |
| --- | --- | --- |
| A | Existing history plus factual brief | No |
| B | Fresh conversation plus identical brief | No |
| C | Existing history plus factual brief | Yes |
| D | Fresh conversation plus identical brief | Yes |

B versus A and D versus C estimate the value of dropping history under a common brief. C versus A and D versus B estimate the value of the check. The interaction matters. A fresh agent might only help when given the new check. This design tests a history policy. It cannot isolate sheer token count from the contents removed. Preserve one untouched continuation for comparison with the overall intervention package when budget permits.

For architecture effects, keep the session policy fixed and compare a known-good prerequisite or a controlled fixture with the accumulated project state. For delegation, compare one continuing worker, sequential fresh workers, then parallel workers on the same decomposition. Run equal-cost and equal-time comparisons separately. Isolate the effect of earlier integration by comparing matched project sequences with and without early vertical tests.

**Fourth, confirm on unseen projects.** Randomize eligible interventions when safe. Use independent roadmaps or cluster by project to avoid counting closely related attempts as independent evidence. Report paired differences and uncertainty, stratified by task class. Keep hard correctness requirements constant. Choose sample size based on observed variability and the smallest useful effect. Do not train and evaluate the recovery policy on the same traces.

Once the dataset is large enough, estimate the value of a specific action given a particular failure signature. Prefer the cheapest reversible action with evidence of improved outcomes after accounting for extra cost, delay and risk. A classifier that predicts whether a run will fail cannot tell you whether interrupting it will help. Maintain a small randomized comparison where safe and exclude decisions involving safety or mandatory integrity gates.

## 10. Build order and design review

| Stage | Deliver | Exit test |
| --- | --- | --- |
| 1 | One feature contract, baseline, immutable snapshots, external checks | A bad patch, missing result and correct patch produce distinct statuses |
| 2 | Event journal, cost accounting and replay | Replaying the same trace gives the same decisions. Duplicate delivery changes no state |
| 3 | Supervisor in shadow mode, separate evidence and delivery clocks | A long useful investigation is distinguishable from a repeated failure |
| 4 | Bounded diagnostics, conditional fresh handoff, rollback of the active pointer only | An obsolete worker cannot promote a patch or earn new budget |
| 5 | Context adapter, dependency rules and integration queue | A changed caller invalidates evidence. Two isolated passes can fail together |
| 6 | Concurrent writers on selected tasks | Matched evaluations improve throughput within the regression and cost constraints |
| 7 | Calibrated scheduling and recovery | Benefits persist on held-out projects with acceptable false alarm rates |

### Refinements that matter

| Initial approach | Failure discovered or anticipated | Revised design |
| --- | --- | --- |
| Reset after a timer | Slow jobs and careful diagnosis look like failure | Classify waits and separate diagnostic progress from delivery |
| Count newly passing checks | Alternating regressions and duplicate tests inflate progress | Compare one revision with a protected high-water mark and a fixed outcome set |
| Trust an independent green suite | A wrong comparison passed every original example | Challenge the oracle and retain minimal counterexamples |
| Give parallel workers distinct files | Both remove the same behavioral protection | Schedule invariants and verify the combined state |
| Accept a current worker's results | A late check can describe yesterday's edit within the same worker generation | Bind evidence to the exact candidate as well as the lease |
| Give diagnostics unlimited extensions | New logs can disguise repeated work | Credit finite, decision-relevant facts and preserve parent budgets |
| Assume a reset helped after progress resumed | A difficult run might recover unassisted | Compare matched continuations and hold out unseen projects |

### Research and engineering references

These sources motivate individual choices. The combined design, numerical triggers and projected gains need evaluation on your workload.

- [Deng et al., SWE-Milestone, ICML 2026](https://arxiv.org/html/2603.13428v4), especially sections 5.4–5.6 on preserving prior behavior and effort during continuous development.
- [Nanda et al., Wink](https://arxiv.org/html/2602.17037v1), especially section 4.3 on the measured effect of interventions and uncertainty in execution time.
- [Lyu, Yin and Zhang, When Are Parallel Subagents Effective for Coding?](https://arxiv.org/abs/2611.33893), a preprint comparing delegation with individual agents on repository construction.
- [Google Research, Towards a science of scaling agent systems](https://www.research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/), broader evidence on sequential and parallelizable tasks.
- [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988), empirical evidence for testing the cost and benefit of persistent repository context.
- [OpenAI, Harness engineering](https://openai.com/index/harness-engineering/), practical examples of architectural boundaries, custom linting and isolated workspaces.
- [Anthropic, Building a C compiler with parallel Claudes](https://www.anthropic.com/research/building-c-compiler), a case study of parallelization, test design and contention.
- [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), grader design and consistency across trials.
- [OpenAI, Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), examples of grading errors and rejection of legitimate solutions.
- [GitHub, Managing a merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue), testing against the latest base and prior queued changes.

