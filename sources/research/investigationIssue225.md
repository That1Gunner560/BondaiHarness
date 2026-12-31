# #225 | Stop diagnosis when the safe action is already determined
Task261231023610. Normal. Usefulness: 5/10 (typical actionable design distinction; no measured Bonsai gain).

External decision: distinguish “which cause is true?” from “must we distinguish these causes to choose a safe next step?” [Javdani et al.](https://proceedings.mlr.press/v33/javdani14.html) treat active diagnosis as identifying one decision region containing every observation-compatible hypothesis. Regions may overlap. This is stronger than picking the likeliest cause but weaker than naming the exact cause. The authors demonstrate comparison learning and robot localization, not coding-agent repair. Do not import their guarantee into an open-world hypothesis list. A Bonsai manager could stop investigative probes only if every surviving cause permits the same independently checked, useful, reversible action. “Do nothing” must not trivially satisfy the rule. If coverage, probe validity, or safe action is unknown, abstain; the rule is not permission to execute the action.

[Nopol](https://arxiv.org/abs/1811.04211) uses test-time conditional values to localize candidate Java repairs with a revealing failing test plus passing tests; a test-suite-compatible change is not proof of the root cause. [DeclareDesign](https://declaredesign.org/) describes specifying worlds, inquiry, data and answer strategy, then simulating operating properties before fielding a design. Simulated power is conditional on those worlds, not evidence Bonsai performs better.

Method matrix below: each row gives evidence, integration/limitation, baseline → proposed acceptance test. “Inferred” means a proposed transfer or design derivative, not a reported finding. G0 can record predictions; replay, instrumentation, sandbox or verifier access must be established separately, not assumed of G1.

1. Distinguishing probes: decision-region model; G0 declare outcome predictions, including unknown. First available probe → fewer probes to independently admissible action without more wrong stops.
2. Counterfactual branch: Nopol; isolated test runner, deterministic replay, restricted conditional faults. Unmodified replay → changed condition alters expected witness while held-out checks still pass; not proof that a patch is correct.
3. Non-discriminating probes: inferred; G0 prediction table. First available probe → reject probes with identical outcomes across all live hypotheses unless they separately verify safety; fewer wasted calls with no additional errors. Identical predicted outcomes are not proof of true equivalence.
4. Shared-safe-action stop: decision regions; G0 recording plus independent adjudicator. Exact-cause stopping → same admissible progress action for all surviving hypotheses with fewer calls; novel or unsupported cause must produce abstention.
5. Preflight design simulation: DeclareDesign; offline, prespecified plausible worlds. Unsimulated fixed design → distinguishes null from prespecified meaningful benefit under declared error/power bounds; a simulation does not validate the real environment.
6. Implementation fault versus incomplete proof contract: external evidence unverified; formal verifier and labelled cases required. Single failure bucket → distinguish both classes on held-out cases without treating an unresolved proof as a bug.
7. Static-alarm path feasibility: unverified; needs independent checker with matching execution semantics. Unfiltered warnings → fewer false alarms without suppressing any independently confirmed feasible case; timeout is unknown.
8. Reach newly changed paths: unverified; needs coverage oracle and generator. Ordinary existing tests → additional held-out changed paths exercised at equal cost; reachability alone does not imply fault detection.
9. Minimize failing inputs: not a new decision here; source unverified this pass; deterministic witness needed. Original failure → smaller input retaining identical failure fingerprint, not merely any failure.
10. Calibrate exclusions: inferred, not externally validated; labelled cause/outcome fixtures. Hard-coded deterministic exclusion → lower false exclusions on held-out cases; uncertain or flaky observations eliminate nothing.
11. Vary fault distributions: inferred from design preflight, not a robustness theorem. One prior → repeat on balanced, skewed, and missing-cause families, record worst-case wrong stops and abstentions, not just mean cost.
12. Route by probe observability: inferred; G0 capability table, external verifier when available. Universal probe → reduce calls without masking independently labelled fault classes; “not observable” is not “passed.”

Bounded proposed E: pair the same 24 adjudicated diagnostic fixtures under fixed cost limits, with the same hypothesis list and probe menu; compare exact-cause versus shared-action stopping with identical probe order, then ablate non-discriminating probes separately. Include indistinguishable causes with a shared action, overlapping but not universal actions, a deceptive out-of-list cause, and inconclusive replay. Require no extra unsafe choices, no decrease in independently adjudicated useful actions, abstention on unsupported cases, and fewer median probes to a valid action (report costs and abstentions across all cases). Small pilot for falsification, not a safety guarantee. No trials, adoption, implementation or spend.

Pointer coverage: decision regions, Nopol and DeclareDesign verified at source. The 2506.10322 pointer was requested but not assessed; the Klein volume, PMC paper, Imperial seminar, Crinkle, 2603.14094 and 2608.28795 were not inspected. No claim of primary validation for the unmatched methods.

researchStatus: experimentRequired
stopReason: External question answered narrowly; transfer, correctness and savings require controlled local tests.
budgetUsed: 4/4 external retrieval requests in one batch (3 assessed, 1 not assessed); 0/1 follow-up rounds; 4,000 estimated-token envelope, actual usage unknown. Separately: 1 internal GitHub issue read.
remainingWork: Local comparison, calibration and fixture validation; no evidence claim for unreviewed pointers.
experimentProposals: E13/E08 proposed refinement, unrun paired decision-region stopping comparison with a separate probe-filter ablation; no execution authorized.
followUpLeads: None.
allocationRequests: None.
