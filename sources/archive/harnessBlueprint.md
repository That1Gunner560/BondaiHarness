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
