# #276: Judge a changed API trace by what happens to its caller

Task261231030530. Research only; no instrumentation, trial, live API call or repository write.

**Decision.** When a dependency changes, do not equate “client tests pass” with “caller behavior preserved,” or “trace differs” with “caller broken.” Use the observed boundary difference to nominate a candidate, then distinguish a handled difference, a caller-visible failure and an unknown outcome. This adds a runtime check distinct from #99’s API design conventions and #70’s compiler diagnostics.

**Primary evidence.** [Monce et al., ICSME 2025](https://arxiv.org/abs/2507.20814) recorded call sequences, values and exceptions at Java client–library boundaries while existing client tests ran. Comparing snapshots across versions caught seeded behavioral changes missed by ordinary client assertions. The study is preliminary, uses artificial changes and observes only exercised paths. An exact historical output is not a specification. [Kechagia et al., ISSTA 2019](https://discovery.ucl.ac.uk/id/eprint/10074719/) combined static exception-propagation analysis with test evidence in 21 Java applications. Many observed exceptions were both unhandled and undocumented at the client. A statically possible path is not an observed caller failure, and that study is about Java client misuse, not version-induced regressions. The combination below is an inference, not a result reported by either paper.

**Scope and operational cost.** Start with a local, deterministic mock adapter, synthetic inputs and ordinary typed outcomes. Bind the receipt to caller/version, dependency/version, call site and observation boundary; omit raw secrets, user content and unstable identifiers. Compare the same authorized input, not a fresh random model output. A hosted model may expose an SDK exception and observable final result but not provider internals; mark internal propagation unknown. Do not retry paid requests, replay side effects, or infer an undocumented global contract.

**Proposed comparison, unrun.** Pair unchanged caller tests across matched local adapter revisions. Compare assertions alone, boundary differences alone, and boundary differences plus observed terminal caller outcome. Include a caller that recovers from an ordinary adapter exception, a caller which surfaces it, a benign nondeterministic field and an unexercised path. Prelabel intended behavior independently. Measure confirmed material caller regressions discovered, harmless differences incorrectly escalated, unknowns, trace overhead and review minutes. Preserve mandatory checks regardless. Prefer the extra capture only if it finds missed material changes without consuming the review budget on harmless differences.

researchStatus: experimentRequired
stopReason: Both primary mechanisms verified at abstract level; the incremental decision changes what evidence is needed before escalation, and local effects require comparison.
budgetUsed: Two external primary-source retrievals in one batch, zero failures, repeats or follow-up rounds. Internal issue and two adjacent report excerpts checked separately. Estimated allowance 4,000 tokens; actual usage unknown.
remainingWork: Confirm a deterministic local adapter, supported observation boundary and privacy-preserving capture policy before any separately authorized trial.
experimentProposals: E10 companion comparing ordinary assertions, boundary deltas and caller-outcome-confirmed deltas at matched review cost; proposed/unrun.
followUpLeads: None requested.
allocationRequests: None.
