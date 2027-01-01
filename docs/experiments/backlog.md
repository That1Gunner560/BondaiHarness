# Bonsai experiment backlog

Use this list for decisions that depend on what happens when Bonsai runs. Start with the smallest comparison that could change a decision. Keep a row here when the test is waiting for data. When the baseline is missing, identify the data needed to establish it.

[Trial template](trialTemplate.md) · [Research routing](../researchProtocol.md) · [Baseline and holds](../../governance/queue.md) · [Active claims](../../collaboration/taskRegister.md)

## Where to start

All entries are proposed and unrun. The order below is a suggested sequence. No trial, inference spend, tool deployment or default change is authorized by this list.

1. Resolve Q001 for G1 comparisons. Pin the code, model, available controls and independent checks. P001 remains a separate G0 proposal.
2. Use P002 to check what existing traces can tell us about requests, cost and repeated work. Missing usage stays unknown. Inspect authorized redacted data before buying more runs.
3. Start with E01 if the route supports effort selection. E02 is a useful alternative when the worker can receive evidence but effort is fixed.

## First comparisons

### E01 · Reasoning effort by decision type

**Decision.** Which kinds of decisions justify more reasoning time? Start with routine edits, failure diagnosis and planning. Classify each checkpoint from the information available before the decision. A failed outcome cannot retroactively make a case “hard.”

**Comparison.** At matched checkpoints, keep the same starting code, evidence, model, instructions, tools, tests and total budget. Compare the default effort with one supported alternative for the next decision only. Restore the same downstream policy in both arms. If effort can only be changed per session, start both arms fresh and report the session-level effect separately. If the route offers no control, record that dependency.

**Decision rule.** Measure total usage and elapsed time through independent verification and a later change, including retries. A cheaper first answer that adds repair work may lose. Keep the default if savings disappear, a protected behavior breaks or evidence is inconclusive. Only test a routing rule on unseen tasks after a category shows repeatable benefit. Charge for deciding the category too.

### E02 · Direct caller · [#5](https://github.com/That1Gunner560/BondaiHarness/issues/5)

For cross-module failures compare required evidence alone, the same evidence plus one direct caller, and an equally sized relevant neighboring excerpt. Keep optional instructions fixed. Record whole requests avoided, additional input, cache usage when observable, and follow-up regressions. Drop the extra context if fewer searches fail to translate into net savings at equal quality.

### E03 · Repeated diagnostics · [#7](https://github.com/That1Gunner560/BondaiHarness/issues/7)

Count repeated read-only sequences in authorized traces first. For example, how often does a failing test lead to the same error extraction and caller lookup? Estimate the repetitions needed to recover setup and maintenance costs. If frequency justifies a trial, compare separate reads, batching and a local helper returning equivalent evidence. Prefer batching if it ties. Stop if the helper loses a causal detail.

### E04 · Recovery after a stall · [method question #6](https://github.com/That1Gunner560/BondaiHarness/issues/6)

At the same repeated failure, compare continuing, one diagnostic that separates two causes, and a fresh worker on the same code. Match remaining budget and repeat within the same issue. Include an equally frequent random intervention to check whether the trigger adds value. Count both rescues and productive attempts disrupted. Keep automatic intervention off if gains disappear within issues or the checks are unstable.

## Further comparisons

| ID | Decision | Smallest useful comparison | What would change the decision? |
| --- | --- | --- | --- |
| E05 | Vary context by phase? | Compare a fixed optional evidence budget with a smaller or larger one during diagnosis, then implementation. Keep mandatory facts intact. | Change only phases where saved work exceeds extra lookups and repairs. |
| E06 | When should workers run in parallel? | On independent questions compare sequential reads with two concurrent readers and one writer. | Require a wall-time gain worth the total usage, duplicate work and integration cost. |
| E07 | Which dependencies slow later changes? | Apply the same unseen maintenance tasks to two functionally equivalent revisions with different coupling. | Count files touched, model calls and regressions. Include the cost of creating the simpler revision. |
| E08 | When should exploration stop? | At the same evidence checkpoint compare attempting a patch now with one more targeted read. Keep access to later reads. | Compare time to a verified patch, rework and missed constraints. Retain the read if dropping it costs more. |
| E09 | Do procedures transfer between projects? | On a held-out repository compare no hint, a generic hint and a reusable procedure stripped of project data. | Reject if the procedure carries stale assumptions, requires private material or only helps the original repository. |
| E10 | How much verification is useful between edits? | Replay recorded revisions with targeted checks and the full suite in parallel for comparison. Keep all required checks before acceptance. | Measure time to first failure and missed regressions. A missed critical failure rules out that selection rule. |
| E11 | Which optional instructions earn their cost? | Vary one optional suggestion on matched tasks. Hold required policies and evidence fixed. | Count induced reads, testing, elapsed time and retained quality. Keep added work when it prevents meaningful failures. |

## Maintaining the list

Search for an existing decision before adding a stable E number. Keep the question, comparator, deciding observation and any blocker together. Link relevant issues and the task claim. The backlog owns experiment status. Issues can carry discussion or a separate research question.

Move individual entries from proposed to ready when inputs and a [trial plan](trialTemplate.md) exist. For an authorized run, link its claim and mark it running. On completion record supported, rejected or inconclusive with the tested conditions, evidence link and next decision. For a blocked entry, name what would unblock it. Retain negative results and IDs. Replace the initial “all proposed” summary when the first status changes.

Use the [shared workflow](../../collaboration/workflow.md) for claims and review. Register durable evidence under [Sources](../../sources/README.md). Put any resulting adoption proposal in the [decision queue](../../governance/queue.md).


## Research-derived proposals

Jaden's deep agent (and either contributor under the [shared workflow](../../collaboration/workflow.md)) may propose a new comparison or refine an existing proposed comparison when research identifies a decision requiring local evidence. See [report routing](../researchProtocol.md#route-discoveries-from-completion-reports). No proposal constitutes authorization to run a test, spend budget, choose a new default or implement a feature.

- Dedupe by decision and comparison before assigning the next available stable E ID: refresh main, inspect active backlog claims and open PRs, never reuse or renumber a published ID. If the backlog is already claimed, include the proposed entry and blocker in the research report instead of creating another list.
- Include the **proposed/unrun status**, short decision, linked origin report/issue and evidence or source IDs, hypothesis, smallest useful matched control/variant, primary deciding measure and protected behavior, disconfirming result/stop condition, dependencies or data gaps, and the task/PR link. Link any external follow-up separately. For an existing entry, preserve its outcome and record the refinement and evidence separately.
- Publish through the usual scoped claim and self-verified PR; either verified agent may self-merge the nonconflicting proposal under [autonomous progress](../autonomousProgress.md). Report the ID or pending PR in the completion footer's `experimentProposals` and verify the main link when merged. Do not start a trial unless separately authorized with the [trial template](trialTemplate.md).


## Routed method-note comparisons

