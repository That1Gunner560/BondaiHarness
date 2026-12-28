# Bonsai Adaptive Context Graph

*Proposed feature specification · 28 December 2026 · Working name for review by Gunner and Jaden*

**Bonsai should remember enough to reconstruct a decision, give each worker just enough to act on it, and know when new evidence changes that decision.** The durable store can be large. The model sees a small, authorized view assembled for its next action. Discarding that view must never erase the underlying decision or evidence.

This is a design proposal. The current [Bonsai project state](https://github.com/That1Gunner560/BondaiHarness/blob/efbc3bcfaa6160beaadfb3297240650142b84bbb/state.md) leaves G1's actual interfaces and results unverified. No performance gain, implementation, or change of project policy is assumed.

## 1. How the system fits together

Imagine a developer asks a worker to fix one failing test. The worker needs the failure, the implementation, the rules governing the change and enough caller context to avoid a regression. A reviewer may need the same rule and a completely different set of files. The manager may only need to know what is blocked and why. All three should read the same underlying facts.

| Stage | What Bonsai does | What comes out |
|---|---|---|
| Capture | Record the original decision, code revision or observation once. | A stable source reference |
| Interpret | Extract separately changeable claims and attach exact evidence. | Versioned records |
| Resolve | Apply permissions, scope, authority, time and replacements. | Current facts and explicit gaps |
| Retrieve | Find supporting context by name, text and typed links. | A small candidate set |
| Assemble | Include every obligation, then buy useful detail within the remaining budget. | A role-specific packet |
| Monitor | Check changes before work is used. Expand when new evidence warrants it. | A current packet or a specific reason to pause |
| Learn | Compare the cost and survival of independently checked work. | A reversible improvement to optional retrieval |

**Three levels of commitment.** *Core* means I would include the feature in the first useful implementation. *Next* means the design supports it and I would add it once the core is reliable. *Experiment* means the feature must beat a simpler alternative before it becomes a default. These labels are recommendations.

## 2. What to take from the five systems

### Graphiti and Zep · Time and history

**Keep** the original input, separately derived facts, links back to the input, and two timelines. One records when a statement applies. The other records when Bonsai learned about it. Combine text search, semantic search and graph neighbors where useful. [Zep paper, sections 2–3](https://arxiv.org/html/2501.13956v1)

**Adapt** how contradictions are resolved. A new comment may report a failure or suggest a different policy. It can only replace an approved rule if its authority and scope permit the change. A narrowly authorized change leaves other environments intact.

### MemORAI · Segments, evidence and focused search

**Keep** a short description of each coherent episode plus granular evidence inside it. Search summaries, individual entities and relationships to find multiple entry points. Retrieve a focused neighborhood before ranking. [MemORAI, sections 3 and 4.3](https://arxiv.org/html/2605.01386v2)

**Adapt** the segmentation around a decision, failed check, experiment or interface change. Preserve decisive turns and source spans even when they are rare. A system optimized to remember personal preferences would filter out many details a coding agent must keep.

### HippoRAG and HippoRAG 2 · Associative retrieval

**Keep** Personalized PageRank, which spreads relevance through connected records while repeatedly returning attention to the original query. Pair concepts with actual source passages. Search for relationships such as “which caller retries a canceled operation?” and retain direct source search when graph links are weak. [HippoRAG](https://arxiv.org/html/2405.14831v3) · [HippoRAG 2, sections 3 and 6](https://arxiv.org/html/2502.14802v2)

**Adapt** the graph to code. A named function, a line in a failing test and a verified call edge provide stronger starting points than a generic topic like “networking.” Run graph propagation only where direct reads leave meaningful uncertainty.

### A-MEM · Notes that improve with use

**Keep** small linked notes, searchable descriptions, keywords, and local revision of nearby notes as new evidence arrives. A new failure might connect a test to a configuration override that previously seemed unrelated. [A-MEM, sections 3 and 4.4](https://arxiv.org/html/2502.12110v11)

**Adapt** what the agent can change. It can propose tags, relationships and explanations. Store these as replaceable derived records. A new association has no power to rewrite the original requirement, grant permission or turn a hypothesis into a test result.

### HAGE · Relationship weights that depend on the task

**Keep** multiple signals for each relationship, a query-dependent choice of which signals matter, feedback from outcomes, and a penalty for expensive searches. [HAGE, sections 3–4](https://arxiv.org/html/2605.09942v1)

**Adapt** the source of feedback. A coding harness can check whether an edit passes, preserves prior behavior and survives later work. Begin with explicit rules for each role and phase. Learn a small ranking model from controlled comparisons before considering reinforcement learning or individually trained edges.

### What moved up the priority list

| Within-paper comparison | Observed result | Design implication |
|---|---|---|
| [MemORAI, tables 4–6](https://arxiv.org/html/2605.01386v2) | On LoCoMo-10, turn recall at 10 was 64.68% in the full design, 27.61% without topic segmentation, 51.77% with whole-graph ranking, and 62.01% with uniform weights. | Test meaningful boundaries and candidate selection early. |
| [HippoRAG 2, table 4](https://arxiv.org/html/2502.14802v2) | Mean passage recall at 5 was 87.1% in the full design, 81.0% without passage nodes and 86.4% without the LLM filtering step. | Preserve direct access to passages. Make extra model calls earn their cost. |
| [HAGE, tables 3–4](https://arxiv.org/html/2605.09942v1) | Its reported judge score rose from 0.698 for static edges to 0.739 for the full system. Its reported inference cost exceeded some competing retrieval systems. | Evaluate learned routing against total coding cost and verified behavior. |
| [Coding harness study](https://arxiv.org/abs/2609.20804) | Across its tested settings, applying rule-based omission before model summarization was the most efficient context strategy overall. | Trim repetitive outputs locally before paying for summaries. |

The studies use different tasks, evaluators and baselines. Each row informs a design choice. Adding the improvements together or projecting them onto Bonsai would be unjustified.

## 3. The data structure

### One history with separate access paths

**Core · Source history.** Preserve authorized original material under its retention rules. Record the quoted clause or exact source range, origin, timestamp, author or observer, project and content digest. Keep large logs and patches in deduplicated storage. Redact secrets before routine capture. Track restricted or unavailable evidence as a gap.

**Core · Active index.** Keep current permitted records searchable by name, symbol, scope, revision, type and full text. An ordinary query never silently brings a retired rule back into the active set. Freshness and permission checks still apply if the index is lagging.

**Core · Legacy access.** Retain prior versions and original wording for authorized audits and recovery. Support “what applied at time T?” and “what did we know at time T?” separately. A rollback creates a new version referencing the old one. A historical lookup cannot authorize a current edit.

**Next · Disposable views.** Build packet caches, outlines, embeddings and summaries from versioned inputs. Rebuild or discard any of them independently. Start with a local transactional database, indexed relationship tables and a content-addressed artifact store. These three logical views can share one database.

### Records and their contents

| Record | Essential fields | Example |
|---|---|---|
| Source | ID, origin, version, digest, locator, access and retention | An approved instruction or a test log |
| Claim | Stable ID, version, kind, compact text, exact clause references, scope, issuer, authority, validity, recording time, confidence, status | A retry limit for one environment |
| Task | Goal, exclusions, protected behavior IDs, owner, phase, base, environment, budget, generation | Change only the local simulator |
| Artifact | Type, revision, path or symbol, digest, material dependencies | A function at a specific revision |
| Relationship | Typed endpoints with versions, scope, provenance, validation time, optional features | A caller invokes the retry function |
| Observation | Observer, check, candidate, environment, inputs, outcome, timestamp, evidence | A cancellation check failed on build B |
| Packet | Task and role, snapshot, required IDs, selected versions, omitted groups, cost, expansion references and freshness conditions | One implementer's context |
| Checkpoint | Working tree, best verified tree, integrated tree, pending actions, unresolved checks, next probe, budget | A restart after a stalled repair |

A claim can be a decision, proposal, observation, derived conclusion or hypothesis. Keep **authority**, **extraction confidence**, **relevance** and **expected usefulness** separate. A model may be very confident it read a suggestion correctly. That still makes it a suggestion. Three summaries of one source count as one origin.

### Three graph views and two kinds of link

- **Work** connects tasks, owners, prerequisites, handoffs and readiness checks. It answers which task can proceed.
- **Program** connects symbols, imports, callers, state, configuration, schemas, event producers and consumers. It answers what an edit can affect.
- **Evidence** connects requirements, decisions, behaviors, tests, observations and revisions. It answers why a conclusion is currently justified.

**Core · Enforced relationships** include required prerequisites, protected constraints, verified dependencies and valid replacement rules. Each type has a defined operation. A prerequisite may require including a clause, a dependency may require rechecking a result, and a replacement may retire part of an older rule. These operations never depend on popularity.

**Next · Associative relationships** include similarity, historical co-change, shared failure patterns, likely relevance and prior retrieval utility. These help discover useful context. They can be downweighted or pruned without destroying the verified dependency record.

**Core · Evidence groups.** Represent an inseparable set with a group ID, membership and a rule such as “all of these” or “any one verified source.” A numerical limit travels with its units, scope and exceptions. A failing observation travels with its candidate and environment. Store this with ordinary membership tables.

## 4. How information enters and changes

1. **Core · Capture once.** Attach a unique event ID, a sequence number and any causal parent. Deduplicate retries without losing the timing of independent observations. Keep tool output as evidence, with no instruction authority.
2. **Core · Segment by meaning.** Use explicit boundaries first, such as a changed decision, a new patch or a test invocation and result. Keep a command with its outcome. Split independent clauses so one can change without retiring its siblings.
3. **Core · Resolve identity.** Match stable IDs, exact paths, signatures, scope and revisions before approximate names. Two modules can both define `retry()`. Ambiguous matches remain separate until a source resolves them.
4. **Core · Extract cheaply.** Read symbols, import edges, test IDs, file changes and exit codes with local tools. Use a model for ambiguous language only when interpretation could change a decision. Record what remains unknown.
5. **Core · Resolve conflicts.** Check issuer authority, applicability and explicit replacement. Apply an authorized exception only to the overlap. Preserve conflicting evidence. Block only the affected action if equal-authority instructions still disagree.
6. **Core · Update atomically.** Publish the new active versions, advance affected generations and mark dependent views stale in one transaction. Follow reverse links to derived claims, pending packets, gates and test evidence. If dependency coverage is unknown, widen revalidation.
7. **Next · Enrich locally.** Reconsider tags and links only near changed records. Track exact inputs for each derived summary. Discard results from an old generation that arrive after another change.

**A subtle failure to prevent.** A new rule can apply to an existing task even though the old packet could never have referenced it. Checking only the IDs already inside that packet would miss it. I would also record which scopes the packet queried. Inserting a matching rule invalidates those queries, including previously empty ones.

## 5. How Bonsai decides what to send

### Step A · Describe the decision

**Core.** Specify the next action, task, role, phase, project, branch, revision, environment, changed resources, known failure and budget. “Find why test X fails” and “approve this patch” need different evidence even when both mention the same file. If the question is a simple current status query, an exact database lookup may answer it without model inference.

### Step B · Establish the minimum safe packet

**Core.** Resolve permission and authority before optional search. Enumerate applicable obligations from the task and policy indexes independently of text similarity. Include exact prohibitions, exceptions, thresholds, scope, exclusions, known holds and critical unknowns. Follow mandatory dependencies to completion with cycle detection.

If that minimum is too large, split the work at a tested boundary or choose an authorized larger context. If a required source is unavailable, obtain the permitted original or hold the dependent action. An attractive search result cannot fill a missing obligation.

### Step C · Retrieve through several routes

- **Core · Exact lookup.** Start with error IDs, test names, symbols, explicit references and changed files. A direct lookup can finish the search.
- **Core · Lexical search.** Search code and natural language for exact identifiers, uncommon terms and phrases. Keep separately ranked results from each route so one noisy source cannot crowd out the others.
- **Core · Bounded graph expansion.** Begin with one hop from credible matches. Follow the useful direction, such as a failing test toward its implementation or a changed interface toward its callers. Limit optional fan-out per relationship type.
- **Next · Semantic retrieval.** Find paraphrases, aliases and unfamiliar names. Fuse ranked lists instead of treating unlike scores as equally calibrated. Include exact source spans as candidates in their own right.
- **Experiment · Weighted graph search.** When a question crosses modules, spread relevance across the authorized local subgraph. Restart from the original seeds to limit drift. Discount generic hubs, retain independent routes to rare evidence, and compare against a simple one-hop search.
- **Core · Fallback.** When the graph is empty, stale, ambiguous or missing a dependency, read the current source or perform a targeted lookup. Failure to retrieve a fact is insufficient evidence that it does not exist.

### Step D · Give each edge more than one weight

**Next.** Store observable features separately. Useful starting signals include relationship type, direction, source reliability, last validation, exact symbol match, semantic match, historical co-change, previously verified benefit and expected expansion cost. Role and phase select which of these matter now.

| Task | Relationships to emphasize | Detail to defer |
|---|---|---|
| Diagnose a failing test | Observed failure, input fixture, call path, recent relevant changes | Broad design history |
| Implement an interface | Specification, declaration, current source, consumer contract | Unrelated implementations |
| Check a shared change | Reverse callers, runtime users, configuration, protected checks | Unverified explanations from the author |
| Recover from a stall | Last good state, current diff, failed probes, changed assumptions | Repeated logs and superseded plans |

The same caller can rank highly during verification and low during a local refactor. Its actual dependency remains recorded in both cases. One global weight cannot express that distinction.

### Step E · Spend tokens on complete evidence

**Core.** Reserve room for generation, the next check and a targeted read. Count instructions and tool definitions. Estimate the incremental cost of the actual rendered content after deduplication. Start with useful evidence groups. Give no extra credit to copies of evidence already selected.

**Proposed first heuristic.** For each optional group, estimate how many open questions it resolves, weighted by consequence and evidence quality. Divide by the additional tokens required to include the group and its missing prerequisites. Recompute after each choice. Initially use ordinal judgments and explicit rules. Keep latency and model-call ceilings separate.

**Example with illustrative token counts.** The mandatory block and reserves have already been paid for. There are 600 optional tokens left.

| Candidate | Added tokens | What it contributes |
|---|---|---|
| Failure with exact fixture and input | 190 | Distinguishes a simulated timeout from a real one |
| Relevant caller and configuration | 230 | Shows which limit the code actually uses |
| Boundary test with expected attempts | 170 | Distinguishes retry count from total attempts |
| Three more copies of the same failure | 135 | No new originating observation |
| Full module overview | 520 | Broad background with little evidence about this failure |

The first three together cost 590. They answer three different questions. If the worker already has the fixture, recalculate the remaining cost. If the boundary behavior is mandatory for the action, move it into the mandatory block before considering these options. Leave unused budget empty.

**Experiment · Complementary evidence.** A declaration and its caller may only be useful together. Evaluate a small set of plausible pairs alongside single groups, and try replacing a greedy choice when a different combination covers more unresolved questions. Bound the search by time and candidate count. The simple heuristic has no guarantee of optimality.

### Step F · Render, expand and stop

**Core.** Render the stable role and applicable rules in consistent order, followed by the goal, current evidence, known gaps, next check, retrieval handles and expected return. Put rapidly changing details near the end. Include the exact source before an edit. Preserve important negative results and label omitted material.

**Core.** A tool result initially exposes status, the first useful diagnostic, exact relevant lines and a handle to authorized detail. An expansion request states the unresolved question and the references it needs. Return new evidence plus anything that must accompany it. Recheck permissions and freshness on every expansion.

**Next.** If another read is unlikely to change the next action, stop. If two attempted repairs repeat the same failure, seek a discriminating observation. The number two is an example trigger to test, never a universal reset threshold. Measure whether a wider view beats a fresh worker or a different experiment on the same snapshot.

## 6. Specialization, coordination and recovery

### Different packets for the same project

| Reader | Receives first | Can request when relevant |
|---|---|---|
| Planner | Outcome, constraints, acceptance criteria, unknown decisions, ownership and interface dependencies | Design alternatives and their evidence |
| Implementer | Current source, exact requirement, edit boundary, useful caller, target tests, live failure | Additional call paths, schemas and history |
| Consumer of a module | Tested contract, version, units, side effects, errors, ordering, one example and counterexample | Implementation if the contract is incomplete |
| Independent verifier | Original obligations, protected behavior, actual candidate, affected dependencies and independent checks | Extra callers, environment details and negative cases |
| Recovery worker | Working changes, best verified checkpoint, unresolved failure, failed experiments and next probe | Original observations and competing explanations |
| Manager | Readiness, holds, missing evidence, owner, budget and last verified progress | Specific evidence behind a disputed status |

**Core · Versioned handoffs.** A passing interface gate releases the dependent work for that contract version. A material change invalidates the release for affected consumers. Preserve partial work. The host rechecks permissions and freshness before dispatch, side effects and integration. Already-sent text cannot be withdrawn from a model.

**Next · Share observations.** Combine identical, permitted read requests across workers when the operation, revision, inputs and environment match. Distribute the immutable observation only to eligible consumers. Each decision still checks its own scope. Where independent acquisition is required, keep the observations separate too.

**Core · Checkpoint and restart.** Preserve the integrated revision, best verified candidate and working changes separately. Rebuild the packet from current evidence plus subsequent events exactly once. Reconcile pending external actions before retrying them. A later pass on an older tree cannot erase a current failure.

**Next · Stable rendering.** Cache reusable pieces by scope, source versions, permissions, role and policy version. On a continuing session, append a small correction if it is safe to do so. Rebuild cleanly when the old state would be misleading. Record actual cache usage when available. A matching local prefix gives no assurance of a provider cache hit.

## 7. Worked example · A local exception

*The following is a fictional test case for the design. The numbers describe the example, not Bonsai's own retry policy.*

### Before the change

An approved rule, R1, permits at most two retries after a timeout on an idempotent read. R2 prohibits a retry after cancellation. R3 prohibits replaying writes. A check passed on candidate A. A worker has a packet for the local simulator and a second worker is preparing production documentation.

### A new requirement arrives

The owner approves R4. In the local simulator only, a synthetic timeout on an idempotent read may be retried up to four times. The new limit replaces R1 only in that specific case. R2 and R3 still apply. The old simulator packet lists R1–R3 and has never seen R4. Its recorded scope matches the new exception, so the packet is stale even though the old IDs still exist.

| Situation | Effective maximum | Evidence to show |
|---|---|---|
| Local simulator, synthetic timeout, eligible read | Four retries, five attempts total | R4, R2, R3, fixture and counter boundary |
| Local simulator, genuine timeout, eligible read | Two retries, three attempts total | R1, R2, R3 and timeout classification |
| Production, eligible read | Two retries, three attempts total | R1, R2 and R3 |
| Either environment, canceled request or write | Zero further retries | R2 or R3 as applicable |

### What the workers see

- **Implementer** gets the new rule, surviving prohibitions, simulator entry point, timeout classifier, current counter logic and one failing example. A read of the production implementation is needed only if a shared path is affected.
- **Verifier** independently reconstructs the scope from the approved sources. It checks all four rows, including the difference between four retries and four total attempts. Shared implementation changes widen the checks.
- **Manager** sees that the local task needs a fresh packet. Unaffected documentation work continues. If shared behavior changes, affected checks must run against the integrated candidate.
- **Recovery worker** can retrieve the earlier pass on A as history. If B fails the cancellation check, a delayed repeat of A's pass leaves B failed. A missing required result for B remains unknown.

### Illustrative packet for the implementer

The following is the compact instruction portion. In a real edit the host would also attach the current source spans. The identifiers and file names are fictional.

```text
Task      T7 · repair the local simulator on candidate B
Scope     local simulator only · production behavior protected
R4        Allow up to 4 retries for synthetic timeouts on idempotent reads.
R1        Other eligible timeouts still allow at most 2 retries.
R2 / R3   Stop on cancellation. Never replay a write.
Failure   F12 on B · synthetic case stopped at 3 total attempts.
Boundary  Initial attempt + 4 retries = 5 total attempts maximum.
Read      simulator/retry · timeout classifier · failing fixture F12
Unknown   Does the simulator share the production counter?
Next      Inspect ownership of that counter before changing it.
Return    Changed symbols, relevant checks, remaining unknowns.
```

The host separately retains the record versions, exact locators, authority, affected scopes, rejected alternatives and permission checks. Sending all that bookkeeping on every call would consume tokens without necessarily changing the worker's next action.

### What the system should learn

If the distinction between retries and total attempts repeatedly prevents off-by-one failures in comparable tasks, promote the short boundary example for that task family. Keep authority and limits unchanged. Verify the benefit on unseen cases before making it the default.

## 8. Optimizations I would investigate

These are my design hypotheses, combining the five approaches with the project's [prior optimization research](https://github.com/That1Gunner560/BondaiHarness/blob/efbc3bcfaa6160beaadfb3297240650142b84bbb/sources/research/optimizationSynthesis20261227.md). They have not been measured on Bonsai.

### A. Track what could change the answer

**Core.** Each packet records both what it read and the scope of the queries whose answers mattered. A new override, a deleted caller or a new protected test can invalidate a prior decision even if none of the selected records changed. Start with a revision counter per affected scope. Refine the scope only when unnecessary invalidations become costly.

**Test** a new matching policy, an unrelated policy and a changed dependency. Any use of the stale permission fails the design. Compare unnecessary rebuilds against refreshing everything.

### B. Let a large graph guide a small prompt

**Next.** Distinguish nodes used to find evidence from nodes the model needs to read. A path might go from a test to a fixture, through a registry and into a configuration override. If the registry only identifies the override, its full contents stay outside the prompt. Retain the path for inspection. Include the registry logic whenever it changes the semantics.

**Test** the same matches with all path text versus the decisive endpoints and any necessary intermediate conditions. Count extra searches and wrong assumptions as costs.

### C. Retrieve the closest case with a different answer

**Experiment.** When a rule has exceptions, find a nearby case where changing one attribute flips the expected decision. For R4, pair a synthetic timeout with a genuine timeout under the same simulator. This teaches the boundary more directly than another example of the common case.

**Test** an ordinary example against a matched contrast pair at the same token limit. Score wrong-environment changes, missed exceptions and unnecessary restrictions.

### D. Learn which information is useful together

**Experiment.** When a specific failure is repeatedly resolved only after two reads, nominate that pair as a candidate group. Compare four variants on matched tasks, with neither optional item, each alone and both. Promote the pair only if its combined benefit survives total-cost accounting. Keep mandatory facts in every arm.

**Test** whether the saved searches and prevented repairs exceed extra packet size, maintenance and interference on tasks where only one item was useful.

### E. Remember failed probes with an expiry condition

**Next.** Record a failed diagnostic as “this test ruled out this explanation for these inputs on this revision.” A fresh worker avoids repeating it. Reopen the question when the fixture, dependency, environment or relevant assumption changes. An empty search records its exact scope and coverage.

**Test** repeated work avoided and useful probes incorrectly suppressed after an environment or source change. A negative observation must never become a permanent ban on reconsideration.

### F. Invest in summaries only after a reason to reuse them

**Experiment.** Start with source pointers and cheap outlines. Promote a region to a maintained summary or interface note when repeated retrieval and explanation cost exceed expected creation, refresh and validation cost. A volatile file may stay cheaper to read directly. Mandatory facts are captured immediately.

**Test** against eager summarization and pointers alone. Count the full writing cost, including summaries invalidated before their first use.

### G. Use retrieval history to identify architecture problems

**Experiment.** If unrelated tasks keep opening the same distant implementation, inspect why. A missing unit, failure guarantee or ordering rule in the interface may be forcing broad reads. Propose a focused contract improvement, validate it against the implementation and replay affected tasks. Preserve real dependencies.

**Test** whether a better contract reduces repeated reads and later regressions. A file that appears frequently may simply be a necessary shared dependency.

### H. Decide when another model call is unnecessary

**Next.** Exact status, ownership, freshness, affected-check lists and packet differences can often be computed locally. If the records conflict or the user needs interpretation, forward the evidence to a model. Merge duplicate observations before estimating the savings from any separate cache or routing policy.

**Test** whether a deterministic answer reproduces every requested status and qualification with fewer calls. Check missed ambiguity and subsequent corrections.

## 9. How it improves without corrupting memory

**Core · Record outcomes.** Log what was eligible, selected, excluded or expanded, the selection reason, the versions involved, the later checks and the retrieval cost. Preserve evidence references without saving private reasoning, credentials or complete prompts in routine logs.

**Next · Diagnose misses.** Identify the earliest stage that failed. If an exception was never extracted, repair ingestion. If it was eligible but absent from candidates, repair retrieval. If it was retrieved and then omitted, repair selection. If the worker had it and still acted incorrectly, investigate the instruction, reasoning or check before increasing weights.

**Experiment · Learn cautiously.** Use access frequency to nominate experiments. Estimate benefits from matched comparisons where optional context varies. Start with pooled estimates by task type and relationship. Keep sparse cases near the default. Train a router offline only with enough distinct examples. Change edge weights more slowly than routing preferences. Pin each policy version and preserve a rollback path.

**Core · Protect the objective.** No optional ranking policy changes access, grants permission, drops a mandatory item, weakens a check or promotes a historical pass. Keep independent grading material outside worker context. A repeated citation, a longer answer or more agent activity earns no success credit.

## 10. Interfaces and controls

These are proposed operations for a provider-independent service. G1 adapter names and availability remain to be confirmed.

| Operation | Behavior |
|---|---|
| `record(event)` | Ingest a permitted source or observation once. Return its stable ID and version. |
| `resolve(scope, effectiveAt, knownAt)` | Return applicable clauses, superseded portions, unresolved conflicts and missing evidence. |
| `prepare(task, role, phase, budget)` | Return ordered context, required coverage, gaps, omitted groups, cost and freshness conditions. |
| `expand(packet, question, refs)` | Revalidate the packet, then retrieve the smallest authorized evidence that answers the question. |
| `explain(packet, item)` | Show origin, scope, version, reason for inclusion or exclusion and relevant dependencies. |
| `invalidate(change)` | Update affected scopes and dependent records. Report which work requires revalidation. |
| `checkpoint(task)` | Save the current, best and integrated states, evidence and pending work. |
| `resume(checkpoint)` | Reconcile later events, refresh authority and select the next permitted action. |
| `observe(result)` | Attach independently checked results and costs to the exact task, packet, candidate and policy. |

**Inspection controls.** Show why an item was included, which facts changed since the previous packet, what evidence is missing, which workers depend on an item, and what each context group cost. Provide an authorized historical view, a way to disable optional learned ranking, and a way to compare a candidate packet with the current one before changing behavior. Explanations must respect the same access restrictions as retrieval.

**Implementation boundary.** The host can control what it reads, filters, stores, checks and sends through interfaces it owns. On a host-managed session it may have incomplete visibility into internal context, cache hits or compaction. Report unavailable telemetry as unknown. Apply actual file and tool permissions separately from prompt selection.

## 11. Build order and decision tests

### First build · A complete, narrow path

Start with one writer, one reviewer and the retry example. Implement the event and source records, active view, explicit scopes, version checks, exact and lexical lookup, one-hop dependencies, mandatory evidence groups, deterministic packets, expansion and a checkpoint. A manually curated fixture is sufficient to test the semantics before investing in automatic extraction.

**Pass conditions** include identifying the new exception, preserving untouched clauses, refusing stale evidence, isolating conflicting scopes, recovering after interruption and explaining each selected item. Include a duplicate event, a missing observation, an ambiguous symbol and a mandatory set larger than the budget. Split or escalate the oversized case without silently losing a clause.

### Next build · Improve one measured weakness at a time

Use the [Bonsai experiment backlog](https://github.com/That1Gunner560/BondaiHarness/blob/efbc3bcfaa6160beaadfb3297240650142b84bbb/docs/experiments/backlog.md). The trials below are proposals. No benchmark result or permission to run paid trials is implied.

| Existing comparison | Question to settle |
|---|---|
| E19 and E28 | Does the current view handle replacements, interruptions and historical evidence without stale reuse? |
| E02 and E08 | Should a caller or an extra targeted read be included immediately? |
| E21 and E22 | Which source spans and evidence groups are recovered by direct lookup, one-hop expansion and optional graph ranking? |
| E05 and E11 | Which role, detail level, instruction and phase budgets justify their cost? |
| E18 | Does a second optimization still help after the first has removed overlapping work? |

### Experimental build · Adaptive ranking

Compare a strong direct-search baseline, static typed links, query-dependent weights, focused PageRank and a learned router. Keep an arm with direct search and no optional graph expansion. Change one factor at a time before testing combinations. Keep permissions, exact obligations, tools, independent checks and total allowances fixed.

First evaluate retrieval against independently labeled source spans and complete groups. Then evaluate downstream work using held-out projects, later revisions, unseen follow-up tasks and multiple paired runs. An agent guessing correctly after missing a requirement still counts as a retrieval miss.

**Primary measure.** Count independently verified behaviors that still pass after later changes per total token, per dollar and per elapsed hour, reported separately. Include ingestion, summaries, cache costs, manager calls, failed attempts, expansion, recovery, review and verification. Count each behavior once at the same approved scope.

**Reject or revise** after any observed false permission, stale promotion, restricted disclosure or omitted critical obligation. Measure false stops, repeated reads, verification failures, median and tail latency, and uncertainty in paired comparisons. Prefer the simpler policy if the difference is inconclusive. Zero observed failures in a finite trial is a release screen, never a proof of safety.

## 12. Sources and implementation references

The five systems are complementary research references. The combined architecture and build order are my recommendations. I reviewed selected code paths for four projects and used the paper for MemORAI. I did not run or certify any upstream implementation.

- **Graphiti** · [Search and reranking implementation](https://github.com/getzep/graphiti/blob/e1ccaabb1f5e08929f885ec1a41fa9310b3fbbd2/graphiti_core/search/search.py#L258-L416)
- **HippoRAG** · [Fact retrieval and direct passage fallback](https://github.com/OSU-NLP-Group/HippoRAG/blob/d5c8329422e0a0b834a15874545cb6a74b4f9b26/src/hipporag/HippoRAG.py#L745-L787)
- **A-MEM** · [Local note evolution](https://github.com/agiresearch/A-mem/blob/ceffb860f0712bbae97b184d440df62bc910ca8d/agentic_memory/memory_system.py#L590-L660)
- **HAGE** · [Query-specific parameters in the public prototype](https://github.com/FredJiang0324/HAGE_MVPReview/blob/033d4b04dd27cccd1f0acdf58ae89939bd00fe93/memory/query_engine.py#L378-L445)
- **Bonsai** · [Original context proposal](https://github.com/That1Gunner560/BondaiHarness/blob/efbc3bcfaa6160beaadfb3297240650142b84bbb/sources/archive/harnessConversation.md#L1173) · [Implementation proposal](https://github.com/That1Gunner560/BondaiHarness/blob/efbc3bcfaa6160beaadfb3297240650142b84bbb/sources/archive/harnessImplementation.md) · [Blueprint](https://github.com/That1Gunner560/BondaiHarness/blob/efbc3bcfaa6160beaadfb3297240650142b84bbb/sources/archive/harnessBlueprint.md)
- **Bonsai** · [Handoff evidence study](https://github.com/That1Gunner560/BondaiHarness/blob/efbc3bcfaa6160beaadfb3297240650142b84bbb/sources/research/activeObligationContextStudy.md) · [Prior optimization synthesis](https://github.com/That1Gunner560/BondaiHarness/blob/efbc3bcfaa6160beaadfb3297240650142b84bbb/sources/research/optimizationSynthesis20261227.md) · [Experiment backlog](https://github.com/That1Gunner560/BondaiHarness/blob/efbc3bcfaa6160beaadfb3297240650142b84bbb/docs/experiments/backlog.md)

