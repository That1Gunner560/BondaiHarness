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