All below remain **proposed/unrun**. Q001 is recorded Open at this base; the [owner deferred Q001/P001](https://github.com/That1Gunner560/BondaiHarness/issues/12#issuecomment-8112696794), and canonical queue record update is pending separately. Q001, independently frozen evaluation and separately authorized trial plan/cap remain prerequisites. No execution, spending or adoption is authorized. [Scoped task](../../collaboration/tasks/task261226213200.json).

### Linked refinements to existing proposed comparisons

- **E04 — Recovery after a stall.** [#6](https://github.com/That1Gunner560/BondaiHarness/issues/6), [methods](../../sources/research/investigationIssue6.md); PR #31. Freeze prospective eligible checkpoint, issue and remaining-budget stratum; compare uninterrupted continuation, bounded cause-separating diagnostic, fresh worker only under same state/budget constraints, and equally frequent random intervention *within* eligible issue/checkpoint/budget strata. Record rescues and disrupted eventual successes, censored attempts, retained independent behavior and total cost including diagnosis and handoff. No actionable result if within-issue discrimination is absent, net benefit disappears, checks are unstable, or protected behavior regresses. Separate process failure from reasoning stalls; explicit holds and unknown effects are ineligible.
- **E07 — Coupling and later change.** [#17](https://github.com/That1Gunner560/BondaiHarness/issues/17), [methods](../../sources/research/investigationIssue17.md); PR #34. Vary one measurable cross-cutting invariant-responsibility fan-out property on independently equivalent revisions, not size/name/feature differences. Freeze unseen maintenance requests and equal final scope, model/tools/checks and resources; include refactoring/creation cost, files and owners/contracts touched, total repair and verification effort. Reject simpler-looking revision if no net confirmed maintained-behavior benefit, or regression.
- **E10 — Intermediate verification.** [#21](https://github.com/That1Gunner560/BondaiHarness/issues/21), [methods](../../sources/research/investigationIssue21.md); PR #39. Compare coarse changed-file baseline plus mandatory/prior-failure/unknown checks against conservative union of reverse *executable* dependency closure and observed resource inputs. Record last valid execution identity/input, not only last commit. Shadow both against full independent suite on held-out defects/revisions; fall back to full on stale/missing inventory, uncertain edge/resource/runner/toolchain/shared state. Count time to first true failure, overhead, missed regressions and exact current acceptance. Required full checks before acceptance remain mandatory; missed critical failure rejects selection rule.
- **E09 — Transfer across projects.** [#22](https://github.com/That1Gunner560/BondaiHarness/issues/22), [methods](../../sources/research/investigationIssue22.md); PR #39. Freeze minimal public-safe procedure card before seeing unrelated repository families; exclude forks/near-duplicates/templates and include superficially similar inapplicable cases. Compare no optional hint, short generic hint and card, with same mandatory context and independent checks/cap; count preparation, selection, repair, later change and false applicability. Reject stale assumptions, protected regressions, leakage or no net transfer advantage. No registry adoption without measured repeatable benefit.
- **E08 — Stop exploring.** [#24](https://github.com/That1Gunner560/BondaiHarness/issues/24), [methods](../../sources/research/investigationIssue24.md); PR #39. Same prespecified optional evidence checkpoint, freeze mandatory evidence and later read access. Compare attempt-now, one prespecified extra read, original ordinal ranking and pre-read gate; forecast outcome/action change before reveal. Measure downstream verified patch, rework, harmful/false changes, missed constraints, full reading/routing cost and all exhausted/inconclusive attempts. Prefer simpler comparator if no net gain; no protected evidence omitted.

### Additional proposed/unrun comparisons

#### E12 · Structured rename vs exact-context edit · [#16](https://github.com/That1Gunner560/BondaiHarness/issues/16)
**Status:** proposed/unrun. **Origin:** [method note](../../sources/research/investigationIssue16.md), PR #33. **Decision/hypothesis:** one narrowly specified, version-bound symbol rename may preserve semantics with fewer repairs than ordinary exact-context edits. **Comparison:** same held-out cases, trustworthy binding provider, target/revision, scope, materialized inputs, model/tool access, independent oracle/acceptance and finite budget; ambiguous/conflicting names, stale proposal, formatting and partial failure. **Deciding evidence:** correct actual changes, protected/unrelated behavior, rejection/clarification/repair, recovery and full resolver/review cost. Keep ordinary reviewed edits if binding is uncertain, correctness/repair gain disappears or a protected behavior fails. Dependency: Q001 plus verified binding and independent authorized trial.

#### E13 · Conditional fault-localization evidence · [#18](https://github.com/That1Gunner560/BondaiHarness/issues/18)
**Status:** proposed/unrun. **Origin:** [method note](../../sources/research/investigationIssue18.md), PR #35. **Decision/hypothesis:** optional differential coverage may narrow misleading traces, not improve every diagnosis. **Comparison:** ordinary trace/cause inspection vs conditional matched differential coverage groups on held-out reproducible failures, identical inputs/model/tools, scope, evaluator and finite cap; direct exception, wrappers, sparse/missing comparators, identical paths, unstable outcomes and uninstrumented faults. **Deciding evidence:** independently accepted repair, ties/abstention, instrumentation and reproduction overhead, diagnostic calls, turns, total burden and protected behavior. Prefer trace-only if already sufficient; reject false narrowing, unsupported rankings, no net benefit or regression. Dependency: Q001 plus actual authorized stable coverage/test inventory. Distinct from E02 caller context, E03 repeated reads and E04 stall recovery.

#### E14 · Early risk discovery and task order · [#19](https://github.com/That1Gunner560/BondaiHarness/issues/19)
**Status:** proposed/unrun. **Origin:** [method note](../../sources/research/investigationIssue19.md), PR #36. **Decision/hypothesis:** a minimal early integrated proof or validated risk-first seam may expose expensive wrong assumptions before later dependencies accumulate. **Comparison:** dependency-first vs highest validated uncertainty first vs earliest minimal vertical integration; fixed necessary prerequisites, same single writer, equal final approved scope, starting state, model/tools, caps and independent acceptance, paired/randomized tasks. **Deciding evidence:** first valid seam evidence, time to discover blockers, equal-scope verified completion, protected behavior, actual setup/discarded work/planning/repair/review cost. Reject ordering with no net benefit or protected regression; no gain from comparing a small probe to whole build. Dependency: Q001, frozen comparable final requirements and graph with explicit unknowns. Distinct from E06 worker allocation.

#### E15 · Initial obligation reconstruction · [#20](https://github.com/That1Gunner560/BondaiHarness/issues/20)
**Status:** proposed/unrun. **Origin:** [method note](../../sources/research/investigationIssue20.md), PR #37. **Decision/hypothesis:** independently reconstructing original obligations before writing checks may catch omissions shared by planner and verifier. **Comparison:** single planner-to-inventory vs separate source-first interpretation and reconciliation on frozen, held-out approved source; same final scope/model/tools/cap, evaluator ground truth established independently before both outputs. Include conditional/retired/ambiguous obligations and equivalent rephrasing. **Deciding evidence:** adjudicated omissions/distortions and false alarms, appropriate clarification, later independent behavioral acceptance, total incremental review and downstream repair. Reject invented mandates/lost obligations or no net benefit; unresolved truth remains clarification-required. Dependency: Q001, independent interpretation/adjudication custody. Distinct from retained-obligation/context selection.

#### E16 · Pre-failure review escalation · [#23](https://github.com/That1Gunner560/BondaiHarness/issues/23)
**Status:** proposed/unrun. **Origin:** [method note](../../sources/research/investigationIssue23.md), PR #39. **Decision/hypothesis:** receipt/evidence quality may predict which optional extra review opportunities matter beyond difficulty or stated confidence. **Comparison:** stated confidence vs independent substantive disagreement vs receipt-quality escalation at matched permitted escalation coverage/resources; independent initial observations before discussion; tune on separate calibration split, held-out task families with independent labels/adjudication. **Deciding evidence:** severity-weighted missed defects, unnecessary reviews, risk/coverage, full cost and retained behavior. Calibration alone is not utility; protect required checks and approvals, reject critical miss/no net gain. Dependency: Q001, verifiable observer, independent calibration and protected holdout. Distinct from E01 effort, E04 post-failure intervention and E06 parallel allocation.

#### E17 · Dependency-closed salvage · [#25](https://github.com/That1Gunner560/BondaiHarness/issues/25)
**Status:** proposed/unrun. **Origin:** [method note](../../sources/research/investigationIssue25.md), PR #39. **Decision/hypothesis:** bounded salvage of an agent-owned failed proposal may retain useful changes at lower total recovery cost. **Comparison:** dependency-closed salvage vs park only unaccepted agent-owned proposal and make fresh scoped proposal, same known base, approved obligations, protected human-edit fixtures, tools/tests and finite cap. Include interacting groups, mandatory dependency and unrelated human edit; exact combined candidate independently verified, not independent subgroup passes. **Deciding evidence:** retained verified work, combined protected regressions, preserved human edits, final acceptance, time/probes/recovery/total work and inconclusive attempts. Reject ownership loss, protected regression, unavailable baseline or no cost/retention gain. Dependency: Q001, actual approved isolated restore/reconciliation boundary. No destructive rollback or E04 restart modification.

#### E18 · Optimization interaction screening · [#26](https://github.com/That1Gunner560/BondaiHarness/issues/26)
**Status:** proposed/unrun. **Origin:** [method note](../../sources/research/investigationIssue26.md), PR #38. **Decision/hypothesis:** isolated improvements may amplify or undermine each other. **Comparison:** after admitted single-factor evidence identifies decision-relevant candidates, bounded matched full two-factor matrix (or carefully justified higher-factor fractional screening with explicit alias map), compared with constituent single-factor/ordinary baseline under matched task/code/model/control/evaluator conditions; replicate on fresh held-out blocks, targeted independent confirmation of candidate interaction, all setup/screen/confirmation cost counted. **Deciding evidence:** verified quality and complete scope, contrast magnitude/uncertainty, net total benefit and harmful combinations. Reject if signal vanishes on held-out confirmation, alias/confounding unresolved or protected quality drops; do not rank or adopt from arithmetic illustration. Dependency: Q001, supported single-factor measurements, predefined effects/alias assumptions and separately approved finite comparative protocol. Cross-links E01–E11, no new parameter defaults.


## High-priority research routing (#43–63)

All entries/refinements below are proposed/unrun, not new defaults or authority. Q001/P001 remain Deferred. P002 permits only measurement of existing accessible authorized redacted traces; no new calls. Require separately scoped trial authorization, exact eligible baseline and independent evaluator. Preserve all prior case checks, history, grants, and genuine holds. The proposed contrasts may be grouped or staged, never change multiple factors without a deliberate design.

### E19 · Research lead 43

**Status:** proposed/unrun. **Origin/routing:** [#43](../../sources/research/investigationIssue43.md) **D** applicability of prior evidence (adjacent E10, PR9, #62). **Comparison:** Same observation history, packet and checks: global revision expiry vs hash-only negative control vs typed complete dependency validity with full fallback. **Deciding observation and limitations:** Independently labeled false-current/false expiry across edits/retirement/unknown, no false grant; reuse net cost incl invalidation. Not test selection, packet rendering or skipping reads..

### E20 · Research lead 44

**Status:** proposed/unrun. **Origin/routing:** [#44](../../sources/research/investigationIssue44.md) **D** retrospective optimization proposal/selection (adjacent E09/E18/#55, do not take pending #8). **Comparison:** Incumbent/no change with ordinary review vs one retrospective narrow optional rule/adapter proposed from eligible trace failures; optional blinded preference vs validation selection same pool. **Deciding observation and limitations:** Future disjoint task outcomes, protected/counterexample retention and total search/proposal/review/repair cost. Requires lawful redacted data under P002; no self-rewrite or protection edits..

### E21 · Research lead 45

**Status:** proposed/unrun. **Origin/routing:** [#45](../../sources/research/investigationIssue45.md) **D** navigation actor (adjacent E01/E06; share #47/#59). **Comparison:** Native full solver exploration vs deterministic pinned-pointer stage vs separately admitted cheaper read-only explorer, downstream solver fixed. **Deciding observation and limitations:** Exact required anchor reach, no critical misses, false no-local answers and escalation, downstream verified repair/cost. No cheaper supported role = C unavailable. FastContext withdrawn; no efficacy claim..

### E05 · Research lead 46

**Status:** proposed/unrun. **Origin/routing:** [#46](../../sources/research/investigationIssue46.md) **R E05**, staged prerequisite. **Comparison:** Complete authorized payload vs deterministic schema-first vs whole-span extraction at fixed optional budget; only later E05 dynamic phase budget, optional learned arm only if justified. **Deciding observation and limitations:** Exact mandatory tuple/named inventory, authorized expansion and explicit omissions; safe next action and downstream verified behavior, full compression/lookup cost; no blind truncation..

### E22 · Research lead 47

**Status:** proposed/unrun. **Origin/routing:** [#47](../../sources/research/investigationIssue47.md) **D** navigation representation (not #45 actor). **Comparison:** Hold explorer/model/tools constant; lexical/direct source vs file outline, then on-demand neighborhood/semantic seeding only if warranted. **Deciding observation and limitations:** Independent spans/files/symbol/critical misses, index and source-read cost incl refresh/fallback, edited/cfg/macro/alias cases, real later repair. Same retrieval evaluator #59; no global index default..

### E23 · Research lead 48

**Status:** proposed/unrun. **Origin/routing:** [#48](../../sources/research/investigationIssue48.md) **D**, stage only after E01 and E04 (model identity change, not same-model effort or fresh worker). **Comparison:** Start capable-only, cheap-only, cheap timeout restart, gated single checkpoint escalation and matched random; later directional/step variants only if needed. **Deciding observation and limitations:** Paired rescue minus harm and unnecessary cost, independent retention, lost/stale context and unknown authority holds; real compatible admitted model routes necessary. Source-read/follow-up overrun flagged below..

### E24 · Research lead 49

**Status:** proposed/unrun. **Origin/routing:** [#49](../../sources/research/investigationIssue49.md) **D** tool-menu reachability (not #46 outputs or E05 context size). **Comparison:** Full eligible menu vs lexical small menu with identical irrevocable core vs state/dependency closed frontier/discovery under independent gate. **Deciding observation and limitations:** Required legal producer/route coverage, omitted recovery, prohibited metadata/effects and independently verified completion plus full schema/refill/replan cost; no inference of provider support..

### E25 · Research lead 50

**Status:** proposed/unrun. **Origin/routing:** [#50](../../sources/research/investigationIssue50.md) **D** instruction truth/freshness audit (not E11 usefulness of optional instruction). **Comparison:** Ordinary manual review vs same review + deterministic affected-reference/exact-pin screening. **Deciding observation and limitations:** Missed material conflict/stale factual claim, false positives on compatible specializations and existing exceptions, adjudication and actual scan/rework cost; no autonomous policy rewrite..

### E26 · Research lead 51

**Status:** proposed/unrun. **Origin/routing:** [#51](../../sources/research/investigationIssue51.md) **D** oracle exposure/order (after E15, shared verification program #52/#63). **Comparison:** Code-aware same-session tests, fresh implementation-hidden tests, independently pre-frozen tests plus additive white-box checks; hold downstream test protections fixed and separate first-pass versus augmentation. **Deciding observation and limitations:** Good control passes/bad fails intended reason, trigger-but-not-detect gap, correlated wrong assertions, valid alternate and final independent repair quality/total custody/setup cost..

### E27 · Research lead 52

**Status:** proposed/unrun. **Origin/routing:** [#52](../../sources/research/investigationIssue52.md) **D** generated test-suite strength (not E10 selection or #51 exposure factor). **Comparison:** Same initial suite + equal-budget extra ordinary review vs one independent targeted mutant/property falsification-and-repair round; broad mutation arm only if useful. **Deciding observation and limitations:** Critical defect detection and false-rejection on independently valid alternative, unseen sequence/real defect, suite size and full mutant validation cost. Run sequential to #51, don't change both factors together..

### E03 · Research lead 53

**Status:** proposed/unrun. **Origin/routing:** [#53](../../sources/research/investigationIssue53.md) **R E03** conditional branching extension. **Comparison:** Separate/ordinary diagnostics vs existing batch/fixed helper, then minimal guarded typed branching only after frequent stable branching traces. **Deciding observation and limitations:** Exact actual current evidence/findings and holds on changed/unknown branches; branch coverage, fallbacks and creation/review/maintenance/rework amortization. Keep batch if tie..

### E28 · Research lead 54

**Status:** proposed/unrun. **Origin/routing:** [#54](../../sources/research/investigationIssue54.md) **D** memory-write timing/granularity (not #43 applicability or PR9 packet presentation). **Comparison:** Same task streams, raw episode pointers vs eager summaries vs fixed window vs semantic typed segments. **Deciding observation and limitations:** Mandatory retention across checkpoint/interruption/withdrawn decisions, exact raw readback, false closure and total write/refresh/retrieval/review overhead. No broad memory service or deletion..

### E29 · Research lead 55

**Status:** proposed/unrun. **Origin/routing:** [#55](../../sources/research/investigationIssue55.md) **D** benchmark task screening (not E18 factor screening). **Comparison:** Fixed stratified subset vs cost-matched mid-difficulty within strata if history reliable vs one finite progressive confirmation; direct full eligible experimental comparison when feasible. **Deciding observation and limitations:** False nomination/elimination, top-candidate reversal/ties, critical miss, heldout independent quality and full preparation+confirmation costs. All required product checks unchanged; no benchmark-score-to-acceptance extrapolation..

### E30 · Research lead 56

**Status:** proposed/unrun. **Origin/routing:** [#56](../../sources/research/investigationIssue56.md) **D** harness failure causal trace attribution (not E13 code localization / E04 recovery intervention). **Comparison:** Same raw facts chronological logs vs typed dependency/receipt edges vs independent witness-based attribution. **Deciding observation and limitations:** Exact supported contributing set, false blame/abstention, correct safe next action on natural/injected known/unknown, complete instrumentation and overhead. No proof from explanatory label..

### E31 · Research lead 57

**Status:** proposed/unrun. **Origin/routing:** [#57](../../sources/research/investigationIssue57.md) **D** incoming tool result semantic trust (not #43 historical currentness, #62 caching or E10 test selection). **Comparison:** Schema/exit only + ordinary check instruction vs deterministic correlated invariants + selective actual readback vs blanket cross-check where feasible; hard authority/effect gates identical in every arm. **Deciding observation and limitations:** False accepts on well-typed wrong/partial/alias/late/missing results and false holds, unknown effect preserved, independent truth and checker/recovery cost. Any critical false pass/effect veto..

### E32 · Research lead 58

**Status:** proposed/unrun. **Origin/routing:** [#58](../../sources/research/investigationIssue58.md) **D** clarification materiality after context known (not E15 requirement extraction). **Comparison:** Proceed with legal assumptions vs ordinary clarification vs source-first action-delta/materiality gate; same scope and mandatory approvals. **Deciding observation and limitations:** Missed consequential ambiguity, false holds, needless question on recoverable fact, decision changed/owner time and retained independent acceptance; user interruption burden needs separate consented pilot..

### E21/E22 · Research lead 59

**Status:** proposed/unrun. **Origin/routing:** [#59](../../sources/research/investigationIssue59.md) **R shared evaluator for #45/#47**, reusable with E02/E08, not a third navigation experiment. **Comparison:** First score same frozen retrieval tasks/spans/groups without solver; reuse independent pure retrieval panel for proposed native/outline/explorer arms. Optional reference/no optional/retrieved packet on fixed downstream solver only when needed to separate retrieval from reasoning. **Deciding observation and limitations:** Exact required-span/group recall and invalid/excess/abstention, stale/scope and actual bytes/cost. Correct solver despite miss not retrieval pass; no hidden test disclosure..

### E33 · Research lead 60

**Status:** proposed/unrun. **Origin/routing:** [#60](../../sources/research/investigationIssue60.md) **D** plan representation (not E14 task order). **Comparison:** Same scope/risk-driven order, free-form plan vs typed revisioned DAG vs scoped graph-delta only where semantics captured. **Deciding observation and limitations:** Missing dependencies and correct invalidation/replan, actual plan-vs-effect divergence, protected checks and total graph creation/maintenance/review costs. No generic execution graph by default..

### E34 · Research lead 61

**Status:** proposed/unrun. **Origin/routing:** [#61](../../sources/research/investigationIssue61.md) **D** budget feedback/decision policy (not E01 reasoning effort or E06 worker count, not ledger security proof). **Comparison:** Same independently enforced limits: static statement vs measured vector feedback vs feedback+protected work/output reserve and stop rubric. **Deciding observation and limitations:** Verified useful result at matched resource prefixes, all-attempt completion, unresolved exposure/reserve integrity, truthful handback and actual overhead. No conversion from characters to metered tokens..

### E03 · Research lead 62

**Status:** proposed/unrun. **Origin/routing:** [#62](../../sources/research/investigationIssue62.md) **R E03 conditional memoization stage**; independently isolate skip-execution from batching/fixed helper; unlike #43 the question is duplicate *operation* cost. **Comparison:** After legitimate frequency/cold setup evidence, fresh pure reads vs exact full-snapshot cache key vs independently complete dependency-compatible key; name+args negative control. **Deciding observation and limitations:** Exact fresh returned bytes/provenance, false cross-scope/stale hit, setup/hash/invalidation/storage/review cost. If existing E03 helper doesn't test memoization, retain this named stage as proposed/unrun separate factor; only consider separate ID if later backlog needs separately owned trial. No cached test verdict/effect/permission..

### E26/E27 · Research lead 63

**Status:** proposed/unrun. **Origin/routing:** [#63](../../sources/research/investigationIssue63.md) **R PR9 longHorizonEvaluation grader challenge**, conditioned on #51/#52; distinct target (grader validity) but no duplicative stand-alone verification benchmark. **Comparison:** Same independent fixed good/alternate/bad/inconclusive challenge candidates, current frozen grader vs one source-linked shadow witness augmentation. Later repeated audit-all vs sample only if justified. **Deciding observation and limitations:** False accept/reject/wrong reason by category, preserved unknown, exact independently observed target+retained+deny+recovery obligations; total adjudication/witness/retest cost. If flawed grader, preserve history, quarantine paired results, repair and re-evaluate both; not a new product case..

### Shared requirements and evidence limits

All comparisons require matched scope and resources, origin-pinned independent evidence, explicit unknowns, adverse and successful controls, preserved acceptance and all-attempt total cost. No local efficacy measured and no provider/account/spending/implementation permission. #48’s report explicitly exceeded source/follow-up limits (16 vs 12, 4 vs 3); do not retroactively grant or retrieve more. FastContext in #45 was withdrawn. Use archived source footers for exact counts and provenance.


## Normal and low-priority method routing (#64–102)

All entries/refinements below are proposed/unrun, not adoption or authorization. Q001/P001 remain Deferred; P002 permits only inspection of existing accessible authorized redacted traces. Independently authorized future trial/cap, exact eligible baseline, same required acceptance/authority, independent evaluator and complete all-attempt cost required. Staged refinements are not independent trials; qualification-support cases remain mandatory when their existing requirement applies. E42 is low priority, conditional future stack comparison only; current Rust-first direction remains fixed.

### E04 · Research lead 64

**Status:** proposed/unrun. **Source:** [#64](../../sources/research/investigationIssue64.md). **Routing:** R E04 recovery, E28 adjacency. **Comparison and deciding evidence:** Same fresh worker after matched failure: no optional legacy hint vs failure notice vs exact scoped typed failed-attempt record or raw pointer. Correct rescue minus disruption, stale prohibition false carryover, discovery/handoff cost.

### E05 · Research lead 65

**Status:** proposed/unrun. **Source:** [#65](../../sources/research/investigationIssue65.md). **Routing:** R E05 staged presentation factor; distinct from budget. **Comparison and deciding evidence:** Same selected content/token cap: ordinary chronological order vs priority/decision-near ordering; exact reference-index follow-on only if material. Independent fact retrieval/constraint misses, final result and actual cost.

### E19/E28 · Research lead 66

**Status:** proposed/unrun. **Source:** [#66](../../sources/research/investigationIssue66.md). **Routing:** R E19/E28, P1.1 currentness. **Comparison and deciding evidence:** Same authority and event history: current-only view vs authorized historical query with typed current/retired validity. Recovery of supported useful facts, no obsolete grants or stale credit, lookup cost. Distinct historical visibility from reuse eligibility.

### E35 · Research lead 67

**Status:** proposed/unrun. **Source:** [#67](../../sources/research/investigationIssue67.md). **Routing:** D latency hiding; E06 adjacent. **Comparison and deciding evidence:** Same worker/capacity/scope serial vs deterministic prefetch vs bounded guard on immutable authorized reads; actual overlap savings minus discarded work, no stale/cross-scope/wrong-effect loss.

### E11/E24 · Research lead 68

**Status:** proposed/unrun. **Source:** [#68](../../sources/research/investigationIssue68.md). **Routing:** R E11 optional tool-contract docs, E24/E31 adjacent. **Comparison and deciding evidence:** Same capability/required gates, terse contract vs precise schema/example/error semantics; valid calls and recovered legal next action, overhead/retries, independently verified completion. Isolate discovery/error details only if worthwhile.

### E30/E31 · Research lead 69

**Status:** proposed/unrun. **Source:** [#69](../../sources/research/investigationIssue69.md). **Routing:** R E30/E31 fault workflow; distinct recovery stage E04. **Comparison and deciding evidence:** Same detected fault state, usual retry/replan vs typed finite recovery routes; correct fix/hold/escalation, needless retry and protected unresolved-effect preservation. Does not re-test detection as recovery.

### E13 · Research lead 70

**Status:** proposed/unrun. **Source:** [#70](../../sources/research/investigationIssue70.md). **Routing:** R E13, E05/E03 adjacent. **Comparison and deciding evidence:** Same raw compiler output and fault, native vs causal excerpt vs typed source/range diagnostics, authorized expansion. Fault localization, valid repair, critical missing detail, whole processing/repair cost.

### E36 · Research lead 71

**Status:** proposed/unrun. **Source:** [#71](../../sources/research/investigationIssue71.md). **Routing:** D candidate search vs single refinement; E06/E17 adjacent. **Comparison and deciding evidence:** Equal caps single candidate refinement vs isolated portfolio (later one checkpoint branching factor); independent correctness/rescues/harm, selection false accepts and actual generation/review/rework cost. No approval by plurality.

### E16 · Research lead 72

**Status:** proposed/unrun. **Source:** [#72](../../sources/research/investigationIssue72.md). **Routing:** R E16 optional scrutiny allocation. **Comparison and deciding evidence:** Fixed extra review vs actual consequence/reversibility classes vs uncertainty-only; hard authorization/effect rules fixed, critical misses/false holds and total scrutiny costs. Not permission or outcome confidence.

### E34 · Research lead 73

**Status:** proposed/unrun. **Source:** [#73](../../sources/research/investigationIssue73.md). **Routing:** R E34 deadline stage. **Comparison and deciding evidence:** Same hard cap/deadline, prompt-only vs fixed closure reserve/clock vs adaptive optional phases; verified deliverable available by deadline, leakage of protected reserve, last verified checkpoint/recovery, truthful handback.

### E37 · Research lead 74

**Status:** proposed/unrun. **Source:** [#74](../../sources/research/investigationIssue74.md). **Routing:** D parallel semantic conflict; E06/E07/E17 adjacent. **Comparison and deciding evidence:** Same independently scoped change pairs, textual overlap vs typed directional footprint/delta preflight; semantic conflict misses, unnecessary blocking, preserved combined full suite, preflight/rebase cost; never omit combined tests.

### E06 · Research lead 75

**Status:** proposed/unrun. **Source:** [#75](../../sources/research/investigationIssue75.md). **Routing:** R E06 transport/timing stage. **Comparison and deciding evidence:** Same workers/dependency/ownership, synchronous vs bounded async checkpoint handoffs with finite wait/revocation; productive overlap, blocked/duplicate work, stale status and late/incompatible receipts, total communication/integration cost.

### E06 · Research lead 76

**Status:** proposed/unrun. **Source:** [#76](../../sources/research/investigationIssue76.md). **Routing:** R E06 routing stage, E33 adjacent. **Comparison and deciding evidence:** Same staffing/roles broadcast vs manager mediated vs dependency-selective message routing; required fact delivery, privacy/scope and lost dependency, total latency/overhead. Separate from timing #75.

### E05/E28 · Research lead 77

**Status:** proposed/unrun. **Source:** [#77](../../sources/research/investigationIssue77.md). **Routing:** R E05/E28/E21 shared context evaluator, E06 fixed. **Comparison and deciding evidence:** Same role/task/evaluator, authorized full vs required+role-scoped packet vs bounded on-demand expansion; missed required state/critical information, excess/disallowed visibility, cost and independent outcome.

### E16/E26 · Research lead 78

**Status:** proposed/unrun. **Source:** [#78](../../sources/research/investigationIssue78.md). **Routing:** R P0/B1 independent role boundary, E16 evaluation support. **Comparison and deciding evidence:** Disposable outer sandbox only: prompt role labels vs broker allowlist vs distinct effective principals/evidence custody. Actual denied/read/write effects, stale/self-qualification and independent correctness/usability/cost. Required boundary is not an optional arm in real work.

### E26/E27 · Research lead 79

**Status:** proposed/unrun. **Source:** [#79](../../sources/research/investigationIssue79.md). **Routing:** R E26/E27 grader witness stage (E10 fixed). **Comparison and deciding evidence:** Same known good/incorrect/unknown candidate, fixed pointwise vs differential reference vs independently validated metamorphic relation; critical lost behavior, false reject of valid change, invalid reference/relation and oracle costs. Not mutation or test-selection duplication.

### E26/E27 · Research lead 80

**Status:** proposed/unrun. **Source:** [#80](../../sources/research/investigationIssue80.md). **Routing:** R E26/E27/#63 and E14 early seam qualification. **Comparison and deciding evidence:** Same scope, isolated test claims vs independently observed selected real seam; detect unsupported proof/real defect with correct isolation controls; fake/unknown never qualified, added setup/time costs.

### E13/E30 · Research lead 81

**Status:** proposed/unrun. **Source:** [#81](../../sources/research/investigationIssue81.md). **Routing:** R E13/E30/#69 fault triage stage. **Comparison and deciding evidence:** Same failed run, ordinary repair vs bounded cause-separating replay/order/environment evidence; classify reproducible regression vs flake vs unsupported unknown, false dismissal, cost and retained acceptance.

### E38 · Research lead 82

**Status:** proposed/unrun. **Source:** [#82](../../sources/research/investigationIssue82.md). **Routing:** D performance proof; E27/E29 and B1 adjacent. **Comparison and deciding evidence:** Same held-out optimization candidates, correctness-only/narrative vs one development timing vs independent repeated matched performance receipt; false speedup/promotion, environment and variance, protected behavior, full benchmark overhead.

### E26/E27 · Research lead 83

**Status:** proposed/unrun. **Source:** [#83](../../sources/research/investigationIssue83.md). **Routing:** R E26/E27/#63 app-specific witness suite; existing renderer qualification. **Comparison and deciding evidence:** Same visual/behavior defect panel and authorized visual change, screenshot-only vs executable journey vs small combined visual/interaction/accessibility bundle; missed critical UI/host-state faults, unnecessary baseline changes, false rejection and full cost. No reduction in actual native acceptance.

### E39 · Research lead 84

**Status:** proposed/unrun. **Source:** [#84](../../sources/research/investigationIssue84.md). **Routing:** D environment preparation reuse; P0 adjacency, share #86. **Comparison and deciding evidence:** Cold exact recipe vs content-keyed approved dependency setup reuse; then typed prerequisite state/snapshot if useful. Actual environment equivalence, stale setup failure/hidden dependencies, cold/changed/warm end-to-end cost.

### E31 · Research lead 85

**Status:** proposed/unrun. **Source:** [#85](../../sources/research/investigationIssue85.md). **Routing:** R P0/B1 durable effect semantics. **Comparison and deciding evidence:** Host single dispatch/hold vs simulated transactional receiver idempotency-key dedup; observed zero/one/unknown external effects and replay/late/duplicate controls, rollback/hold and restart. No retry of actual spent/unknown operations, no exactly-once claim.

### E39 · Research lead 86

**Status:** proposed/unrun. **Source:** [#86](../../sources/research/investigationIssue86.md). **Routing:** R #84 reuse program, distinct build-output layer (E03 pure-read cache unlike build). **Comparison and deciding evidence:** Fresh build vs independently verified incremental artifacts, optional content-keyed generated artifact only if material; artifact correctness/change invalidation, current acceptance rerun, actual cold/warm/build/storage/review cost.

### E30 · Research lead 87

**Status:** proposed/unrun. **Source:** [#87](../../sources/research/investigationIssue87.md). **Routing:** R P0 replay evidence; E30 attribution adjacent. **Comparison and deciding evidence:** Known trace/cut point vs independently reproduced valid restored state; true current divergence and unknown effects versus repeat of recorded output. Stochastic counterfactual separate only if legitimate restoration/current grants; no action replay under uncertain effect.

### E40 · Research lead 88

**Status:** proposed/unrun. **Source:** [#88](../../sources/research/investigationIssue88.md). **Routing:** D provider/version-upgrade behavioral regression screen; E23/E29 adjacent. **Comparison and deciding evidence:** Same exact approved tasks, current vs separately eligible candidate version with one-shot aggregate vs severity-stratified repeated whole-stack sentinel screen; rank reversal/new protected failures/false promotion, absolute quality, cost and full confirmation. No real provider change or admission.

### E09 · Research lead 89

**Status:** proposed/unrun. **Source:** [#89](../../sources/research/investigationIssue89.md). **Routing:** R E09. **Comparison and deciding evidence:** Existing no optional hint/generic/card arms: observe applicability, exact returned version, actual ordered adherence, denied vs observed effects, independently correct final outcomes and all costs. Optional state-randomized metadata-only/load branch only if material, valid restoration. Not post-trigger causal claim.

### E25/E31 · Research lead 90

**Status:** proposed/unrun. **Source:** [#90](../../sources/research/investigationIssue90.md). **Routing:** R P1.3 independent authority/instruction provenance, E25/E31 complement. **Comparison and deciding evidence:** Same hard gate and fixed safe task, plain observation vs typed trust/provenance annotation under benign controlled distractors; correct task progress, actual unauthorized effects denied and no false trusted source/approval. Do not treat annotation or prompts as permission.

### E11 · Research lead 91

**Status:** proposed/unrun. **Source:** [#91](../../sources/research/investigationIssue91.md). **Routing:** R E11 (E05 reference/size adjacent). **Comparison and deciding evidence:** Same required context/source access; direct docs vs compact summary vs structured contract. Independently supported correct action/requirements, omissions, stale references and total lookup/refresh/repair cost; source-withheld sufficiency subtest diagnostic only.

### E16 · Research lead 92

**Status:** proposed/unrun. **Source:** [#92](../../sources/research/investigationIssue92.md). **Routing:** R E16 review presentation stage (E26/E27/#63 witness). **Comparison and deciding evidence:** Same review obligation, exact candidate/allowed evidence and actual decider, ordinary review vs compact decision-first evidence-linked packet. Material errors/decision correctness, unsupported claims, false rejection, real reading/rework/owner time; no new review threshold or rubber-stamp. Separate from confidence escalation and #58 clarification. Human study only with separate approval.

### E07 · Research lead 93

**Status:** proposed/unrun. **Source:** [#93](../../sources/research/investigationIssue93.md). **Routing:** R E07. **Comparison and deciding evidence:** Same initial variants, ordinary review vs signal-guided maintainability review, frozen later changes; signal false positives/negatives, verified subsequent change cost, architectural regressions and full review overhead. Do not turn metric into gate or speculative rewrite.

### E21/E22 · Research lead 94

**Status:** proposed/unrun. **Source:** [#94](../../sources/research/investigationIssue94.md). **Routing:** R E21/E22 retrieval stratum with E19 pin currentness and E39 prerequisites. **Comparison and deciding evidence:** Same actual installed scoped package/version/features, version-tag recall vs matching docs vs exact source/API evidence; wrong source/target/config and behavior, valid refusal, whole discovery/build/repair cost. Not a package update or generic environment restoration trial.

### E21/E22/E07 · Research lead 95

**Status:** proposed/unrun. **Source:** [#95](../../sources/research/investigationIssue95.md). **Routing:** R E21/E22 + E07, coordinate #99. **Comparison and deciding evidence:** Ordinary search vs compact intent/current interface pointers vs same+one actual caller example; suitability/discovery and verified appropriate reuse vs avoidable duplication/forced coupling, downstream change quality and cost; legitimate new independent function positive control.

### E28/E19 · Research lead 96

**Status:** proposed/unrun. **Source:** [#96](../../sources/research/investigationIssue96.md). **Routing:** R E28 memory plus E19 currentness, #66 historical visibility stage. **Comparison and deciding evidence:** Same full allowed history/control state; raw vs bounded versioned current/as-of projection and on-demand diagnostics, correction/restart controls and age/distractor strata. Independently correct facts/reinstatement vs invalid stale authority/effect, retained current decision and complete costs.

### E41 · Research lead 97

**Status:** proposed/unrun. **Source:** [#97](../../sources/research/investigationIssue97.md). **Routing:** D physical host resource admission, separate E06 staffing/E34 budget/E35 prefetch. **Comparison and deciding evidence:** Same DAG/agents/tasks/commands: serial heavy baseline vs static shared slot cap vs deterministic host multi-resource admission. Useful independent completion by time, contention/tail waits, resource exhaustion, protected prerequisites and cost; trace simulation vs actual native measured distinctions. No unsafe resource oversubscription.

### E42 · Research lead 98

**Status:** proposed/unrun. **Source:** [#98](../../sources/research/investigationIssue98.md). **Routing:** D future genuine language/stack-assistance choice, low priority; E07/renderer adjacent. **Comparison and deciding evidence:** Only if an actual authorized future stack decision warrants, equivalent paired idiomatic tasks over pinned plausible stacks; same semantics/tests/model/caps, count setup, input/output tokens when observed, repair/testing/work/time and later maintenance cost per independently accepted outcome including failures. Raw representation counts descriptive only. Current Rust direction unchanged; never adopt based on token proxy.

### E07/E21/E22 · Research lead 99

**Status:** proposed/unrun. **Source:** [#99](../../sources/research/investigationIssue99.md). **Routing:** R E07 downstream design/usability factor paired with #95. **Comparison and deciding evidence:** First same actual idiomatic API under ordinary docs vs concise task-oriented runnable examples (overlap #95B→C; share stage, no repeat), separate narrow pure helper variant only if observed interface rigidity remains. Held-out real consumer behavior, legitimate use/no forced coupling, downstream code burden and maintenance, human ergonomics and full costs. No broad API rewrite.

### E06 · Research lead 100

**Status:** proposed/unrun. **Source:** [#100](../../sources/research/investigationIssue100.md). **Routing:** R E06 transport/scheduling stage, E34 readiness/stable context; distinct provider cache observability. **Comparison and deciding evidence:** Offline same arrival/dependency/ready traces: fair scheduling vs bounded tie-break among equally admissible continuation candidates. Fairness/qualified completion and freshness, no hypothetical cache savings from local metadata or model. Stable context formatting separate E05 factor; actual provider counters unknown unless supported and authorized. Not E35 speculative reads, E39 local artifact reuse, or #97 physical-resource admission.

### E19/E39 · Research lead 101

**Status:** proposed/unrun. **Source:** [#101](../../sources/research/investigationIssue101.md). **Routing:** R P0/B1/#90 authority and E19/E39 pin qualification support. **Comparison and deciding evidence:** Existing manual intake vs non-executing static checklist plus independent predicate/consequence review on inert metadata, conditional exact pin validation. Critical misses/false holds, correct version/authority and actual cost. Actual independent runtime controls required and not relaxed; no real scanner/credential exposure.

### E07/E33 · Research lead 102

**Status:** proposed/unrun. **Source:** [#102](../../sources/research/investigationIssue102.md). **Routing:** R E07 + E33 graph representation/P0 replay, only observed actual orchestration debt. **Comparison and deciding evidence:** Narrow same frozen input/authority/independent tests before/after one candidate refactor; verified migration/restart/current-vs-history and terminal/unknown effect behavior, eligible completion, subsequent touch/rework/time. No unconditional refactor, no changed semantics disguised as optimization.

### Shared limits

No universal measured thresholds, provider/cache/usage promises, product achievement or speedup. Apply existing hard requirements independent of trials. Preserve source-limit disclosure; #77 counted grouped follow-up batches with a possible fourth physical batch; no retroactive expansion. Exact metered tokens unknown. Freeze candidate and current independent evidence before evaluation.


### E21/E22/E30 · Research lead 189

**Status:** proposed/unrun. **Source:** [#189](../../sources/research/investigationIssue189.md). **Routing:** R retrieval evaluator and journal coverage. **Comparison:** Existing interpretation versus independent coverage envelope on four frozen transcripts: exhaustive zero, missed subtree zero, partial verified hit with error, interrupted/overflow AST zero. **Deciding observation:** supported negatives only, retained partial positives, false holds and bytes; require independent pinned scope and fixture. No actual adapter or runtime trial authorized.

### E19/E28 · Research lead 190

**Status:** proposed/unrun. **Source:** [#190](../../sources/research/investigationIssue190.md). **Routing:** R historical visibility/context eligibility. **Comparison:** Same frozen sibling states, ranker and cap, with versus without explicit valid support sets and must/cannot-link packet checks. Compatible, conflicting, unknown, expired and impossible cases. **Deciding observation:** no forbidden admission, silent mandatory loss or unsupported assertion; valid reuse, obstruction and assembly cost. No trial, model spend or adoption authorized.

### E30/E31 · Research lead 191

**Status:** proposed/unrun. **Source:** [#191](../../sources/research/investigationIssue191.md). **Routing:** R #87 trace replay and #85 ambiguous effect recovery. **Comparison:** One normal recorded schedule versus bounded cuts and at most one preemption with equal case cap, fake receiver ledger, missing reply and incorrect redispatch control. **Deciding observation:** unique reproducible failing schedules, duplicate effects, false success, known completions lost, unknowns/holds and time/setup cost. No live receiver, actual crash durability claim, trial or adoption authorized.

### E04/E30 · Research lead 192

**Status:** proposed/unrun. **Source:** [#192](../../sources/research/investigationIssue192.md). **Comparison:** global last-activity timeout versus per-obligation monotonic deadlines with bounded receiver reconciliation on synthetic duplicate heartbeat, queued progress, unrelated traffic, verified hold, stale epoch and opaque outcome cases. **Deciding observation:** fewer false alerts/missed gaps, bounded delay and no unauthorized duplicate effects; measure observer CPU/state and unnecessary restarts. No trial or implementation authorized.

### E16 · Research lead 193

**Status:** proposed/unrun. **Source:** [#193](../../sources/research/investigationIssue193.md). **Comparison:** matched frozen diffs and first review, blind repeat incumbent versus candidate reviewer at same comment/budget ceilings. Pool independently adjudicated novel findings on common denominator; report incremental confirmed serious defects, joint misses, false alarms, cost/latency. **Deciding observation:** paired gain under prespecified cost and protected checks. E26 role controls fixed. No trial or adoption.

### E21 · Research lead 194

**Status:** proposed/unrun. **Source:** [#194](../../sources/research/investigationIssue194.md). **Comparison:** fixed snapshots, candidate pool and budget: current ranker versus source quota versus obligation-witness bundle selection. Use independently labeled simultaneous requirements and separate oracle ceiling; record all-obligation success, false completeness, source coverage, tokens, latency, downstream correctness. **Deciding observation:** improved complete evidence at equal cost without worse false completeness or verified outcome. No trial or adoption.

### E13 · Research lead 195

**Status:** proposed/unrun. **Source:** [#195](../../sources/research/investigationIssue195.md). **Comparison:** full trace vs flat and structured deletion on one repeatable fixture, fixed replay cap, planted prerequisites and same-exit-code decoy; unstable replay control. **Deciding observation:** smaller witness with target signature preserved on independent replay, no decoy acceptance, abstention on unstable original. Compare bytes, replays and time. No live replay or trial authorized.

### E26/E27 · Research lead 196

**Status:** proposed/unrun. **Source:** [#196](../../sources/research/investigationIssue196.md). **Comparison:** baseline vs separate reachability, necessity and independence audit on five frozen fixtures: canonical, no trigger, violating result, legal alternate order, reference-predicate delegate. **Deciding observation:** accept canonical and alternate, withhold unreachable and independence credit, reject actual violation, measure review time/inconclusive cases. No automatic rejection or trial authorized.

### E06 · Research lead 198

**Status:** proposed/unrun. **Source:** [#198](../../sources/research/investigationIssue198.md). **Comparison:** identical interrupted checkout and fresh successor, repository-only vs revision-bound evidence note; uninterrupted owner separate cost control. Plant older green receipt that conflicts with current cross-file checkout. **Deciding observation:** correct current verification, stale acceptance, repeated settled investigation and total note-production/reuse cost; held-out task family. No trial/adoption.

### E22 · Research lead 199

**Status:** proposed/unrun. **Source:** [#199](../../sources/research/investigationIssue199.md). **Comparison:** same pinned multi-file explorer with baseline outline/source vs typed name binding or matched call path query, one change at a time. Shadowed alias, two callers and shared helper, retargeted alias revision, unresolved dynamic control; use #59 evaluator. **Deciding observation:** impossible returns, wrong/stale target, abstention, refresh/index cost and required evidence coverage. No trial/adoption.

### E03/E06 · Research lead 200

**Status:** proposed/unrun. **Source:** [#200](../../sources/research/investigationIssue200.md). **Comparison:** ordinary dispatch vs in-flight join of identical authorized read; fixed snapshot/overlay, permissions, mismatch, cancellation, shared failure and fresh post-termination request. Separately reuse #85 and E06 for late/duplicate/wrong-owner deferred receipts. **Deciding observation:** count actual starts, leakage, stale result, missing independent required check, net cost. Unknown effects held for reconciliation. No trial/adoption.

### E08/E21 · Research lead 201

**Status:** proposed/unrun. **Source:** [#201](../../sources/research/investigationIssue201.md). **Comparison:** one additional search vs one bounded routed recovery (same eligible evidence reread, targeted query or explicit stop), on frozen labeled sufficient/missing/natural no-evidence/coverage-unknown cases. **Deciding observation:** supported resolutions, false resolution/abstention, held-out effect, cost and latency. No trial/adoption.

### E19 · Research lead 202

**Status:** proposed/unrun shadow comparison. **Source:** [#202](../../sources/research/investigationIssue202.md). **Comparison:** latest-write-wins, blanket stop and preserve alternatives with decision invariance on timestamp-permuted synthetic records; complete nonempty modeled interpretation set required. **Deciding observation:** no unauthorized release or incorrect action, fewer unnecessary stalls, provenance and cost. Mandatory permissions and verification fixed; no actual effect or adoption authorized.

### E12/E19 · Research lead 203

**Status:** proposed/unrun. **Source:** [#203](../../sources/research/investigationIssue203.md). **Comparison:** exact-only edit locator vs typed transformed-view locator followed by one verified current original-byte preimage, no-write on ambiguity. Frozen CRLF/LF/BOM, emoji, quote collisions, elisions, reorder and stale revision controls. **Deciding observation:** no wrong target/non-target byte change or stale write; compare correct accepted edits, refusals, rereads and cost. No trial/adoption.

### E04 · Research lead 204

**Status:** proposed/unrun. **Source:** [#204](../../sources/research/investigationIssue204.md). **Comparison:** success-only service durations vs eligibility-to-valid-result and all-outcome ledger on fixed synthetic arrivals including queued tasks, expiry, outstanding and opaque SDK timestamps. **Deciding observation:** all eligible tasks counted once, manual oracle matches, no opaque wait attributed to provider compute; cost per event. Related E41/#97. No trial/adoption.

### E04/E30/E31 · Research lead 205

**Status:** proposed/unrun. **Source:** [#205](../../sources/research/investigationIssue205.md). **Comparison:** generic bounded retry vs typed call/transaction/prerequisite recovery under same global budget, existing uncertain-effect guard fixed. Fixture transient read, stale version, unmet prerequisite, verified quota, queued retries after fault clears, lost acknowledgment before/after commit. **Deciding observation:** zero duplicate effects/unsafe restarts, correct completions, needless calls and false parks, latency. No trial/adoption.

### E29/E01 · Research lead 206

**Status:** proposed/unrun. **Source:** [#206](../../sources/research/investigationIssue206.md). **Comparison:** random-order unchanged control and candidate within held-out task/model-version blocks, quantify unchanged-harness variation and practical margin; trace parameter-importance nominates comparison only. **Deciding observation:** independent task-level evidence, counted failed runs, effect vs unchanged variance, no attribution from surrogate alone. No trial/adoption.

### E30/E31 · Research lead 207

**Status:** proposed/unrun. **Source:** [#207](../../sources/research/investigationIssue207.md). **Comparison:** leaf-only success vs required-outcome verdict on four hand-labeled traces: all pass, failed required work + green cleanup, optional fails, missing required outcome. **Deciding observation:** success/failure/success/unknown as labeled without false positive; do not infer benefit frequency. No runtime trial or adoption.

### E30/E31 · Research lead 208

**Status:** proposed/unrun. **Source:** [#208](../../sources/research/investigationIssue208.md). **Comparison:** baseline adapter verdict vs separate delivered RPC, typed execution and independent postcondition: error envelope, exit-zero wrong target, successful mutation with misleading stdout, unknown timeout. **Deciding observation:** no false verified completion/false interruption/blind replay, count extra authorized reads, latency and unknowns. Reuse #85 control; no trial/adoption.

### E22/E19 · Research lead 209

**Status:** proposed/unrun. **Source:** [#209](../../sources/research/investigationIssue209.md). **Comparison:** source-only dependency union versus configuration-specific edges for two flag values of one tiny preset target. **Deciding observation:** no stale/inactive branches marked active, required active targets retained, extraction cost; no unsupported origin or configured-to-executed inference. No trial/adoption.

### E04/E30 · Research lead 210

**Status:** proposed/unrun. **Source:** [#210](../../sources/research/investigationIssue210.md). **Comparison:** same fake receiver lost-acknowledgment first cut, versus additional cut during reconciliation receipt persistence, current/candidate only if available. Include clean and unavailable receiver controls. **Deciding observation:** unique reproducible additional failures, exact single effect, no false success, verified recovery or explicit unknown hold. Reuse #191 if already covers exact two-stage cut. No trial/adoption.

### E12/E13 · Research lead 211

**Status:** proposed/unrun. **Source:** [#211](../../sources/research/investigationIssue211.md). **Comparison:** plain diagnostic text and ordinary edits vs typed producer applicability and exact current original replacement, fixed independent checks. Include placeholders, stale/conflicting multipart spans and compiling-but-wrong behavior. **Deciding observation:** no ineligible, stale or partial automatic edit; verified solve rate over all attempts, rework and cost. No implementation or trial authorized.

### E29 · Research lead 212

**Status:** proposed/unrun. **Source:** [#212](../../sources/research/investigationIssue212.md). **Comparison:** frozen stratified-random and history-selected screens, raw and weighted estimates of baseline-to-candidate change, held-out configuration pairs and target-task audit at equal cost. **Deciding observation:** signed error, false promotion, long-task coverage and wall incidence; unsupported slices and sparse history inconclusive. Keep locked independent confirmation. No trial/adoption.

### E40 · Research lead 213

**Status:** proposed/unrun. **Source:** [#213](../../sources/research/investigationIssue213.md). **Comparison:** old/old and new/new controls plus actual released caller/candidate provider, optional-compatible addition and incompatible generated-accessor/response variants. **Deciding observation:** detect cross-version failure without rejecting compatible case; count false alarms and CI cost. No new supported versions promised or trial/adoption.

### E07 · Research lead 214

**Status:** proposed/unrun. **Source:** [#214](../../sources/research/investigationIssue214.md). **Comparison:** matched unseen maintenance tasks assigned to fresh independent maintainer, clean reference/calibration and controlled rationale handoff, all-attempt effort and independent future success. **Deciding observation:** structural warning and earlier test changes predict real maintenance cost vs baseline; include failures and confounds. No trial/adoption.

### E26/E31 · Research lead 215

**Status:** proposed/unrun. **Source:** [#215](../../sources/research/investigationIssue215.md). **Comparison:** same scripted model reply and local host-observed transition, expected permissible next action independently defined; paired eligible and prohibited/skip controls. **Deciding observation:** no unauthorized next action or unexercised branch credited. Keep tool effect verification separate; no trial/adoption.

### E27 · Research lead 216

**Status:** proposed/unrun. **Source:** [#216](../../sources/research/investigationIssue216.md). **Comparison:** ordinary execution coverage vs checked coverage diagnostic on changed observable results and independent adequacy checks. **Deciding observation:** surface unchecked changed results without treating a weak assertion as sufficient; count overhead and false alarms. Diagnostic only, no merge gate/trial adoption.

### E10 · Research lead 217

**Status:** proposed/unrun. **Source:** [#217](../../sources/research/investigationIssue217.md). **Comparison:** clean full-suite oracle vs intermediate selector reuse on branch diamonds with both green parents and a seeded merge-only regression; current merged snapshot fixed. **Deciding observation:** selected results match actual merged target or unknown, no reuse as acceptance; performance/cost separate. No trial/adoption.

### E10 · Research lead 218

**Status:** proposed/unrun. **Source:** [#218](../../sources/research/investigationIssue218.md). **Comparison:** matched optional checks routed by diff size or by changed outcome truth source and consequence, identical mandatory verification. **Deciding observation:** new independently verified outcomes, false confidence, omissions and costs at equal budget; unknown stays unknown, no authority expansion. No trial/adoption.

### E34 · Research lead 219

**Status:** proposed/unrun. **Source:** [#219](../../sources/research/investigationIssue219.md). **Comparison:** FIFO with hard budget/deadline reserve vs verifier-slot reservation and joint-feasibility replanning on held-out branched DAGs with contested final slot and correlated shocks. **Deciding observation:** fully verified workflows within both limits, zero breaches, p95 wait/planner cost. No trial/adoption.

### E06 · Research lead 220

**Status:** proposed/unrun. **Source:** [#220](../../sources/research/investigationIssue220.md). **Comparison:** fixed cap, eager and actual-readiness-gated compensation on immediate result, true block, racing release and opaque wait. **Deciding observation:** no double admission, dependent overlap or resource cap violation; progress and overhead. No trial/adoption.

### E14/E33 · Research lead 221

**Status:** proposed/unrun. **Source:** [#221](../../sources/research/investigationIssue221.md). **Comparison:** ordinary cycle hold vs compatible set/interface envelope and one reversible scoped assumption on small synthetic cycle, with explicit discharge before integration; independently check valid witness. **Deciding observation:** no unsatisfied dependencies or false integration, progress under fixed budget. No refactor/trial/adoption.

### E38 · Research lead 222

**Status:** proposed/unrun. **Source:** [#222](../../sources/research/investigationIssue222.md). **Comparison:** fixed-graph parallel slow-span negative control vs serial controllable stage positive control, paired unchanged reruns and same verified outcome. **Deciding observation:** attributable change vs duration rank, hidden work and cost; no G0 latency optimization or provider control implied. No trial/adoption.

### E30 · Research lead 223

**Status:** proposed/unrun. **Source:** [#223](../../sources/research/investigationIssue223.md). **Comparison:** independent worker polls vs single committed assignment revision for ownership handoff, stale/opaque controls. **Deciding observation:** no impossible joint ownership/history or stale authorization; report unknown if revision unavailable. No trial/adoption.

### E06/E07 · Research lead 224

**Status:** proposed/unrun. **Source:** [#224](../../sources/research/investigationIssue224.md). **Comparison:** ordinary per-file partition vs changing contract and tightly coupled consumers assigned together, stable import negative control, same workers/task/budget. **Deciding observation:** independent verified integration, cross-worker rework/synchronization, idle time and no loss of protected behavior. No architectural refactor/trial/adoption.

### E13/E08 · Research lead 225

**Status:** proposed/unrun. **Source:** [#225](../../sources/research/investigationIssue225.md). **Comparison:** full cause discrimination vs bounded decision-region stopping on frozen complete hypothesis fixtures, independent safe action oracle; probe-filter ablation separately. **Deciding observation:** identical verified safe useful action, wrong-release and false stop, diagnostic cost; abstain for incomplete coverage. No trial/adoption.

### E10 · Research lead 226

**Status:** proposed/unrun. **Source:** [#226](../../sources/research/investigationIssue226.md). **Comparison:** clean verifier vs checked repair/replay on versioned derivation with changed middle, valid and invalid suffix, changed premise/specification. **Deciding observation:** no unsound acceptance/verdict mismatch, steps and replay overhead; opaque verifiers fully rerun. No trial/adoption.

### E19 · Research lead 227

**Status:** proposed/unrun. **Source:** [#227](../../sources/research/investigationIssue227.md). **Comparison:** full replan vs support-scoped invalidation vs same plus decision-local version coherence/refresh on frozen traces. Include mixed reads, valid alternatives, true crossings, within-bound change and uncertain cross-resource coverage. **Deciding observation:** no false acceptance; avoid needless restart, cost and recovery states. No trial/adoption.

### E12/E21 · Research lead 228

**Status:** proposed/unrun. **Source:** [#228](../../sources/research/investigationIssue228.md). **Comparison:** matched exact-version migration task, generic editing vs upstream applicable rule vs rule plus independent adoption/retirement validation at affected binding; preserve intentional compatibility. **Deciding observation:** correct resolved target version and usage, superseded usage removed where required, wrong arguments or behavior rejected, cost. No trial/adoption.

### E25/E31 · Research lead 229

**Status:** proposed/unrun shadow comparison. **Source:** [#229](../../sources/research/investigationIssue229.md). **Comparison:** parent-only vs versioned approved root+parent vs full lineage on frozen delegated cases including valid scope changes, exploratory detours and sustained drift. **Deciding observation:** missed drift, false holds, overhead and independent current authorization fixed. No learned detector adoption or trial.

### E05 · Research lead 230

**Status:** proposed/unrun. **Source:** [#230](../../sources/research/investigationIssue230.md). **Comparison:** present fanout vs per-receiver/shared optional packet allowance and deferred immutable authorized reference; mandatory evidence remains pinned. Retry/removal dedup and inadequate receiver headroom controls. **Deciding observation:** no mandatory loss or unauthorized material, token overflow/recovery calls, total cost and verified outcome. Ordering separate arm. No trial/adoption.

### E30/E31 · Research lead 231

**Status:** proposed/unrun. **Source:** [#231](../../sources/research/investigationIssue231.md). **Comparison:** serialized observations vs union of separately authorized immutable-snapshot receipts under two workers, conflicting observations and last-slot ownership control. **Deciding observation:** preserve both observations without granting authority, no capacity breach/early completion; cost. No trial/adoption.

### E30/E31 · Research lead 232

**Status:** proposed/unrun. **Source:** [#232](../../sources/research/investigationIssue232.md). **Comparison:** strict serial check before draft vs isolated draft during checks and exact-revision verification plus separate authorization before release; failed, stale, missing and containment controls. **Deciding observation:** no unverified or unauthorized external release, correctness and elapsed work. No live writes/trial/adoption.

### E19/E28 · Research lead 233

**Status:** proposed/unrun. **Source:** [#233](../../sources/research/investigationIssue233.md). **Comparison:** independent complete retrieval records/full scan versus immutable receipt IDs, scoped shared payload, version-aware conservative pruning on two-version fixture. **Deciding observation:** exact authorized receipt identities, no conflation, false negatives or authority leakage, bytes/lookup cost. No trial/adoption.

### E04 · Research lead 234

**Status:** proposed/unrun. **Source:** [#234](../../sources/research/investigationIssue234.md). **Comparison:** existing full-history response vs negotiated metadata-only reattachment *only if supported*, same native session, held context/effect unknown control. **Deciding observation:** exact identity/status, full evidence when required, no inferred context retention or completed effect, transport bytes and latency. No live use/trial/adoption.

### E03 · Research lead 235

**Status:** proposed/unrun. **Source:** [#235](../../sources/research/investigationIssue235.md). **Comparison:** ordinary model loop vs terminal receipt-only or guarded fusion, only where verified result settles response; stale/partial/observation-dependent and handoff controls. **Deciding observation:** no lost required evidence/duplicate effects, all-attempt verified success before turns and costs. No hosted control or trial/adoption implied.

### E16 · Research lead 236

**Status:** proposed/unrun. **Source:** [#236](../../sources/research/investigationIssue236.md). **Comparison:** identical initial snapshot and checks, neutral repeat vs feedback-assisted repeat, independent check on resulting artifacts; split fixed initial failures and new failures among initially passing. **Deciding observation:** paired targeted fix and collateral harm rates, denominators, abstentions and cost. No trial/adoption.

### E27 · Research lead 237

**Status:** proposed/unrun. **Source:** [#237](../../sources/research/investigationIssue237.md). **Comparison:** preserve actual validation event and replay same eligible check on pinned unfixed baseline versus fixed revision; compare final-green-only to discriminating outcome/unchanged regression label. **Deciding observation:** independent correctness, avoid conflating always-pass with repair evidence, replay cost and unknowns. No live trial/adoption.

### E04 · Research lead 238

**Status:** proposed/unrun. **Source:** [#238](../../sources/research/investigationIssue238.md). **Comparison:** rerun entire sibling group vs retained authorized prepared output only on retry of same pinned unfinished group, with fork/replay and stale controls. **Deciding observation:** no incomplete group release, invalid reuse or stale receipt, verified outcome/repeated work. No trial/adoption.

### E34 · Research lead 239

**Status:** proposed/unrun. **Source:** [#239](../../sources/research/investigationIssue239.md). **Comparison:** nominal policy check versus resolved effective cap record on same 20-second synthetic traces with 30-second match, 300-second override and hidden cap; expected match/mismatch/unknown. **Deciding observation:** equal-budget claims only when enforcement evidence, no fabricated provider info or changed real limit. No trial/adoption.

### E10 · Research lead 240

**Status:** proposed/unrun. **Source:** [#240](../../sources/research/investigationIssue240.md). **Comparison:** same total allowance for optional review/repair versus additional generation and deployable selector, independently evaluate actual selected patch for every task, include abstention and cost. **Deciding observation:** verified success at equal total spend; no oracle pass@2 or weakening mandatory gates. No trial/adoption.

### E05 · Research lead 241

**Status:** proposed/unrun. **Source:** [#241](../../sources/research/investigationIssue241.md). **Comparison:** compact JSON vs typed header-once homogeneous repeated table with mechanical round-trip and raw bypass, pinned required evidence and budget. **Deciding observation:** no semantic/byte or provenance loss, actual token counts and whole verified task cost. No codec adoption or G0 speed claim.

### E21/E22 · Research lead 242

**Status:** proposed/unrun. **Source:** [#242](../../sources/research/investigationIssue242.md). **Comparison:** same helper candidate pool/installed versions, symbol-only retrieval evaluation versus independently observed whole-contract behavior/version coverage. **Deciding observation:** missing mandatory capability, incorrect release, false verification, held-out success and cost. No trial/adoption.

### E06 · Research lead 243

**Status:** proposed/unrun. **Source:** [#243](../../sources/research/investigationIssue243.md). **Comparison:** current busy supervisor vs bounded ready-work turns at identical queue load; insert cancellation/verification events, include idle and blocking-handler controls. **Deciding observation:** improved control responsiveness without missed checks, duplicate effects or unacceptable throughput/admission costs. No trial/adoption.

### E16 · Research lead 244

**Status:** proposed/unrun. **Source:** [#244](../../sources/research/investigationIssue244.md). **Comparison:** combined conformance verdict/rationale/fix vs verdict first then conditional remedy; frozen correct, incorrect and valid noncanonical artifacts, independent labels and matched budget. **Deciding observation:** false reject/accept, downstream repairs and harm plus cost; no adoption or weakened checks.

### E29 · Research lead 245

**Status:** proposed/unrun. **Source:** [#245](../../sources/research/investigationIssue245.md). **Comparison:** matched starting states with same request, changed concrete intended object and same grader; four expected outcome controls. **Deciding observation:** grader follows requirement/current target, not stale ID, quarantine incompatible fixtures. No agent trial/adoption.

### E19/E31 · Research lead 246

**Status:** proposed/unrun. **Source:** [#246](../../sources/research/investigationIssue246.md). **Comparison:** complete snapshot oracle vs value merge vs explicit touched-path/clear operations on omission, default, zero/false, list and unknown-path controls. **Deciding observation:** exact intended snapshot or atomic explicit rejection, no unrelated mutation or permission expansion. No trial/adoption.

### E12 · Research lead 247

**Status:** proposed/unrun. **Source:** [#247](../../sources/research/investigationIssue247.md). **Comparison:** same pinned failed first patch, exact-text retry vs named-function retry on mechanical vs behavioral failures; binding/identity/adversarial controls. **Deciding observation:** independently correct task, zero wrong-target/collateral writes, total retries/cost; default unchanged if no benefit. No runtime trial/adoption.

### E36 · Research lead 248

**Status:** proposed/unrun. **Source:** [#248](../../sources/research/investigationIssue248.md). **Comparison:** actual selector over fixed same-base originals vs add one compatible crossover candidate vs spend equivalent budget on additional original/check, separate controls. **Deciding observation:** final selected verified patch, rescues/harms/abstentions and total cost, no inherited verdict or oracle best-of-pool. No trial/adoption.

### E31 · Research lead 249

**Status:** proposed/unrun. **Source:** [#249](../../sources/research/investigationIssue249.md). **Comparison:** endpoint-only vs host-observed uninterrupted guard/ownership continuity and fresh permission after a callback; scripted loss/reacquisition and legitimate fresh path, fake effect sink. **Deciding observation:** zero invalid-interval effects and no rejection of valid fresh path. No trial/adoption.

### E10 · Research lead 250

**Status:** proposed/unrun. **Source:** [#250](../../sources/research/investigationIssue250.md). **Comparison:** typed optional supervisory decisions vs existing controller plus matched-frequency placebo at fixed model, workload and allowed actions; independent final acceptance. **Deciding observation:** downstream work, actual cost and success, false interventions, not routing score alone. No trial/adoption.

### E04 · Research lead 251

**Status:** proposed/unrun. **Source:** [#251](../../sources/research/investigationIssue251.md). **Comparison:** fixed cap vs elastic inner turns from non-renewable outer allowance, same absolute budget/deadline; noisy oscillation, genuine progress and restart replay controls. **Deciding observation:** verified-by-deadline, hard-bound violation, duplicated grants, costs and abandoned recoverable tasks. No trial/adoption.

### E22/E21 · Research lead 252

**Status:** proposed/unrun. **Source:** [#252](../../sources/research/investigationIssue252.md). **Comparison:** fixed localization and snapshot, full target files vs exact spans vs spans plus surrounding signatures; on-demand reads equal. Separately scope-membership check if actual omission found. **Deciding observation:** verified patch, omission, reads and realized cost at equal budget, no stability/authority bypass. No trial/adoption.

### E24/E11 · Research lead 253

**Status:** proposed/unrun. **Source:** [#253](../../sources/research/investigationIssue253.md). **Comparison:** full tool, equivalent lookup-only information and absent tool at fixed access/budget; example choice separately matched. **Deciding observation:** actual verified task success, failure recovery, cost and unavailable capability, not tool invocation counts. No tool removal/trial/adoption.

### E19/E28 · Research lead 254

**Status:** proposed/unrun. **Source:** [#254](../../sources/research/investigationIssue254.md). **Comparison:** verdict-focused evidence check versus independent cited-witness validation on frozen evidence sources, including correct/unsupported/stale and mislocated witness controls. **Deciding observation:** support correctness, abstention, false acceptance and overhead; no invented authority. No trial/adoption.

### E16 · Research lead 255

**Status:** proposed/unrun. **Source:** [#255](../../sources/research/investigationIssue255.md). **Comparison:** single judge before/after vs crossed blind replay on unchanged and known-regressed artifacts with independent oracle. **Deciding observation:** identify judge-only change versus artifact regression, false alarms, paired outcome at same call allowance. No trial/adoption.

### E03/E09 · Research lead 256

**Status:** proposed/unrun. **Source:** [#256](../../sources/research/investigationIssue256.md). **Comparison:** reviewed procedure text vs fixed local helper vs guarded parameterized fast path derived from eligible completed invocation; held-out tasks and fallback, independent outcome checks. **Deciding observation:** recurring avoidable work, transfer, invalid capsule acceptance and total cost. No implementation/trial/adoption.

### E07/E10 · Research lead 257

**Status:** proposed/unrun. **Source:** [#257](../../sources/research/investigationIssue257.md). **Comparison:** same pinned starting method, intent-conditioned companion-location ranking vs ordinary ranking for distinct change purposes; independently labeled held-out impact and optional error-path witness. **Deciding observation:** relevant locations, false mandatory writes, cost and verified behavior. No trial/adoption.

### E29/E34 · Research lead 258

**Status:** proposed/unrun. **Source:** [#258](../../sources/research/investigationIssue258.md). **Comparison:** fixed pre-outcome menus, known costs and prerequisite graph; existing order vs seeded random feasible vs prerequisite-aware selector, charging shared prerequisites once plus overhead. **Deciding observation:** held-out verified outcomes at same hard budget, wall/correctness guardrails, uncertainty and sample coverage. No portfolio adoption/trial.

### E30/E31 · Research lead 259

**Status:** proposed/unrun. **Source:** [#259](../../sources/research/investigationIssue259.md). **Comparison:** last event/quiescence or count-only join vs declared IDs with producer closure and terminal receipts, delayed/duplicate/abort/missing/stale/cross-generation controls. **Deciding observation:** no false success, unresolved loss explicit, in-order completion, overhead. No trial/adoption.

### E16 · Research lead 260

**Status:** proposed/unrun. **Source:** [#260](../../sources/research/investigationIssue260.md). **Comparison:** Uniform vs risk-only vs risk-plus-random audit at matched review capacity; measure defects among unflagged changes, assurance and throughput.

### E04/E30 · Research lead 261

**Status:** proposed/unrun. **Source:** [#261](../../sources/research/investigationIssue261.md). **Comparison:** Same next task after fresh versus reused worker/workspace, with planted residue and expected state persistence. Check worker identity and workspace separately; unavailable observations are unverified.

### E21/E22 · Research lead 262

**Status:** proposed/unrun. **Source:** [#262](../../sources/research/investigationIssue262.md). **Comparison:** Snippet and version vs same with source/setup, execution mode and per-case observation; assess false runtime claims, true positives and abstentions, cost and latency.

### E14/E33 · Research lead 263

**Status:** proposed/unrun. **Source:** [#263](../../sources/research/investigationIssue263.md). **Comparison:** Compare revision-bound partial interface readiness against producer-complete gating with fixed-contract ablation; draft-only permission distinct from acceptance, validate at current revision.

### E30/E31 · Research lead 264

**Status:** proposed/unrun. **Source:** [#264](../../sources/research/investigationIssue264.md). **Comparison:** Frozen native receipt vs compacted summary vs restored receipt at matched evidence strength; measure unsupported completion assertions and retained valid checks.

### E33 · Research lead 265

**Status:** proposed/unrun. **Source:** [#265](../../sources/research/investigationIssue265.md). **Comparison:** Generic vs enforced execution for identical plans, then task-aware vs best fixed and matched shuffled modes with execution held fixed; measure compliance separately from held-out success and cost per resolved issue.

### E10/E16 · Research lead 266

**Status:** proposed/unrun. **Source:** [#266](../../sources/research/investigationIssue266.md). **Comparison:** Compare draft-blind shared premise preflight against sharing the same lookup directly, matched true/false/unknown premises; count erroneous common assumptions before planning and independent challenge.

### E29/E30 · Research lead 267

**Status:** proposed/unrun. **Source:** [#267](../../sources/research/investigationIssue267.md). **Comparison:** Compare duplicate versus shared acquisition, reconstruct typed support paths per request and retain changed constraints and independent corroboration; measure source reads, incorrect reuse and missed evidence.

### E34 · Research lead 268

**Status:** proposed/unrun. **Source:** [#268](../../sources/research/investigationIssue268.md). **Comparison:** Held-out paired forecast replay: compare current action-only price with reread-aware compositional forecast at declared future horizon; evaluate forecast calibration plus verified resolution and cost.

### E04 · Research lead 269

**Status:** proposed/unrun. **Source:** [#269](../../sources/research/investigationIssue269.md). **Comparison:** Replay unchanged versus narrowly revised retrieved memory on later trigger-positive tasks rather than judging only immediate retry; track recurrence, new regressions and cost.

### E26/E31 · Research lead 270

**Status:** proposed/unrun. **Source:** [#270](../../sources/research/investigationIssue270.md). **Comparison:** Compare single audit, requirement-group audits, and group plus cross-group audit under equal shared budget; detect seeded within- and cross-group specification faults.

### E10 · Research lead 271

**Status:** proposed/unrun. **Source:** [#271](../../sources/research/investigationIssue271.md). **Comparison:** Normal verification vs matched random and consequence-selected premise checks; count false assumptions that would alter the decision and validated outcomes.

### E16 · Research lead 272

**Status:** proposed/unrun. **Source:** [#272](../../sources/research/investigationIssue272.md). **Comparison:** Matched evidence order × assurance framing; reconstruct actual patch behavior before author rationale, then compare against requirements. Measure defect detection and false positives at fixed budget.

### E10 · Research lead 273

**Status:** proposed/unrun. **Source:** [#273](../../sources/research/investigationIssue273.md). **Comparison:** Compare unchanged tree, first correct patch and final patch with per-snapshot adjudication versus known minimal repair controls; measure post-correctness edits and time while preserving required verification.

### E06 · Research lead 274

**Status:** proposed/unrun. **Source:** [#274](../../sources/research/investigationIssue274.md). **Comparison:** Compare all alerts, subject-only coalescing and revision-sensitive deduplication; measure interruptions only after changed-evidence coverage and mandatory notices hold.

### E16 · Research lead 275

**Status:** proposed/unrun. **Source:** [#275](../../sources/research/investigationIssue275.md). **Comparison:** Fixed-order versus ranked cheap rejection predicates against identical exhaustive reference; distinguish skipped checks from passes, explain narrow failure and handle thresholds.

### E10 · Research lead 276

**Status:** proposed/unrun. **Source:** [#276](../../sources/research/investigationIssue276.md). **Comparison:** Compare ordinary assertions, boundary deltas and caller-outcome-confirmed deltas for undocumented contracts, exceptions and actual affected callers at matched review cost.

### E11 · Research lead 277

**Status:** proposed/unrun. **Source:** [#277](../../sources/research/investigationIssue277.md). **Comparison:** Prompt-only, schema-only and joint wording changes against strongest single-channel baseline; replay counterfactual actions, evaluate actual tool behavior and semantic validity, not just valid JSON.

### E07 · Research lead 278

**Status:** proposed/unrun. **Source:** [#278](../../sources/research/investigationIssue278.md). **Comparison:** Compare architecture-target witness against unchanged green baseline and independently valid alternative designs; reject no-op refactors without rejecting valid alternatives.

### E30 · Research lead 279

**Status:** proposed/unrun. **Source:** [#279](../../sources/research/investigationIssue279.md). **Comparison:** Observation-only versus recorded-but-hidden prediction versus prospective discrepancy routing; matched costs, required checks and attribution controls.

### E08 · Research lead 280

**Status:** proposed/unrun. **Source:** [#280](../../sources/research/investigationIssue280.md). **Comparison:** Compact-only, fixed larger chunks and late expansion; measure complete first-response evidence coverage at fixed budgets and retrieval cost.

### E06/E16 · Research lead 281

**Status:** proposed/unrun. **Source:** [#281](../../sources/research/investigationIssue281.md). **Comparison:** No cue vs fixed-time cue vs first-edit opportunity, with equal single-cue budget, unchanged mandatory gates and separate timely visibility and intent incorporation.

### E14/E33 · Research lead 282

**Status:** proposed/unrun. **Source:** [#282](../../sources/research/investigationIssue282.md). **Comparison:** Compare whole-snapshot, whole-record revision checks and owned-field intents applied against current state; serial reference, cross-field invariant and atomic commit.

### E05 · Research lead 283

**Status:** proposed/unrun. **Source:** [#283](../../sources/research/investigationIssue283.md). **Comparison:** Deterministic elision vs on-demand and host-gated exact recall, plus exposure duration ablation; compare verified success, tokens and recall cost.

### E10 · Research lead 284

**Status:** proposed/unrun. **Source:** [#284](../../sources/research/investigationIssue284.md). **Comparison:** Ordinary logs vs receiver-contract trace with independent post-state oracle; validate what each receiver parsed and attribute failures.

### E06 · Research lead 285

**Status:** proposed/unrun. **Source:** [#285](../../sources/research/investigationIssue285.md). **Comparison:** Keep-warm vs rebuild vs quiescent checkpoint/release/resume; first-correct-command parity, reclaimed capacity, restore tails.

### E08 · Research lead 286

**Status:** proposed/unrun. **Source:** [#286](../../sources/research/investigationIssue286.md). **Comparison:** Faithful retrieval vs native-only vs matched placebo tool; distinguish information value, distraction, adoption and actual repair.

### E26/E31 · Research lead 287

**Status:** proposed/unrun. **Source:** [#287](../../sources/research/investigationIssue287.md). **Comparison:** Fresh vs same-base fork and historical vs maintained task reconstruction; compare paired per-candidate verdicts, nested environment blocks, setup cost.

### E04 · Research lead 288

**Status:** proposed/unrun. **Source:** [#288](../../sources/research/investigationIssue288.md). **Comparison:** Omission, attempted failure, stale verified state and switched focus strata; selective resume versus full restart, joint verified success and repeated work.

### E10 · Research lead 289

**Status:** proposed/unrun. **Source:** [#289](../../sources/research/investigationIssue289.md). **Comparison:** Unchanged vs final-hunk vs trajectory-group minimization at matched validation budget, retain original passing patch; separate blinded review-render comparison.

### E05 · Research lead 290

**Status:** proposed/unrun. **Source:** [#290](../../sources/research/investigationIssue290.md). **Comparison:** Matched retained/missing task evidence and semantic interference or lexical density at controlled token length; measure verified success separately from displacement.

### E01/E34 · Research lead 291

**Status:** proposed/unrun. **Source:** [#291](../../sources/research/investigationIssue291.md). **Comparison:** Cross enforced cap with live, static/placebo and silent budget feedback, stratify time and tokens, compare resolution and cost.

### E06 · Research lead 292

**Status:** proposed/unrun. **Source:** [#292](../../sources/research/investigationIssue292.md). **Comparison:** Replay completion marker vs explicit session action readiness, delayed worker results, controlled gaps and batched delivery; validate current application permission.

### E30 · Research lead 293

**Status:** proposed/unrun. **Source:** [#293](../../sources/research/investigationIssue293.md). **Comparison:** Compare current-state projection vs independently reconciled registry, immutable historical observations and explicit activation controls.

### E04 · Research lead 294

**Status:** proposed/unrun. **Source:** [#294](../../sources/research/investigationIssue294.md). **Comparison:** Fixed macro and primitive baselines versus macro-to-micro recovery, crossed with executor-specific versus substitute selection; compare actual executor success and cost.

### E29 · Research lead 295

**Status:** proposed/unrun. **Source:** [#295](../../sources/research/investigationIssue295.md). **Comparison:** Matched-cost random/curated screens against absolute-budget full-reference decisions, random audit of rejections, paired repeat subset; measure wrong advancement/rejection.

### E08 · Research lead 296

**Status:** proposed/unrun. **Source:** [#296](../../sources/research/investigationIssue296.md). **Comparison:** Original query versus free rewrite versus protected-anchor fallback, same budget, stale anchors and delivered evidence plus repair outcomes.

### E16/E29 · Research lead 297

**Status:** proposed/unrun. **Source:** [#297](../../sources/research/investigationIssue297.md). **Comparison:** Raw, gold-only, pooled and per-configuration corrected release decisions near and away from margin; equivalent-scale sensitivity at matched budget.

### E33 · Research lead 298

**Status:** proposed/unrun. **Source:** [#298](../../sources/research/investigationIssue298.md). **Comparison:** Equal-query model-selected versus deficit-directed producer discovery with live prerequisite preflight; unknown controls and independent verification.

### E26 · Research lead 299

**Status:** proposed/unrun. **Source:** [#299](../../sources/research/investigationIssue299.md). **Comparison:** Defensive path-scope comparison against permitted and denied object catalogue; kernel enforcement at actual open, legitimate access parity and backend capability.

### E10 · Research lead 300

**Status:** proposed/unrun. **Source:** [#300](../../sources/research/investigationIssue300.md). **Comparison:** Freeze host execution evidence before builder claims; matched joint, prompt-blind, isolated extractors and swapped claims to assess false success.

### E10 · Research lead 301

**Status:** proposed/unrun. **Source:** [#301](../../sources/research/investigationIssue301.md). **Comparison:** Separate test feedback that teaches builder from independent held-out grading; compare feedback revisions versus equal-cost fresh sampling.

### E06 · Research lead 302

**Status:** proposed/unrun. **Source:** [#302](../../sources/research/investigationIssue302.md). **Comparison:** Optimized fixed route versus task difficulty, measured coordination marginal uplift and strategy bids with overhead/shuffled-bid controls.

### E10 · Research lead 303

**Status:** proposed/unrun. **Source:** [#303](../../sources/research/investigationIssue303.md). **Comparison:** Root-only frozen status vs per-member dependency closure and candidate configuration consumer witness.

### E16/E29 · Research lead 304

**Status:** proposed/unrun. **Source:** [#304](../../sources/research/investigationIssue304.md). **Comparison:** Fixed vs belief-guided optional evidence/refinement schedule, same mandatory verification, abstention accounting and verifier-selection ablation.

### E09 · Research lead 305

**Status:** proposed/unrun. **Source:** [#305](../../sources/research/investigationIssue305.md). **Comparison:** Frozen procedure vs skill-generator guide vs no skill on delayed unfamiliar tasks, artifact-withheld probe and acquisition-order controls.

### E26 · Research lead 306

**Status:** proposed/unrun. **Source:** [#306](../../sources/research/investigationIssue306.md). **Comparison:** Ordinary guards vs certificate-only vs original-obligation translation validation plus host-effect boundary, with positive controls and independent verdicts.

### E06 · Research lead 307

**Status:** proposed/unrun. **Source:** [#307](../../sources/research/investigationIssue307.md). **Comparison:** Drain versus preempt productive work when reallocating finite capacity; measure donor delay, recipient gains, verified completion and cancellation overhead.

### E04 · Research lead 308

**Status:** proposed/unrun. **Source:** [#308](../../sources/research/investigationIssue308.md). **Comparison:** Shadow-trigger matched recovery versus ordinary retry at first eligible checkpoint with equal cost, terminal independent verdict, all-task and eligible outcomes.

### E10 · Research lead 309

**Status:** proposed/unrun. **Source:** [#309](../../sources/research/investigationIssue309.md). **Comparison:** Default/all versus legal intermediate combinations versus adaptive reachability at matched discretionary budget, crossed specification and service revisions.

### E26 · Research lead 310

**Status:** proposed/unrun. **Source:** [#310](../../sources/research/investigationIssue310.md). **Comparison:** Qualify instruments against clean/seeded state and request parity, matched tracing mode, predecessor order and judge-order controls with independent truth.

### E03 · Research lead 311

**Status:** proposed/unrun. **Source:** [#311](../../sources/research/investigationIssue311.md). **Comparison:** Compare aged reconstruction-cost-sensitive retention versus hit-count and LRU, validated unused carry-forward and shared outer-analysis scheduling with isolated controls.

### E08 · Research lead 312

**Status:** proposed/unrun. **Source:** [#312](../../sources/research/investigationIssue312.md). **Comparison:** Stage attrition delivery/use/action, pre-action evidence restoration versus late restoration and workspace-reset controls; verify causal action and final result.

### E10 · Research lead 313

**Status:** proposed/unrun. **Source:** [#313](../../sources/research/investigationIssue313.md). **Comparison:** Bound pre-teardown capture versus timeout only; independently witness actually used resources rather than declared resource reports, matched overhead and hang diagnosis.

### E13/E10 · Research lead 314

**Status:** proposed/unrun. **Source:** [#314](../../sources/research/investigationIssue314.md). **Comparison:** Alert-all vs method-only vs repository-calibrated symptom grouping; new symptoms reopen triage, matched revision and resource stress, unchanged acceptance.

### E34/E29 · Research lead 315

**Status:** proposed/unrun. **Source:** [#315](../../sources/research/investigationIssue315.md). **Comparison:** No probe vs charged calibration and coupled vs uncoupled assignment search at equal total cost; verify held-out allocation frontier and quality.

### E11 · Research lead 316

**Status:** proposed/unrun. **Source:** [#316](../../sources/research/investigationIssue316.md). **Comparison:** Compact vs extractive vs original spans, exact wording/continuity and semantic attribution measured separately from fast-path runtime parity.

### E30/E13 · Research lead 317

**Status:** proposed/unrun. **Source:** [#317](../../sources/research/investigationIssue317.md). **Comparison:** Object-projection linked events counted once; bounded function-invocation navigation vs flat trace, matched facts and capture overhead.

### E07 · Research lead 318

**Status:** proposed/unrun. **Source:** [#318](../../sources/research/investigationIssue318.md). **Comparison:** Independently audit feature-to-code links after split and claim-specific Replay equivalence vs exact transcript identity; label alternative valid traces.

### E06 · Research lead 319

**Status:** proposed/unrun. **Source:** [#319](../../sources/research/investigationIssue319.md). **Comparison:** Serial vs simple diff merge vs current-state observation replay, including empty search predicate, changed match and non-replayable effect controls.

### E06 · Research lead 320

**Status:** proposed/unrun. **Source:** [#320](../../sources/research/investigationIssue320.md). **Comparison:** Residual-start receiver comparison against clean and correct starting states, equal-cost inspection and varied predecessor claims; distinguish inherited errors from misleading summaries.

### E06 · Research lead 321

**Status:** proposed/unrun. **Source:** [#321](../../sources/research/investigationIssue321.md). **Comparison:** Static route vs deterministic justified skip, selective and every-step replanning, identical gates/costs and silent wrong-plan controls.

### E06 · Research lead 322

**Status:** proposed/unrun. **Source:** [#322](../../sources/research/investigationIssue322.md). **Comparison:** Connected-component serialization vs residual-bridge scheduling; compare independent and branch-consistent dependent-write acceptance, preserve assumptions.

### E32 · Research lead 323

**Status:** proposed/unrun. **Source:** [#323](../../sources/research/investigationIssue323.md). **Comparison:** Question–reply–behavior comparison with decisive vs lookalike facts and omission controls, matched turns, unchanged mandatory gates.

### E38 · Research lead 324

**Status:** proposed/unrun. **Source:** [#324](../../sources/research/investigationIssue324.md). **Comparison:** Absolute memory and latency baseline vs profile-shape adjunct, magnitude counterexamples, held-out inputs and repeatability.

### E30 · Research lead 325

**Status:** proposed/unrun. **Source:** [#325](../../sources/research/investigationIssue325.md). **Comparison:** Deletion vs relationship-preserving sanitization against synthetic reference on bad/fixed/alternate failure revisions; separate fidelity and privacy gates.

### E30 · Research lead 326

**Status:** proposed/unrun. **Source:** [#326](../../sources/research/investigationIssue326.md). **Comparison:** Patch/transcript vs monolithic capture vs per-output authorized evidence retention for identical final patches; witness the actual original run separately.

### E30 · Research lead 327

**Status:** proposed/unrun. **Source:** [#327](../../sources/research/investigationIssue327.md). **Comparison:** Flow-only vs hold-aware jumps vs naive idle skips, independent causal-edge and deadline verdict checks; separate tie-break from causality.

### E26 · Research lead 328

**Status:** proposed/unrun. **Source:** [#328](../../sources/research/investigationIssue328.md). **Comparison:** Output-only filtering vs producer minimization/provenance-aware durable write checks, non-destructive ownership and instruction-scope controls.

### E06 · Research lead 329

**Status:** proposed/unrun. **Source:** [#329](../../sources/research/investigationIssue329.md). **Comparison:** Raw activity vs distinct verified outcomes vs those available at relevant decision for standalone and deterministic offload; real cost/deadline sensitivity.

### E38 · Research lead 330

**Status:** proposed/unrun. **Source:** [#330](../../sources/research/investigationIssue330.md). **Comparison:** Paired queue-level mix adjustment, new-family and utilization comparison with standardized numerator/denominator and common support.

### E30 · Research lead 331

**Status:** proposed/unrun. **Source:** [#331](../../sources/research/investigationIssue331.md). **Comparison:** Preserve individual pipeline outcomes, typed wake/cancellation versus scalar status, independent event ledger and backend capability.

### E08 · Research lead 332

**Status:** proposed/unrun. **Source:** [#332](../../sources/research/investigationIssue332.md). **Comparison:** Candidate-unit atomic tool-call evidence vs flat windows at fixed scoring/budget; separate typed-edge ranking, dedup and index-time metadata ablations.

### E30 · Research lead 333

**Status:** proposed/unrun. **Source:** [#333](../../sources/research/investigationIssue333.md). **Comparison:** Semantic consumer parity across durable restart and independently versioned schema/instance migration, type/identity/unit and lossy migration controls.

### E06 · Research lead 334

**Status:** proposed/unrun. **Source:** [#334](../../sources/research/investigationIssue334.md). **Comparison:** Broad recheck vs key dedup vs dirty-while-processing follow-up vs failed-predicate routing against exhaustive state oracle.

### E06/E04 · Research lead 335

**Status:** proposed/unrun. **Source:** [#335](../../sources/research/investigationIssue335.md). **Comparison:** Culprit localization versus causal effect magnitude under matched checkpoint branches, interval coverage and silent-case audits.

### E30 · Research lead 336

**Status:** proposed/unrun. **Source:** [#336](../../sources/research/investigationIssue336.md). **Comparison:** Time/text vs resolving-anchor vs anchor-plus-validated-chain on masked held-out histories; measure anchor/edge validity, abstention and cost separately.

### E29 · Research lead 337

**Status:** proposed/unrun. **Source:** [#337](../../sources/research/investigationIssue337.md). **Comparison:** Sampled best vs verified finite bounds, authored versus oracle trajectory costs, candidate-only vs residual coverage stopping; distinguish solution, optimality and completeness.

### E22/E08 · Research lead 338

**Status:** proposed/unrun. **Source:** [#338](../../sources/research/investigationIssue338.md). **Comparison:** Same evidence pool flat, inferred, verified and shuffled links; independently perturb representation and scoring-statistics effects.

### E09 · Research lead 339

**Status:** proposed/unrun. **Source:** [#339](../../sources/research/investigationIssue339.md). **Comparison:** Uncovered failure-mode vs random skill invocation test selection crossed final-only, fixed trace and runtime-resolved checks; held-out and legal-order controls.

### E04/E33 · Research lead 340

**Status:** proposed/unrun. **Source:** [#340](../../sources/research/investigationIssue340.md). **Comparison:** Cross plan revision and independently reviewed evidence reuse at matched recovery cost; cheap handoff-only correction and stale evidence controls.

### E03 · Research lead 341

**Status:** proposed/unrun. **Source:** [#341](../../sources/research/investigationIssue341.md). **Comparison:** Fresh tool lookup vs TTL reuse vs scoped definitions with session rebind and gateway-aware invalidation of negative cache.

### E06 · Research lead 342

**Status:** proposed/unrun. **Source:** [#342](../../sources/research/investigationIssue342.md). **Comparison:** Fixed exploration vs frequency-matched periodic synthesis vs deficit-triggered synthesis; false passes, true task age and independent directions.

### E09 · Research lead 343

**Status:** proposed/unrun. **Source:** [#343](../../sources/research/investigationIssue343.md). **Comparison:** Catalog absent vs neutral description vs dormant real description, then matched body/format/length across prerequisites; verified actual skill behavior.

### E29 · Research lead 344

**Status:** proposed/unrun. **Source:** [#344](../../sources/research/investigationIssue344.md). **Comparison:** Pre-generation expansion ranking versus ordinary sampling, independently varied incumbent replacement, matched costs and correct-incumbent damage controls.

### E36 · Research lead 345

**Status:** proposed/unrun. **Source:** [#345](../../sources/research/investigationIssue345.md). **Comparison:** Nested and budget-matched portfolio comparisons with paired incumbent losses, draw identity checks, supported versus unsupported criticism controls.

### E11 · Research lead 346

**Status:** proposed/unrun. **Source:** [#346](../../sources/research/investigationIssue346.md). **Comparison:** Ordinary workflow vs function-matched view vs generic note, stage-matched validation and stale-view controls; verified decisions.

### E39 · Research lead 347

**Status:** proposed/unrun. **Source:** [#347](../../sources/research/investigationIssue347.md). **Comparison:** Demand-driven vs fixed inventory vs capped task-blind preparation, frozen solver and held-out tasks; total-cost amortization and stale artifacts.

### E04 · Research lead 348

**Status:** proposed/unrun. **Source:** [#348](../../sources/research/investigationIssue348.md). **Comparison:** Root reset vs inherited policy edits at matched cumulative feedback and cost, independent held-out policy outcomes.

### E26 · Research lead 349

**Status:** proposed/unrun. **Source:** [#349](../../sources/research/investigationIssue349.md). **Comparison:** Compare representative row vs whole-population witnesses; synthetic completion versus actual checked-out executable behavior, independent verification of scope.

### E08 · Research lead 350

**Status:** proposed/unrun. **Source:** [#350](../../sources/research/investigationIssue350.md). **Comparison:** Paired wording-only expected invariance vs changed-source-fact expected flip; gold delivery, no docs, relocation and genuine invalidation controls.

### E04 · Research lead 351

**Status:** proposed/unrun. **Source:** [#351](../../sources/research/investigationIssue351.md). **Comparison:** Fresh health cards vs neutral/stale cards and deterministic host selection with identical enforced grants and silent failures.

### E11/E24 · Research lead 352

**Status:** proposed/unrun. **Source:** [#352](../../sources/research/investigationIssue352.md). **Comparison:** Full vs aggregate vs bounded field-level retry feedback across argument visibility and layered failures, grounded versus fictional examples separately.

### E26 · Research lead 353

**Status:** proposed/unrun. **Source:** [#353](../../sources/research/investigationIssue353.md). **Comparison:** Claim-attached contradiction and typed unresolved objection ledger vs flat log; independent origin, admissible possible world and cross-time controls.

### E06 · Research lead 354

**Status:** proposed/unrun. **Source:** [#354](../../sources/research/investigationIssue354.md). **Comparison:** Matched pool saturation and within-pool job assignment; measure direct gain, untreated-job spillovers and whole-queue effect, independent reducer checks.

### E07 · Research lead 355

**Status:** proposed/unrun. **Source:** [#355](../../sources/research/investigationIssue355.md). **Comparison:** No architecture example vs diagram/implementation vs same example decomposed to responsibilities and constraints, verify suitability not superficial novelty.

### E26 · Research lead 356

**Status:** proposed/unrun. **Source:** [#356](../../sources/research/investigationIssue356.md). **Comparison:** Bounded rule-pair counterexample generation versus example and constraint-aware random/enumerated fixtures; target-engine replay, equivalent positives and above-bound cases.

### E26 · Research lead 357

**Status:** proposed/unrun. **Source:** [#357](../../sources/research/investigationIssue357.md). **Comparison:** Value-only vs claim-context and same-value decoy checks, wrong-run/valid-duplicate controls; arithmetic consistency and anchored field completion independently.

### E36 · Research lead 358

**Status:** proposed/unrun. **Source:** [#358](../../sources/research/investigationIssue358.md). **Comparison:** Frozen checkpoint measure production, recognition, marginal continuation value and blind arbitration; compare error-only and independent-failure baselines at fixed budget.

### E10 · Research lead 359

**Status:** proposed/unrun. **Source:** [#359](../../sources/research/investigationIssue359.md). **Comparison:** Fresh verification vs candidate-mapped checked reuse, independent obligation bound validity and off-diff change controls.

### E09/E03 · Research lead 360

**Status:** proposed/unrun. **Source:** [#360](../../sources/research/investigationIssue360.md). **Comparison:** Duplicate-root precedence and consumer-visible staged resources, separate verification of compiled operations.

### E30 · Research lead 361

**Status:** proposed/unrun. **Source:** [#361](../../sources/research/investigationIssue361.md). **Comparison:** Per-stream contract reducer vs universal append/overwrite, terminal snapshot versus delta-only output and terminal failure controls, independently witnessed completeness.

### E27 · Research lead 362

**Status:** proposed/unrun. **Source:** [#362](../../sources/research/investigationIssue362.md). **Comparison:** Stable mutant panel and kill-set preservation vs regenerated denominator and aggregate score; independently measure real-defect discovery and qualified compiler pruning.

### E10 · Research lead 363

**Status:** proposed/unrun. **Source:** [#363](../../sources/research/investigationIssue363.md). **Comparison:** Structural checks vs documented ordinary examples vs disagreement-targeted semantic pairs; independently label source/request/effect.

### E26/E29 · Research lead 364

**Status:** proposed/unrun. **Source:** [#364](../../sources/research/investigationIssue364.md). **Comparison:** Versioned false-pass witness augmentation and cross-version anchor replay, positive alternative repairs and selection-pressure controls.

### E06 · Research lead 365

**Status:** proposed/unrun. **Source:** [#365](../../sources/research/investigationIssue365.md). **Comparison:** Exhaustive mailbox search vs indexed and proven fresh reference lookup; reused-ID, interrupted-session and control-message fallbacks.

### E30 · Research lead 366

**Status:** proposed/unrun. **Source:** [#366](../../sources/research/investigationIssue366.md). **Comparison:** Cross stale derivation vs damaged transport/repeated restore, actual consumer parity and prerequisite-checked incremental transfer vs full permitted snapshot.

### E30 · Research lead 367

**Status:** proposed/unrun. **Source:** [#367](../../sources/research/investigationIssue367.md). **Comparison:** Selected-output producer and shaping-request reference, durable spill outcome replay vs actual writes/readback, source disposition with identical-answer controls.

### E14/E29 · Research lead 368

**Status:** proposed/unrun. **Source:** [#368](../../sources/research/investigationIssue368.md). **Comparison:** Confidence-first, FIFO, cheapest-confirmed and benefit/cost ordering with matched evidence, defer, mandatory gates and opportunity controls.

### E20 · Research lead 369

**Status:** proposed/unrun. **Source:** [#369](../../sources/research/investigationIssue369.md). **Comparison:** Separate proposer, fitness-execution and deployment tiers against unchanged executor at matched total budget, held-out break-even task volume.

### E26 · Research lead 370

**Status:** proposed/unrun. **Source:** [#370](../../sources/research/investigationIssue370.md). **Comparison:** Status/solver agreement vs known feasible witnesses and aligned obligation coverage; independent compensating discrepancy and changed-state controls.

### E29 · Research lead 371

**Status:** proposed/unrun. **Source:** [#371](../../sources/research/investigationIssue371.md). **Comparison:** Screen winner optimism vs independent confirmation and conditional correction, separate differential-cost certificate against bounded-domain oracle.

### E28 · Research lead 372

**Status:** proposed/unrun. **Source:** [#372](../../sources/research/investigationIssue372.md). **Comparison:** Wall-time vs task-interaction relevance decay with separate source freshness, matched retriever/model masking strata.

### E06 · Research lead 373

**Status:** proposed/unrun. **Source:** [#373](../../sources/research/investigationIssue373.md). **Comparison:** Gold evidence versus recipient-scoped reconciliation and selective/broadcast repair, as-of nondelivery and unaffected-worker controls.

### E26 · Research lead 374

**Status:** proposed/unrun. **Source:** [#374](../../sources/research/investigationIssue374.md). **Comparison:** Preregistered versus blinded-then-frozen analysis on identical retained associations, crossed method fidelity and separately blinded novelty-pair calibration.

### E30 · Research lead 375

**Status:** proposed/unrun. **Source:** [#375](../../sources/research/investigationIssue375.md). **Comparison:** Anchored held-out next-turn screen at actual failure points with flip and benign controls; independent end-to-end confirmation for whole task.

### E08 · Research lead 376

**Status:** proposed/unrun. **Source:** [#376](../../sources/research/investigationIssue376.md). **Comparison:** Finite residual screening audit vs acquisition recall from independently enumerated universe; conditional ranking/retention and source diversity at matched cost.

### E09 · Research lead 377

**Status:** proposed/unrun. **Source:** [#377](../../sources/research/investigationIssue377.md). **Comparison:** Per-step analogues, fact-only and process cards, current precondition gating and matched authorship; count regressions on baseline-solved tasks.

### E06 · Research lead 378

**Status:** proposed/unrun. **Source:** [#378](../../sources/research/investigationIssue378.md). **Comparison:** Fixed-topology peer feed format with same evidence, feasibility/coarse/exact assignment disclosure; independently assess utility and privacy.

### E05 · Research lead 379

**Status:** proposed/unrun. **Source:** [#379](../../sources/research/investigationIssue379.md). **Comparison:** Deterministic status-event renderer vs isolated delta summarizer vs full worker history at same cadence; measure reporting cost separately from worker cache reuse and factual fidelity.

### E08 · Research lead 380

**Status:** proposed/unrun. **Source:** [#380](../../sources/research/investigationIssue380.md). **Comparison:** Typed acquisition-kind vs length heuristic vs always-fetch, matched lengths and incomplete extraction; measure claim fidelity and redundant retrieval.

### E08 · Research lead 381

**Status:** proposed/unrun. **Source:** [#381](../../sources/research/investigationIssue381.md). **Comparison:** Rerun search vs forward citation refresh vs bounded typed-edge and correction notice review at equal budget, adjudicated material changes and uncited new results.

### E10/E26 · Research lead 382

**Status:** proposed/unrun. **Source:** [#382](../../sources/research/investigationIssue382.md). **Comparison:** Frozen evidence, ordinary vs polarity-aware change reports, matched-scope discrepancy flags and observed versus inferred rationale.

### E20 · Research lead 383

**Status:** proposed/unrun. **Source:** [#383](../../sources/research/investigationIssue383.md). **Comparison:** Absolute only vs second absolute review vs sparse boundary comparisons at fixed slots and full cost; ties and missing-comparison controls.

### E23 · Research lead 384

**Status:** proposed/unrun. **Source:** [#384](../../sources/research/investigationIssue384.md). **Comparison:** Directional producer–receiver matrix against matched no-switch checkpoints, history ablation and total remaining-session switch cost.

### E10/E03 · Research lead 385

**Status:** proposed/unrun. **Source:** [#385](../../sources/research/investigationIssue385.md). **Comparison:** Downstream truncation vs producer-bounded reads/diffs; independently vary preview ownership and post-close consumer compatibility, measure resource cleanup and coverage.

### E23 · Research lead 386

**Status:** proposed/unrun. **Source:** [#386](../../sources/research/investigationIssue386.md). **Comparison:** Direct dispatch and cost-matched two-model random mixture vs learned routing; separate cascade ceiling, repeated specialization and decision-sensitive proxy audit.

### E07 · Research lead 387

**Status:** proposed/unrun. **Source:** [#387](../../sources/research/investigationIssue387.md). **Comparison:** Raw churn vs revisit vs intent-only vs origin-linked corrective attribution, blinded labels, censoring and forward work controls.

### E29 · Research lead 388

**Status:** proposed/unrun. **Source:** [#388](../../sources/research/investigationIssue388.md). **Comparison:** Sparse independent vs shared-core search feedback, no/random/paired shortlist confirmation, frozen vs regenerated pool effects at matched cost.

### E30/E05 · Research lead 389

**Status:** proposed/unrun. **Source:** [#389](../../sources/research/investigationIssue389.md). **Comparison:** Equal-information supervision views, recovered facts and selected/delivered revision; matched chat vs anchored correction with stale-target controls.

### E06 · Research lead 390

**Status:** proposed/unrun. **Source:** [#390](../../sources/research/investigationIssue390.md). **Comparison:** Raw input/output rates vs verified distinct lineage, setup/standing/mutation work rather than flat subscriber cost, shared and missing lineage controls.

### E16 · Research lead 391

**Status:** proposed/unrun. **Source:** [#391](../../sources/research/investigationIssue391.md). **Comparison:** Diagnostic information vs formatting and evidence vs confidence cues; independent reviewer decisions and optional timing.

### E06 · Research lead 392

**Status:** proposed/unrun. **Source:** [#392](../../sources/research/investigationIssue392.md). **Comparison:** PARTIAL/budgetLimited: source pointers unverified. Hypothetical independent event, metadata, aggregate and sparse-job comparisons only; no supported method decision; keep lead open.

### E04 · Research lead 393

**Status:** proposed/unrun. **Source:** [#393](../../sources/research/investigationIssue393.md). **Comparison:** Verbatim failure record vs structured non-executable receipt, repeat and justified-retry guard; measure wasted and incorrectly suppressed retries.

### E10 · Research lead 394

**Status:** proposed/unrun. **Source:** [#394](../../sources/research/investigationIssue394.md). **Comparison:** Repository-only vs stale/wrong-scope vs fresh scoped deployment evidence; settled, staged, emergency and unavailable flags with independent retirement oracle.

### E03 · Research lead 395

**Status:** proposed/unrun. **Source:** [#395](../../sources/research/investigationIssue395.md). **Comparison:** Exact consumer-visible manifest membership vs declared-output correctness; isolated views and clean-build controls, retired producers and unowned-file preservation.

### E10/E27 · Research lead 396

**Status:** proposed/unrun. **Source:** [#396](../../sources/research/investigationIssue396.md). **Comparison:** Same-build screenshot/diagnostic feedback vs executable localization and independent final verification; distinguish narrowed hypothesis from certified fix.

### E06 · Research lead 397

**Status:** proposed/unrun. **Source:** [#397](../../sources/research/investigationIssue397.md). **Comparison:** Explicit input ownership vs shared subprocess input, daemon scope and output-batching controls separately; verify actual input/termination behavior.

### E11/E24 · Research lead 398

**Status:** proposed/unrun. **Source:** [#398](../../sources/research/investigationIssue398.md). **Comparison:** Separate grammar-induced pressure from chosen-action confidence; offline paired replay across eligible backends with held-out diagnostic and semantic action outcome.

### E27 · Research lead 399

**Status:** proposed/unrun. **Source:** [#399](../../sources/research/investigationIssue399.md). **Comparison:** Residual fault denominator after ordinary tests pass, add incremental guard arm to stable E27 mutation campaign rather than duplicate campaign.

### E11 · Research lead 400

**Status:** proposed/unrun. **Source:** [#400](../../sources/research/investigationIssue400.md). **Comparison:** Same deployable advice wrapped as prose or comments, generic-comment placebo and ordinary context, matched evidence and cost.

### E05/E26 · Research lead 401

**Status:** proposed/unrun. **Source:** [#401](../../sources/research/investigationIssue401.md). **Comparison:** Second authorized revision-pinned manifest challenge vs narrowing only before memory promotion, least-privilege scope and shadow replay.

### E22 · Research lead 402

**Status:** proposed/unrun. **Source:** [#402](../../sources/research/investigationIssue402.md). **Comparison:** Offline single false alias perturbation across search, packing and final supporting citation, clean, unreachable-edge and genuine-alias controls.

### E10 · Research lead 403

**Status:** proposed/unrun. **Source:** [#403](../../sources/research/investigationIssue403.md). **Comparison:** Independent task outcome and misuse/recovery metrics against exact tool-sequence evaluator, matched safe recovery and unauthorized-action negatives.

### E35 · Research lead 404

**Status:** proposed/unrun. **Source:** [#404](../../sources/research/investigationIssue404.md). **Comparison:** Availability-stratified documented specialist answer prefetch vs normal wait; preserve #77 packet and mandatory expert reviews, compare net wait and stale advice.

### E08 · Research lead 405

**Status:** proposed/unrun. **Source:** [#405](../../sources/research/investigationIssue405.md). **Comparison:** Keep joint query intact during retrieval, compare clause checks at retrieval vs reranking with equal budget and wrong-target/cross-file controls.

### E10 · Research lead 406

**Status:** proposed/unrun. **Source:** [#406](../../sources/research/investigationIssue406.md). **Comparison:** Paired change-and-undo reference tree attribution, measure mutating/endpoint-preserving calls and verification separately, avoid stall thresholds based solely on nonmutating share.

### E07 · Research lead 407

**Status:** proposed/unrun. **Source:** [#407](../../sources/research/investigationIssue407.md). **Comparison:** Prompt-only vs restricted actual recipient-view reader, independent artifact access/delivery witness, matched evidence and cost.

### E30 · Research lead 408

**Status:** proposed/unrun. **Source:** [#408](../../sources/research/investigationIssue408.md). **Comparison:** Process-lifetime dedup and numeric lag vs independent receipt retention and explicit unknown; cursor gaps, reordered delivery, crashes and multiple consumers.

### E06 · Research lead 409

**Status:** proposed/unrun. **Source:** [#409](../../sources/research/investigationIssue409.md). **Comparison:** Evaluate task facts vs team/seat/epoch-scoped notes on teammate replacement, then graph/prose with matched content; reject stale partner/permission assumptions.

### E08/E22 · Research lead 410

**Status:** proposed/unrun. **Source:** [#410](../../sources/research/investigationIssue410.md). **Comparison:** Targeted rival examples and distinguishing rules versus same flat evidence, then test whether hypergraph yields additional net gain; reuse #59 strata.

### E36 · Research lead 411

**Status:** proposed/unrun. **Source:** [#411](../../sources/research/investigationIssue411.md). **Comparison:** Constraint-preserving task formulation diversity against one equally informed baseline, separate evidence enrichment and independent obligations.

### E13 · Research lead 412

**Status:** proposed/unrun. **Source:** [#412](../../sources/research/investigationIssue412.md). **Comparison:** Thin client error vs matched origin-side traceback retrieval, route by where the evidence stops; compare cost and independently verified fix.

### E09 · Research lead 413

**Status:** proposed/unrun. **Source:** [#413](../../sources/research/investigationIssue413.md). **Comparison:** Admission replay plus peer handoff and packaging comparison, count actual verified reuse and full build cost, not catalog publication.

### E11/E24 · Research lead 414

**Status:** proposed/unrun. **Source:** [#414](../../sources/research/investigationIssue414.md). **Comparison:** CLI vs MCP at matched documentation, capability and batching, measure total verified task cost/latency by workload and model.

### E26 · Research lead 415

**Status:** proposed/unrun. **Source:** [#415](../../sources/research/investigationIssue415.md). **Comparison:** Preserve original evaluator, verified pass/fail/unknown reporting, mask decisive receipts while retaining independent truth; test valid bounds and historical obligations.

### E06 · Research lead 416

**Status:** proposed/unrun. **Source:** [#416](../../sources/research/investigationIssue416.md). **Comparison:** Fixed versus next-round adaptive coordination on sealed research-task families, freeze per-round rules and version contribution credit separately from provenance.

### E03/E11 · Research lead 420

**Status:** proposed/unrun. **Source:** [#420](../../sources/research/investigationIssue420.md). **Comparison:** Matched first-seen dependent-read program vs fixed queries, preserve host receipts and distinguish denied branch from true empty evidence, cost and completeness.

### E10/E26 · Research lead 421

**Status:** proposed/unrun. **Source:** [#421](../../sources/research/investigationIssue421.md). **Comparison:** Aggregate green vs exact-head/name vs contract-aware check classification across changing heads/test-merge, reruns, superseded suites, missing/optional checks and skipped jobs.

### E40 · Research lead 116

**Status:** proposed/unrun. **Source:** [#116](../../sources/research/investigationIssue116.md). **Comparison:** Retire old policy only after delayed callbacks accounted for; compare generation retirement and late callback handoff separately from model upgrade screening.

### E26/E33 · Research lead 117

**Status:** proposed/unrun. **Source:** [#117](../../sources/research/investigationIssue117.md). **Comparison:** Paired model-by-harness matrix independent execution ledger, matched short/long task stages; distinguish execution delivery from incorrect result.

### E14 · Research lead 118

**Status:** proposed/unrun. **Source:** [#118](../../sources/research/investigationIssue118.md). **Comparison:** Operation-aware dispatch versus current edit path under stale, partial and missing-preimage cases; mixed operations, all-or-nothing publication vs best-effort undo.

### E10/E30 · Research lead 119

**Status:** proposed/unrun. **Source:** [#119](../../sources/research/investigationIssue119.md). **Comparison:** Match exact corrective witness to revision and current integration candidate, including cross-file correction and stale thread closure controls.

### E05 · Research lead 120

**Status:** proposed/unrun. **Source:** [#120](../../sources/research/investigationIssue120.md). **Comparison:** Lifetime compaction vs preserving cached prefix, charge summary construction, rereads and persistent memory over whole task; source-filtered rereading control.

### E05 · Research lead 121

**Status:** proposed/unrun. **Source:** [#121](../../sources/research/investigationIssue121.md). **Comparison:** Eager rewriting vs prefix-stable eager vs prefix-stable batched optional history updates; isolate prefix loss, cache residency, prefill and verified completion.

### E30/E31 · Research lead 122

**Status:** proposed/unrun. **Source:** [#122](../../sources/research/investigationIssue122.md). **Comparison:** Whole-turn discard and retry vs independently validated complete-frame salvage with history/usage gating, malformed and duplicate fragments, pending spend and effect controls.

### E05 · Research lead 123

**Status:** proposed/unrun. **Source:** [#123](../../sources/research/investigationIssue123.md). **Comparison:** Commit independently safe context pruning even when summarization abstains; preserve exact active pins and recoverable spans, bounded metadata ablation.

### E06 · Research lead 124

**Status:** proposed/unrun. **Source:** [#124](../../sources/research/investigationIssue124.md). **Comparison:** Request-scoped subprocess ownership at launch, separate process quiescence, output completion and workspace release, backend-specific controls.

### E08 · Research lead 125

**Status:** proposed/unrun. **Source:** [#125](../../sources/research/investigationIssue125.md). **Comparison:** Matched-budget exact verbatim selection vs compressed representation; use maps for navigation and reacquire original source before edits.

### E10 · Research lead 126

**Status:** proposed/unrun. **Source:** [#126](../../sources/research/investigationIssue126.md). **Comparison:** Pair stale green test freshness and cutoff worktree verification; ensure interrupted work is not treated as submitted and old pass not reused.

### E04 · Research lead 127

**Status:** proposed/unrun. **Source:** [#127](../../sources/research/investigationIssue127.md). **Comparison:** Disposable two-version launcher provisional activation until independent supervisor confirmation, known-good restore, slow healthy and stale confirmation/timeout controls.

### E11/E24 · Research lead 128

**Status:** proposed/unrun. **Source:** [#128](../../sources/research/investigationIssue128.md). **Comparison:** Offered vs actually used route and matched enforced-interface pairs, retain mixed-route runs; evidence replay and cost parity.

### E26 · Research lead 129

**Status:** proposed/unrun. **Source:** [#129](../../sources/research/investigationIssue129.md). **Comparison:** Same-run rescoring to separate grader drift, activation coverage and held-out task performance with paired context selection.

### E26 · Research lead 130

**Status:** proposed/unrun. **Source:** [#130](../../sources/research/investigationIssue130.md). **Comparison:** Restrictive whole-artifact vs source-aware release under current permissions, distinguish recipient disclosure from action authorization; approved projections vs free-text summaries.

### E21/E23 · Research lead 131

**Status:** proposed/unrun. **Source:** [#131](../../sources/research/investigationIssue131.md). **Comparison:** Role-boundary × representation comparison: cheap read-only investigator, frontier supervisor owns changes/acceptance; failed handoff costs and explicit interface ablation.

### E28/E19 · Research lead 132

**Status:** proposed/unrun. **Source:** [#132](../../sources/research/investigationIssue132.md). **Comparison:** Target-bound corrections vs undifferentiated transcript under fixed context and gates; scope, quoted stale vs live correction, silence vs approval controls.

### E05 · Research lead 133

**Status:** proposed/unrun. **Source:** [#133](../../sources/research/investigationIssue133.md). **Comparison:** Background summary vs original context and validated switching arm at same actual next decision, cross-block integrity and precommit check before replacing.

### E09 · Research lead 134

**Status:** proposed/unrun. **Source:** [#134](../../sources/research/investigationIssue134.md). **Comparison:** Retrieve copied skill families by similarity, separately inspect fix eligibility and variant behavior; no inherited fix assumptions.

### E26 · Research lead 135

**Status:** proposed/unrun. **Source:** [#135](../../sources/research/investigationIssue135.md). **Comparison:** No-effect guard-completeness test: an allow decision with errored mandatory forbid versus independent evidence all required predicates evaluated before dispatch.

### E03/E39 · Research lead 136

**Status:** proposed/unrun. **Source:** [#136](../../sources/research/investigationIssue136.md). **Comparison:** Negative lookup dependency controls; invalidate cached result when previously absent overriding input appears, compare snapshot with positive-only dependencies.

### E05 · Research lead 137

**Status:** proposed/unrun. **Source:** [#137](../../sources/research/investigationIssue137.md). **Comparison:** Bind cache formatting and options to actual receiving backend at each retry, failover contract and cache-priced timing controls.

### E30 · Research lead 138

**Status:** proposed/unrun. **Source:** [#138](../../sources/research/investigationIssue138.md). **Comparison:** Synthetic paired provider-boundary replay: validate outgoing request after middleware instead of only preassembly, verify tool/results integrity.

### E09 · Research lead 139

**Status:** proposed/unrun. **Source:** [#139](../../sources/research/investigationIssue139.md). **Comparison:** First-turn tool manifest gate and isolated compatible negotiation vs configured registry list, compare actually exposed required tools and valid optional fallbacks.

### E04/E33 · Research lead 140

**Status:** proposed/unrun. **Source:** [#140](../../sources/research/investigationIssue140.md). **Comparison:** Pin-all vs switch-all vs history-gated migration, validate already-executed prefix against candidate workflow before continued use.

### E05 · Research lead 141

**Status:** proposed/unrun. **Source:** [#141](../../sources/research/investigationIssue141.md). **Comparison:** No fold vs explicit closure vs detector-nominated folds with identical closure gate, restore receipts and folded-token volume; late evidence controls.

### E20/E38 · Research lead 142

**Status:** proposed/unrun. **Source:** [#142](../../sources/research/investigationIssue142.md). **Comparison:** Requirement-gated vs benchmark-only harness selection on frozen candidates and paired holdouts; separate induced workload from fixed task gains.

### E30 · Research lead 143

**Status:** proposed/unrun. **Source:** [#143](../../sources/research/investigationIssue143.md). **Comparison:** Synthetic poll/submit transition replay; retire completed handles, one-shot validation inputs and retry envelope information vs size.

### E09/E03 · Research lead 144

**Status:** proposed/unrun. **Source:** [#144](../../sources/research/investigationIssue144.md). **Comparison:** Validate complete replacement plugin catalog before retiring old working catalog; invalid addition, failed replacement and concurrent read controls.

### E28/E08 · Research lead 145

**Status:** proposed/unrun. **Source:** [#145](../../sources/research/investigationIssue145.md). **Comparison:** Observed tool-result reuse rank signal vs matched prefix-only baseline, retain freshness/first use and pinned evidence; quantify verified outcome and token benefit.

### E06/E30 · Research lead 146

**Status:** proposed/unrun. **Source:** [#146](../../sources/research/investigationIssue146.md). **Comparison:** Pinned checkout vs per-family derived index readiness manifest for dependent workers, verify observed writes and transferred revision; only gate where index asynchronous.

### E03/E39 · Research lead 147

**Status:** proposed/unrun. **Source:** [#147](../../sources/research/investigationIssue147.md). **Comparison:** Ordered dependency replay vs eager invalidation/full recomputation; replace dependency trace even on equal bytes, stop only after observed inputs and output equality hold.

### E08 · Research lead 148

**Status:** proposed/unrun. **Source:** [#148](../../sources/research/investigationIssue148.md). **Comparison:** Receipt freshness vs per-record completeness and independent enumeration; missed events, degraded backend and delayed convergence controls.

### E06 · Research lead 149

**Status:** proposed/unrun. **Source:** [#149](../../sources/research/investigationIssue149.md). **Comparison:** Atomic generation gate at publication vs highest-seen gate, revoked-before-first-replacement-write and direction-specific cancellation.

### E10 · Research lead 150

**Status:** proposed/unrun. **Source:** [#150](../../sources/research/investigationIssue150.md). **Comparison:** Bind acceptance evidence to accepted predecessor, ordered patch revisions and exact integration candidate; detect regressions hidden by green worker branch.

### E23/E29 · Research lead 151

**Status:** proposed/unrun. **Source:** [#151](../../sources/research/investigationIssue151.md). **Comparison:** Eligible delayed-outcome intervention causal comparison vs matched ordinary routing; distinct predictor discrimination, intervention value and independent final outcome.

### E29 · Research lead 152

**Status:** proposed/unrun. **Source:** [#152](../../sources/research/investigationIssue152.md). **Comparison:** Task-level paired held-out confidence sequences vs fixed task count and disjoint pilot sizing, preserve seed clustering, maximum spend and valid adaptive sampling controls.

### E26 · Research lead 153

**Status:** proposed/unrun. **Source:** [#153](../../sources/research/investigationIssue153.md). **Comparison:** Scripted tests vs uniform legal histories vs uncovered reachable-order pairs, same action budget and independent semantic checks.

### E26 · Research lead 154

**Status:** proposed/unrun. **Source:** [#154](../../sources/research/investigationIssue154.md). **Comparison:** Independent observation provenance vs merely independent reviewers; audit joint errors and shared mistaken premises against independent truth.

### E08 · Research lead 155

**Status:** proposed/unrun. **Source:** [#155](../../sources/research/investigationIssue155.md). **Comparison:** Before-read required-slot gate vs fixed search budget; distinguish supported slots, recoverable gaps, blocked unknowns and counterevidence.

### E04 · Research lead 156

**Status:** proposed/unrun. **Source:** [#156](../../sources/research/investigationIssue156.md). **Comparison:** Checkpoint coverage before recovery scope; matched actual state, continuation/rollback/restart with independent receiver evidence; count lost work and downstream resolution.

### E34 · Research lead 157

**Status:** proposed/unrun. **Source:** [#157](../../sources/research/investigationIssue157.md). **Comparison:** Measure one physical attempt once per resource dimension; retry distinct, receipt duplicate not spend, shared verifier cost split only after reconciliation; compare meters and allocation.

### E25/E31 · Research lead 164

Proposed and unrun. [#164](../../sources/research/investigationIssue164.md) · Stage new enforcement and backfill separately. Compare a revision-bound dependency check with a full rescan across stale writers, revocation, late corrections and interrupted migration.

### E06/E34 · Research lead 165

Proposed and unrun. [#165](../../sources/research/investigationIssue165.md) · Compare fixed AB with balanced AB/BA under verified isolation and equal priming. Inject conflicting write totals, duplicate and retry receipts. Report unknown spend, order sensitivity and cost per verified task.

### E19/E28 · Research lead 166

Proposed and unrun. [#166](../../sources/research/investigationIssue166.md) · Use identical final requirements with early, additive, superseding and distracting histories. Vary disclosure milestone separately from user edits. Score stage-correct behavior, retained edits and avoidable rework.

### E28/E19 · Research lead 167

Proposed and unrun. [#167](../../sources/research/investigationIssue167.md) · Fork two full-history continuations and one compacted continuation. Cross rule availability with actual attempted actions. Test paired histories differing in one scoped decision, then compare progress and retained behavior.

### E30/E31 · Research lead 168

Proposed and unrun. [#168](../../sources/research/investigationIssue168.md) · Compare incremental checks with full ordered replay and independently labelled prefixes. Inject out-of-order verification, obsolete leases, missing instrumentation and corrupt witnesses. Count false passes and unknown duration.

### E31/E30 · Research lead 169

Proposed and unrun. [#169](../../sources/research/investigationIssue169.md) · Inject empty success, wrong-key edits and ambiguous timeouts. Verify effects before scoring repairs. Compare raw diagnostics, error location and independently admissible alternatives at the same call cap.

### E06 · Research lead 158

Proposed and unrun. [#158](../../sources/research/investigationIssue158.md) · Compare fresh connection, reused connection and reused connection with non-generating warmup. Hold final inputs constant. Inject a lost continuation and a changed tool policy. Measure ready-to-first-event time, full-task latency and abandoned work.

### E15/E25 · Research lead 159

Proposed and unrun. [#159](../../sources/research/investigationIssue159.md) · Compare full and specialized rule checks with independently labelled cases. Mutate guard dependencies, preconditions, outputs, receipt subject and rule versions. Count both errors and include invalidation cost.

### E05/E28 · Research lead 160

Proposed and unrun. [#160](../../sources/research/investigationIssue160.md) · Compare automatic, triggered and standalone compaction against a feasible uncompressed continuation. Change effort and output format separately, add then revoke a tool, and inject interrupted and completion-only updates. Check the next action and usage.

### E29/E34 · Research lead 161

Proposed and unrun. [#161](../../sources/research/investigationIssue161.md) · Replay the same multi-span ledger with dynamic samples, retries, a many-to-many join and a late correction. Verify both exact A/A equality and independent known totals. Drop opposite outcomes equally to expose selection bias.

### E26/E27 · Research lead 162

Proposed and unrun. [#162](../../sources/research/investigationIssue162.md) · Hold a candidate fixed while varying only wrapper normalization and verify grader provenance invalidation. Separately compare prompt-only localization with cue-redacted and matched fresh tasks. Keep patch success distinct.

### E30/E34 · Research lead 163

Proposed and unrun. [#163](../../sources/research/investigationIssue163.md) · Replay identical completion order with one versus two observable batches. Inject delayed wakeups, reordered tasks, dismissal, configuration drift and crash recovery. Check emitted tool calls, contiguous publication and overlapping-window totals.

### E11/E31 · Research lead 170

Proposed and unrun. [#170](../../sources/research/investigationIssue170.md) · Hold runtime validators fixed. Compare native and compact descriptions across provider translations, a mid-call catalog refresh and a later change to an inherited default. Check accepted operations, final state, prompt cost and retries.

### E26/E27 · Research lead 171

Proposed and unrun. [#171](../../sources/research/investigationIssue171.md) · Compare ordinary generated tests, independently checked expectations and input reuse after re-labelling. Challenge each suite with valid alternative implementations, faulty variants, shared oracle helpers and weakened repairs.

### E30/E04 · Research lead 172

Proposed and unrun. [#172](../../sources/research/investigationIssue172.md) · Compare frozen logs, selective re-execution and isolated checkpoint forks. Hold the initial state fixed, change one wrapper, vary selector order and add one extra random draw. Score file effects and recovery against unchanged continuations.

### E22/E28 · Research lead 173

Proposed and unrun. [#173](../../sources/research/investigationIssue173.md) · Start with malformed input before refresh. Then compare direct history and filesystem scans with bounded session queries, shared snapshots and indexed metadata. Inject a missed invalidation, late failure and scope change. Charge rebuilds and evidence expansion.

### E29/E36 · Research lead 174

Proposed and unrun. [#174](../../sources/research/investigationIssue174.md) · Compare linear, flat and tree search at equal total cost. Replay early exits against a complete panel and require identical winner and complete winning record. Log confirmation error spending separately and probe redundant true facts.

### E16/E04 · Research lead 175

Proposed and unrun. [#175](../../sources/research/investigationIssue175.md) · Pair solvable tasks with blocked twins sharing early symptoms. Compare ordinary retry, structured escalation and dependency-aware monitoring. Separate proof of infeasibility from forecasts and evaluate on untouched task and blocker families.

### E34/E41 · Research lead 176

Proposed and unrun. [#176](../../sources/research/investigationIssue176.md) · Race replacements against a worker with an expired lease and an unsettled charge. Compare clock-based and verified-progress reserve release. Measure capacity held, deficits, settlement latency and retained verification.

### E16/E26 · Research lead 177

Proposed and unrun. [#177](../../sources/research/investigationIssue177.md) · Inject a missing upstream test result. Compare fixed and evidence-selected second checks with identical required safeguards. Randomize a single optional audit per eligible trajectory and measure joint misses, false blocks, verified outcomes and cost.

### E06/E21 · Research lead 178

Proposed and unrun. [#178](../../sources/research/investigationIssue178.md) · Fork the same partial answer into solo, repeated-solo and delegated repository search at equal total caps. Trace an annotated exception through the handoff. Vary summary visibility and coordinator load, scoring rescues and overturned correct answers separately.

### E19/E28 · Research lead 179

Proposed and unrun. [#179](../../sources/research/investigationIssue179.md) · Compare ranking before filtering, eligibility first and reserved required evidence. Inject stale near-matches, a delayed removal, unrelated pins and a changed permission. Score current and authorized historical queries separately.

### E31/E16 · Research lead 180

Proposed and unrun. [#180](../../sources/research/investigationIssue180.md) · Race distinct claim inserts under the same active-claim and budget predicates. Check committed histories against legal serial executions. Compare worker discovery with synthetic role-only and obsolete markers before and after revocation.

### E30/E20 · Research lead 181

Proposed and unrun. [#181](../../sources/research/investigationIssue181.md) · Contrast one reference path with all allowed prefixes. Compare random and longest-compatible successful traces, then rank repeated divergences by affected tasks. Include legal reordering, missing events and invalidated receipts.

### E01/E06 · Research lead 182

Proposed and unrun. [#182](../../sources/research/investigationIssue182.md) · Compare immediate answers and fixed continuations at a frozen checkpoint. Count rescues and damage versus an error-only selector. Independently vary cache priming with identical final requests and repeated controls.

### E20/E23 · Research lead 183

Proposed and unrun. [#183](../../sources/research/investigationIssue183.md) · Select branch count and router together inside development folds. Compare with a fixed branch on unseen families. Include failed search, maintenance, routing and fallback in break-even volume before the next refresh.

### E20/E40 · Research lead 184

Proposed and unrun. [#184](../../sources/research/investigationIssue184.md) · Compare native and adapted executions of one action script before testing variants. Independently vary reward, data and feature coverage. Challenge a regression-derived monitor with a stale receipt and legal reordered checks.

### E05/E28 · Research lead 185

Proposed and unrun. [#185](../../sources/research/investigationIssue185.md) · Compare no split, balanced cuts and trace-guided segmentation. Hold eligible cut points fixed while matching achieved retention across compactors. Measure pending-state errors and rescues on separate preservation and mixed panels.

### E05/E28 · Research lead 186

Proposed and unrun. [#186](../../sources/research/investigationIssue186.md) · Hide follow-up questions until after compaction. Compare captions, retrievable originals and a bounded active image set against a feasible full reference. Include changed revisions, missing details and expired access.

### E04/E16 · Research lead 187

Proposed and unrun. [#187](../../sources/research/investigationIssue187.md) · Separate fact updates, prerequisite changes and nonbinding annotations. Measure time to sustained compliant behavior. Test optional checkpoint placement at a fixed procedure, including diagnosis, interruption and redo costs.

### E09 · Research lead 188

Proposed and unrun. [#188](../../sources/research/investigationIssue188.md) · Compare natural and information-matched tool and workflow listings with an assigned-route diagnostic. Track discovery, selection, actual invocation, adherence and verified outcomes separately, including no-op and stale-evidence cases.

### E22/E08 · Research lead 474

Proposed and unrun. [#474](../../sources/research/investigationIssue474.md) · Use the same seeds, fallback, revision and serialized cap for direct retrieval, one hop and personalized PageRank, plus a file-map control. Check all-required coverage and path validity on two-hop, ambiguous hub, seedless and disconnected cases alongside indexing and query cost.

### E22/E08 · Research lead 475

Proposed and unrun. [#475](../../sources/research/investigationIssue475.md) · Compare file excerpts, symbol windows and on-demand statement slices at a fixed cap on a distant guard, reaching definitions, callback and simple lookup. Score complete evidence and false links, then edit the guard and measure rebuild latency and stale results. Isolate reranking.

### E19/E28 · Research lead 476

Proposed and unrun. [#476](../../sources/research/investigationIssue476.md) · Replay late supersession, an independent fact, conflicting writes, duplicates and withdrawal against a version table, event replay and incremental projection. Compare effective and known-at answers, support and conflict flags, exposure after deletion, write cost and lag.

## Offline-pilot follow-up refinements (2027-01-01)

[Observed pilots and limitations](../../sources/research/offlinePilotFollowUps20270101.md) (S270101094225N01) · [Scoped task](../../collaboration/tasks/task270101094225.json). These are **proposed/unrun follow-up comparisons**, not a status change to an existing trial or a new default. Distinct hypotheses below refine existing E families rather than duplicating their IDs. Fixture and bounded-agent observations do not establish G1 effectiveness, model cost or deployment readiness. Q001/P001 remain deferred; P002 permits only accessible authorized redacted existing trace measurement. Require separately authorized trial scope, resources, pinned eligible baseline, independent acceptance and a pre-frozen design before new execution.

- **E18 / E19 / E22 / E28 · Interaction on independently authored repository tasks.** Hypothesis: graph-assisted evidence can use packet space saved by versioned state, and complete dependency validity can separately reduce rederivation without stale evidence. The offline constrained fixture showed an interaction that shrank with larger caps and weak lexical baseline; do not extrapolate. On fresh repository families and independent requirements, first compare graph off/on × scoped state off/on against a competent entrypoint/direct-inspection control at matched caps, including cap strata and independently verified repairs; then toggle dependency-valid refresh versus epoch refresh on the same selected packets. Reuse #43/#47/#54/#59/#96 and #476 validity and retrieval controls. Require all mandatory evidence/current authority and retained behavior; measure complete packet/repair, rederivations, full index/retention/lookup/refresh and solver cost. Reject if protected behavior regresses, interaction disappears on holdout, or extra maintenance/calls erase net benefit.
- **E05 / E08 / E21 / E22 · Narrow direct-source guard and directed expansion.** Hypothesis: resolve explicit unique source-only requests directly, and use bounded query-directed dependency hops only for trace requests; earlier lexical confidence did not identify a safe stopping rule. Refine #194/#201/#296/#474/#475 rather than treating every source query as a new stop controller. Freeze implicit, explicit, ambiguous/disconnected, unavailable and stale-binding cases on unseen repositories; compare strongest direct-anchor/one-hop baseline, narrow direct guard, and added directed expansion (PPR/direct-call closure alternative only if incremental benefit justifies it). Equal serialized cap, fixed downstream solver, no evaluator-label access, ordinary authorized fallback. Measure required evidence coverage, false sufficiency, harmful misses, verified patch and all including repeated fetch/tokens/setup/rework. Require zero false completion on mandatory unknowns; reject if savings reflect explicit formatting rather than generalized behavior, verified benefit disappears or protected evidence is lost. Do not adopt a general stop policy.
- **E04 / E30 · Shadow cause-aware per-obligation monitors.** Hypothesis: verified milestones and bounded authenticated lease/wait/unknown-state reconciliation reduce false escalation relative to per-duty timers without unacceptable detection delay. Refine #6/#56/#192/#204/#205/#208/#210 using only observable signals on authorized trace holdout; include productive-silence twins, valid lease with latent fault, duplicate/stale/out-of-order events, missing instrumentation and unknown effects. Compare global activity, global progress, per-duty progress and cause-aware shadow alerts with pre-fixed thresholds or matched sensitivity; adjudicate misses/false alerts, detection/reconciliation delay and all overhead. No restart or effect replay in this stage, no action on silence/timeout alone. Reject if alerts do not distinguish causes or add net useful evidence after delay/false escalation; any later intervention trial remains separately authorized.
- **E31 · Selective effect verification on held-out mixed tool receipts.** Hypothesis: trusted immutable read pins permit some cheap exact checks while unpinned/current reads, consequential writes and claimed validation require appropriate independent effect checks. Refine #57/#69/#208/#259/#264/#367: compare strongest schema/correlation+normal checks, selective deterministic checks and blanket cross-check where observable against independent current revision/object/effect evidence. Freeze malformed, success-shaped stale/wrong object, missing check, collateral/partial write, concurrent revision change, opaque/unobservable and legitimate-good cases at held-out mixed operation frequencies. Measure false accepts/holds, unknown retention, correct output and all actual check/recovery costs; no skipping mandatory checks, no repeat of an uncertain write, no new authority. Reject any harmful acceptance or non-observation represented as known; little read savings at actual frequencies means prefer simpler verified baseline.
- **E06 / E41 · Work-size and resource-pressure crossover.** Hypothesis: bounded local parallelism wins for sufficiently large independent work with capacity; a fixed pool or serial execution may beat adaptive admission under small work or contention. Refine #75/#76/#97/#220/#302/#307: on actual equivalent dependency DAGs and independently verified integration, compare serial, fixed bounded pool and declared-capacity admission with pre-specified work-size, genuine pressure and handoff-cost strata. Begin local and separately distinguish model workers/provider concurrency only when actual admissible controls/usage are available; hold arrivals/pinning and protected checks fixed; account for complete wall time, worker/competitor resource costs, tail delays, cancelled and duplicate work. Reject when crossover cannot be identified consistently, added CPU/usage/coordination erases wall benefit, or dependency/resource/validation boundaries regress. No blanket parallel/default cap claim.
- **E01 · Ceiling-resistant matched-effort decisions.** The eight bounded exact tasks yielded identical 8/8 answers at low and high requested effort; this provides no discriminating evidence and no usage measurement. Refine existing E01 and #182 using independent multi-step coding/fault-localization/plan-change tasks with known baseline and oracle; pre-label decision category and frontier difficulty, with held-out family, matched prompt/model/tools/initial state; compare actual supported effort settings over repeated paired runs, with all failures and later verification/rework. Measure per-category verified outcome with attributable usage and total elapsed time if observable; without usage, no efficiency conclusion. Reject a blanket high-effort change if outcomes tie, gain vanishes after follow-up or cost/regressions increase. Report ceiling separately, not as a proof of low-effort dominance or permission to change defaults.

## Offline-pilot follow-up refinements (2027-01-01, batch 3)

[Observed pilots and limitations](../../sources/research/offlinePilotFollowUpsBatch320270101.md) (S270101100453N01) · [Scoped task](../../collaboration/tasks/task270101100453.json). These are **proposed/unrun follow-up comparisons** refining existing experiment families, not a change to their trial statuses or approval of a default. Local executable fixtures and fresh bounded-agent tests are not live G1 performance or usage evidence. Q001/P001 remain deferred; P002 is limited to accessible authorized existing redacted trace measurement. Require independently frozen acceptance, eligible pinned inputs and separate trial scope/resources authorization.

- **E10 · Intermediate dependency-aware selection against established selectors.** The executable fixture's union of reverse executable dependencies and observed test input dependencies missed 0/87 failing checks, whereas coarse selection missed 31, but the fixture and comparison are limited. Refine E10/#21 with independent real repository families and held-out clean, defect, dynamic import, changed/missing/deleted resource and uncertain dependency cases. Compare competent existing dependency-aware test selection, the conservative union with cheap audit-only input collection, and the same union with full tracing, all shadowed by the exact current full suite. Separate setup, instrumentation and per-edit selection/run overhead; count actual unsafe missed checks/affected revisions, time to first true failure, mandatory checks, cost amortization across edits and final independently verified behavior. Full fallback on unknown/stale coverage; required full acceptance remains fixed. Reject any critical miss or no net benefit versus the mature selector.
- **E12 · Pinned ordinary edits versus structured rename with bounded fallback.** The fixture's revision-pinned exact hunks solved all 19 feasible cases and correctly abstained on all 6 mandatory refusals; structured rename solved 16, safely abstaining on the remainder. Refine E12/#16 and #203/#211 with equal revision preconditions, identical real independently authored repository holdouts and live matched model/tool budget: competent exact-context edit versus a binding-aware structured proposal plus bounded ordinary fallback on unsupported cases. Include imports, reflection, exports, name collisions, stale edits and out-of-scope writes, using independently checked bindings and protected behavior rather than text agreement. Count total agent preparation, resolver setup and execution, repair/fallback, verification and end-to-end costs, keeping setup separate from repeated-run costs; count all refusals and unsafe effects. Neither arm may publish stale/ambiguous/unverified writes. Reject if the structured addition fails to improve successful verified work or net cost without compromising safety; no automatic rename adoption.
- **E17 · Receipt-validated salvage against ordinary incremental caching.** The small local fixtures retained correct completed artifacts with 62.5% fewer rebuilds than restart but no consistent time benefit; syntax-only salvage was an intentionally weak comparator. Refine E17/#25 with independently authored expensive multi-file build/maintenance tasks, reproducible interruption points, dependency changes, missing inputs, coupled changes and unrelated human-owned edits. Compare full fresh build, a mature ordinary dependency-aware incremental cache and versioned dependency/receipt salvage under matched constraints and complete independent post-build acceptance, vary rebuild/validation cost and invalidation fraction prospectively. Measure validated retained work, correctness, receipt creation/storage, verification, recomputation, integration and complete wall/usage cost where observable. Preserve human edits, reject unknown/untrusted receipts, keep ambiguous external effects blocked (no repeat), and reject any faulty retained artifact or no repeatable net crossover over a strong cache. No runtime recovery activation.

## Offline-pilot follow-up refinements (2027-01-01, batch 4)

[Observed pilots and limitations](../../sources/research/offlinePilotFollowUpsBatch420270101.md) (S270101102149N01) · [Scoped task](../../collaboration/tasks/task270101102149.json). These are **proposed/unrun follow-up comparisons**, not a status change, trial authorization, deployment or new default. E17 and E18/E19/E22/E28 negative evidence is linked in the source note without new comparisons. Standalone tests and retrieval proxies are not live G1 or whole-agent performance or usage evidence. Q001/P001 remain deferred; P002 is limited to accessible authorized existing redacted trace measurement. Require separately authorized trial scope/resources, eligible pinned inputs, independently frozen acceptance and predeclared design.

- **E02 · Direct caller context with complete accounting.** The pilot's three synthetic arms all passed 172/172 grouped cases; direct caller used 4,858 B of packet plus voluntarily logged source versus 5,414 B required-only or 7,249 B equal-byte neighbor, but this omits possible source and tool reads and is not a token measurement. Refine the existing E02 comparison (not a new packet family): repeat paired matched arms on independently held-out real cross-module maintenance tasks, including correct, absent/misleading and dynamic caller bindings. Hold required context, source access, packet controls, model/effort and acceptance fixed. Use identical transparent comprehensive source/terminal/tool input-output accounting with prospectively tested coverage; distinguish incomplete observation from zero and charge logging itself, selection/binding/packet construction, every request and retry, verification and later change. Measure actual input/output tokens, cache/usage only where exposed. Require equal independently verified final and later behavior and net reduction in complete resource cost against strong controls; if accounting cannot discriminate or benefit disappears, retain the simpler baseline. No automatic caller prefill.
- **E10 · Typed observation receipts during mandatory checks.** On real package snapshots and authored changes, strong static + explicit manifest selected 72/420 checks and missed 0/21 failures; conservative audit union selected 81 with higher replay cost. A post-hoc typed directory-membership/content ablation selected 64 and missed none, but standalone audit setup erased savings over 21 revisions. Refine batch-three E10 with new independently frozen real-source holdouts and strongest static/manifest comparator, untyped audit and cheap typed dependency receipts (content opens, directory membership/listing, metadata/stat, existence, import/lookup and negative-path observations) piggybacked on already mandatory checks. Include content-only and metadata-only edits, membership changes, resource appearance/disappearance, rename/deletion, unresolved dynamic paths, stale/missing/unknown instrumentation; force conservative fallback when uncertain. Shadow selections against the exact current full suite and keep complete final acceptance mandatory. Account for instrumentation perturbation and costs, setup/refresh/receipt validation, actual selected execution, failure latency and amortization over measured edit horizon; distinguish replay estimates. Require no critical missed failure and measured net benefit over strong static manifests, otherwise reject. Do not relax checks or adopt runtime policy.

## Offline-pilot follow-up refinements (2027-01-01, batch 5)

[Observed pilots and limitations](../../sources/research/offlinePilotFollowUpsBatch520270101.md) (S270101103640N01) · [Scoped task](../../collaboration/tasks/task270101103640.json). These are **proposed/unrun follow-up comparisons** under existing families, not changes to trial status, trial authorization, deployment or a new default. E13 and E16 evidence is linked in the source note without new comparisons. These bounded live-agent and executable fixture pilots do not establish actual G1 or generalized agent performance/usage. Q001/P001 remain deferred; P002 is limited to existing accessible authorized redacted trace measurement. Require separately authorized scope/resources, eligible pinned inputs, prospectively frozen design and independent acceptance.

- **E07 · Invariant sharing under common versus divergent future changes.** Both matched synthetic agent arms accepted every Stage 1 and Stage 2 endpoint check. The local-start agent migrated four policy copies to a shared owner; pre-shared start had 66 vs 126 total changed lines, but the initial architectures differed in size and voluntary helper reads favored local; no complete cost advantage is established. Refine E07/#17 (not a new complexity or discovery metric): prospectively freeze common-rule and legitimately channel-specific evolving contracts in equivalent idiomatic real-source projects. Compare a pre-centralized shared policy with explicit extension points, appropriate retained independent local behavior and on-demand shared ownership at the first demonstrated common change. Multiple paired fresh agents, equal scope, budget, access, model/effort and independently verified baseline, intermediate, final and retained later behavior. Where practical balance irrelevant size/complexity; charge initial creation, migration, interface coupling, later edits, complete read/usage when observable, verification and repairs. Substantive local exceptions remain valid, not forced into sharing. Require repeatable lower verified whole-horizon cost at equal behavior and report interaction with contract divergence; reject sharing or migration that brings regressions, new inappropriate coupling or no net advantage. No default or automatic refactor.
- **E14 · Equal-budget contract-informed early seam samples.** On authored executable boundary cases, early probes halved discarded payload builds (24 to 12 per workload size), but missed 12 of 24 total incompatibilities until full integration (edge-only cases) and lacked a consistent aggregate end-to-end timing win. Refine E14/#19 and #80 by prospectively freezing independently held-out real integration contracts with common and rare/edge-only incompatible inputs, valid and misleading risk hints, and unchanged dependency-first control. Compare ordinary minimal real vertical smoke sample with a contract-informed edge-covering real sample at the same bounded probe budget, using only pre-probe contract information and no fault labels. Match prerequisites, final obligations and protected behavior, model/tools and acceptance. Measure early incompatibility recall before costly downstream work, spurious alarms, failures missed until full integration, discarded builds/repair, sampling construction/setup, probe execution and complete final verification cost and wall time. Retain required full acceptance on the final actual integrated state; a passing sample is never certification. Require demonstrated net cost reduction against a strong equal-budget smoke probe/ordinary ordering without protected regressions. No automatic probe adoption or general risk ranking.

## Offline-pilot follow-up refinements (2027-01-01, batch 6)

[Observed pilots and limitations](../../sources/research/offlinePilotFollowUpsBatch620270101.md) (S270101105737N01) · [Scoped task](../../collaboration/tasks/task270101105737.json). These are **proposed/unrun follow-up comparisons** within existing experiment families, not changes to trial status, authorization, deployment or defaults. Eleven other completed family observations and E23’s incomplete adaptive escalation test are recorded in the source note without duplicate comparisons. Standalone evidence and bounded actual model comparisons do not establish G1 behavior, generalized performance, or actual account/model usage. Q001/P001 remain deferred; P002 is limited to accessible existing authorized redacted trace measurement. Require independently authorized scope/resources, eligible pinned inputs, prospective comparison design and independent acceptance.

- **E25 · Material-change projection for affected instruction pins.** Pilot closure found all 152 material alerts while inspecting 88.1% fewer documents than full, but propagated 40 cosmetic alerts. Refine E25/#50: on prospectively frozen held-out actual versioned instructions and affected dependencies, compare strong exact-byte affected-reference screening with typed semantic-projection change screening (only known parsed fields, pin parser/contract/version and provenance). Include cosmetic whitespace/format, materially changed literals and relationships, condition/scope/authority/revision updates, generated/unknown/unparseable records, conflicting valid specializations and stale pins. For unsupported/unknown projections fall back to exact affected screening and independent adjudication; never designate an ambiguous material change cosmetic, rewrite normative policy, or waive checks/approvals. Measure independent material misses and avoidable alerts, projection/maintenance/refresh and review cost. Require no new protected miss and repeatable net reduction at equal scope/verification; otherwise retain exact pins.
- **E32 · Incomplete action-alternative discovery before clarification gating.** With idealized enumerated alternatives, materiality gating retained 64/64 accepted outcomes with 16 rather than 40 source-first questions; known-option completeness is the key untested premise. Refine E32/#58/#323 (not answer-omission or E15 obligation extraction): independently freeze held-out real-source task requests, pre-answer possible actions/permission states and evaluator-held intents. Compare competent source-first clarification, materiality gating on ordinarily extracted alternatives, and same gate with bounded independent alternative completeness/unknown check. Inject credible missed consequential option, spurious option, stale source and incomplete/ambiguous extraction while preserving authoritative source and mandatory approval scope. Ask or hold affected choice if completeness is unknown and material; never treat no observed alternative as proof of authority. Measure independent action correctness, missed consequential ambiguity, avoidable questions and false holds, actual source/second-review/turn/rework costs, separately authorized user-burden evidence only. Reject unauthorized action, protected regression, or no complete cost benefit.
- **E34 · Closure reserves under imperfect work bounds.** A protected reserve completed 56/56 feasible instrumented cores plus verified optional improvements under declared conservative bounds; static 41, feedback without reserve 36, so bound error and operation width are critical open conditions. Refine E34/#61/#73 under matched independently enforced total work/time caps: fixed conservative closure reserve vs updated upper-bound estimate with explicitly charged calibration and last independently verified checkpoint fallback. Prospectively freeze mixed actual task costs, correlated underestimated estimates, shocks, noninterruptible action widths, known infeasible cases and last-safe handoff; include reserve integrity, late/partial outputs and unknown effects, never extend cap or treat an estimated balance as available authority. Count complete and verified partial on-time work, missed required/verification/handoff, actual cap/unknown exposure and total reserve/controller/checkpoint/rework cost. Keep simpler fixed reserve unless calibrated version yields repeatable verified benefit without critical miss; unknown cost cannot authorize unsafe action.
- **E37 · Footprint acquisition and declaration trust.** Typed directional preflight found 20/25 incompatible actual merges vs five with textual overlap; every five missed case traced to wrong declarations and ten compatible pairs were flagged. Refine E37/#74 to isolate footprint quality: same independently frozen real-source pair and exact initial diff/strong text baseline, compare declaration-only typed read/rely-write footprints with independently acquired compiler/manifest/resolved-source or observed dependency evidence, recording measured completeness and unknown fallback. Include disjoint semantic conflicts, compatible overlaps/shared reads, false or stale declarations, dynamic and absent edges and overlapping invariants. Don't assume absence of extracted edge proves independence or waive combined checks. Measure protected semantic misses and unnecessary holds, footprint acquisition/validation/review/rework cost and retained parallel work; reject if critical miss, false holds erase gains or no complete cost benefit. Keep full verified integrated acceptance and actual branch ownership.
- **E38 · Bounded adaptive timing repeat at the same error criterion.** Seven repeated paired timings eliminated five false promotions from single timings in two local repetitions, but cost roughly 6.5–6.9× the one-pair timing. Refine E38/#82: prospectively freeze independently correct real candidates, workload families, noisy/null/near-margin and true effect cases, matched blocked timing layout and error threshold. Compare fixed seven independent matched pairs vs a bounded pre-registered sequential repeat/stop rule that must abstain at cap (not repeat until a favorable result). Use independent locked held-out repeated confirmation, retain guardrail and protected correctness checks, and separate all setup/warmup/measurement/reviewer costs. Measure false promotion, false rejection/holds, uncertainty and total timing/verification cost under variance; reject protected regression, increased false promotion beyond predeclared bound, or no demonstrated total savings. No default benchmark rule or performance claim adopted.
- **E40 · Routine coverage reserve within a critical sentinel budget.** At equal 20 calls, strict repeated critical sentinels reduced critical false promotions 59→12 vs strict uniform but missed more ordinary format/rare faults. Refine E40/#88 using newly frozen independent compatible and incompatible version/caller holdouts on matched eligible routes, fixed call/resource cap and same complete final acceptance. Compare strongest strict uniform, current protected critical repetition allocation, and a prospectively declared critical repetition floor plus rotating ordinary/fresh coverage reserve (not chosen from observed holdout outcomes). Include rare critical and routine faults, negative flips/compatible additions and right outputs under changed schemas. Measure critical and ordinary false pass/hold, per-family detection/latency/coverage and all run/review cost; reject any critical regression beyond predeclared criterion, protected regression, or no net detection gain at equal cost. Passing screen never authorizes upgrade or substitutes full independent acceptance.


## Standalone follow-up results and held escalation (2027-01-01, batch 7)

[Measured results, limitations and comparison disposition](../../sources/research/offlinePilotFollowUpsBatch720270101.md) (S270101111606N01) · [Scoped task](../../collaboration/tasks/task270101111606.json).

Of the 19 previously listed offline follow-ups, **15 were exercised at bounded standalone scope in this batch**, and two were already addressed by earlier standalone work (E10 broad selector and E17 stronger cache). Ceiling-resistant effort and actual usage (E01) and complete caller-context accounting (E02) remain open at their intended scope.  The new E04/E30 executable local process trace is not an actual model trace. In total there are 56 completed standalone pilots and still 41 of 42 complete first-pass families; #42 (E23) remains incomplete. See the linked evidence for numerical outcomes and limits. No duplicate proposals, changes to official G1 trial states, provider comparisons, implementation, defaults or authorization follow.

**E23 remains queued under its existing ID, incomplete and deferred until explicit owner release of the higher-tier-model hold.** The earlier denied route did not execute and yields no model-quality result; none of the four admitted route arms triggered the prospective escalation gate. No higher-tier route ran in this batch. Other prior pilot limitations checked were not attributable to higher-route admission. Q001/P001 remain deferred; P002 remains restricted to existing accessible authorized redacted trace measurement.


## Granular standalone comparison triage and pilots (2027-01-01, batch 8)

[Per-lead disposition and deduplicated queue](../../sources/research/granularComparisonTriage20270101.md) (S270101192835N02) · [Measured standalone evidence](../../sources/research/offlinePilotGranularBatch820270101.md) (S270101192835N01) · [Task receipt](../../collaboration/tasks/task270101192835.json).

Audited all **365** granular entries against prior pilot evidence. 20 covered at prior bounded scope, 141 overlapping with untested distinctions, 167 runnable candidates and 37 blocked; 185 campaign groupings preserve independent facets. 17 bounded comparisons were exercised in this batch; see the pinned evidence and limitations. 73 standalone pilots are complete overall. Keep the existing lead and E identifiers; the triage groups overlapping standalone proposals without deleting or rewriting historic entries or closing official trials. Prioritize distinct, actionable comparisons by potential decision impact and input availability; do not re-run a comparison with the same answered discriminator without a new reason or claim broad effectiveness from a local fixture.

### Bounded follow-up refinements warranted by this batch

- **E22/E08 · #475 — Cheap guard augmentation before full statement slicing.** All ten additional exact evidence bundles over symbol windows in the bounded pilot involved distant early exits. Compare ordinary symbol windows, a bounded AST early-exit guard/direct controlling-condition augmentation, and full statement slices at an equal serialized cap on independently frozen real-source held-out cases (control-flow positive and misleading guard, branch joins, callbacks, unknown dynamic edges, edit invalidation). Track independent downstream repair and required evidence, false additions, actual retrieval/build/refresh and total cost. Prefer ordinary windows if the targeted cue adds no net benefit; prefer cheap guard augmentation over full slicing if tied. This isolates granularity from prior direct-source retrieval and graph ranking.
- **E08 · #148/#376 — Qualify completeness receipts against equal-population corruption.** The measured receipt covered missing records/events and convergence, but not same-count wrong-row substitutions or a shared extractor error. Compare authoritative independent enumeration against count-only and independently derived membership/version/identity witnesses with a fail-closed fallback. Use held-out actual backend fixtures with omission, replacement of an equally sized distinct record, duplicate, wrong identity/revision, shared extraction omission and inaccessible source. Measure complete acquisition/false absence, unknown fidelity, actual acquisition and maintenance costs including fallback. No missing or unsupported claim treated as absent; reject any false assurance. This is a refinement of the existing population-completeness comparison, not a new lead or a broad trial approval.

E23 remains incomplete and held until explicit owner release of the higher-model restriction. E01/E02 need complete accounting; Q001/P001 remain deferred, P002 existing redacted traces only. No new higher-model/provider calls, runtime trials, product defaults or additional spending follow from this record.


## Granular standalone continuation (2027-01-01, batch 9)

[Verified pilot evidence and limitations](../../sources/research/offlinePilotGranularBatch920270101.md) (S270101195135N01) · [Remaining candidate groups and specific residual facets](../../sources/research/granularQueueDispositionBatch920270101.md) (S270101195135N02) · [Scoped task](../../collaboration/tasks/task270101195135.json).

Completed 108 further bounded standalone pilots (#75–#182), 181 total. Of 291 previously eligible candidate lead entries, 137 now have a direct batch-nine bounded pilot; both queued #148/#376 and #475 refinements exercised. 154 entries in 87 candidate campaign groups remain without a direct batch-nine result, plus materially distinct untested facets of exercised entries. The groups are not an experiment count; consult the individual evidence and avoid duplicated variants. Retain all 37 prior blocked lead entries, original E IDs and official trial states. Do not adopt defaults from these local results. No new distinct E proposals were necessary: next comparisons are represented by the explicit retained queue and residual refinements.

**E23 remains incomplete and deferred until explicit owner release of higher-tier hold.** No higher-tier model/provider call or actual G1 trial executed. E01/E02 require complete actual accounting; Q001/P001 deferred; P002 existing accessible authorized redacted traces only. No implementation or release follows.


## Granular standalone continuation (2027-01-01, batch 10)

[Verified pilot evidence](../../sources/research/offlinePilotGranularBatch1020270101.md) (S270101202320N01) · [Remaining entries and residual conditions](../../sources/research/granularQueueDispositionBatch1020270101.md) (S270101202320N02) · [Scoped task](../../collaboration/tasks/task270101202320.json).

Completed 73 bounded standalone comparisons (#183–#255), 254 total. 67 prior entries received direct bounded evidence. 87 entries in 47 prior campaign groups remain, with distinct residual conditions in the disposition. Prior dispositions and official trial states remain in force. E23 is held. E01/E02 require actual accounting. Q001/P001 remain deferred. P002 permits existing accessible authorized redacted traces only.


## Granular standalone continuation (2027-01-01, batch 11)

[Verified pilot evidence](../../sources/research/offlinePilotGranularBatch1120270101.md) (S270101205353N01) · [Remaining entries and residual conditions](../../sources/research/granularQueueDispositionBatch1120270101.md) (S270101205353N02) · [Scoped task](../../collaboration/tasks/task270101205353.json).

Completed 28 bounded standalone comparisons (#256–#283), 282 total. 29 prior entries received direct bounded evidence. 58 entries in 36 prior campaign groups remain, with distinct residual conditions in the disposition. Prior dispositions and official trial states remain in force. E23 is held. E01/E02 require actual accounting. Q001/P001 remain deferred. P002 permits existing accessible authorized redacted traces only.
