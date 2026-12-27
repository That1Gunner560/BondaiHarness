# E10 methods — conservative intermediate regression-test selection

**Status:** Independent owner review pending; methods-only archival of
previous separately authorized bounded preparation. No official local trial,
new retrieval, allocation, product adoption, backlog or prior-note change.

**Pinned context:** [main 3d85dbc0](https://github.com/That1Gunner560/BondaiHarness/tree/3d85dbc0aa30594290750a8e1102e6551848ec05),
[issue #21](https://github.com/That1Gunner560/BondaiHarness/issues/21), [claim 15bb9c99](https://github.com/That1Gunner560/BondaiHarness/tree/15bb9c997fc1a0bfc2232da8950a61c8e796c3ad)
and [issue receipt](https://github.com/That1Gunner560/BondaiHarness/issues/21#issuecomment-8111874360).
Relevant decisions: D243359284510N02–N03, D297162547456N01 and
D860017756807N02; Q001 remains open. Existing
[experiment backlog](https://github.com/That1Gunner560/BondaiHarness/blob/3d85dbc0aa30594290750a8e1102e6551848ec05/docs/experiments/backlog.md)
and [trial template](https://github.com/That1Gunner560/BondaiHarness/blob/3d85dbc0aa30594290750a8e1102e6551848ec05/docs/experiments/trialTemplate.md)
are unchanged. This archive preserves the distinct topic and its prior
method evidence in a consolidated review package, not new investigation.

## Recommended first comparison

Use changed tests, direct path/module ownership, mandatory protected-
invariant checks and previously failing or unknown tests as the inexpensive
changed-file baseline. It is not complete safety evidence: an edited
callee may break unmodified callers, or configuration/resources may matter.

Compare with a conservative union of reverse transitive executable
dependency closure and prior observed per-test file/resource dependencies.
Initially use coarse target/crate/module units; always include changed
tests and test inputs, mandatory critical checks, previous failures and
unknowns. Never subtract static candidates because dynamic observation did
not cover them. Record each test's last valid execution revision, exact
input digests, graph version, environment/toolchain and test identity.
A skip compares with that last valid execution, not merely the previous
commit. The existing obligation/requirement graph is not an executable
dependency map; establish actual edges before relying on it.

Fall back to all required/full checks if prior evidence or inventory is
missing/stale, impact is uncertain (including dynamic dispatch, resources,
cross-language calls, new/deleted/renamed files), global build/toolchain/
test runner/evaluator settings change, or shared-state/order/environment
assumptions fail. Any selector/collector failure must cause more
verification, never acceptance. Scheduled full refresh is additional
insurance, not a substitute for immediate fallback. A targeted pass is
provisional; all current exact-snapshot required checks and independent
acceptance remain mandatory.

## Previously inspected primary methods

- [Gligoric, Eloussi and Marinov, ISSTA 2015](https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf):
  dynamic file/resource observations and checksum changes, including
  collection and execution overhead. Java/JUnit results and proof
  limitations do not establish safety or speed on Rust/Windows.
- [Vasic et al., ESEC/FSE 2017](https://users.ece.utexas.edu/~gligoric/papers/VasicETAL17EkstaziSharp.pdf):
  coarse module dependency selection vs finer instrumentation; granularity,
  missing edges and measurement cost are workload dependent.
- [Shi et al., ISSTA 2015](https://mir.cs.illinois.edu/marinov/publications/ShiETAL15ReductionSelection.pdf):
  change-related faults include faults made reachable by a change;
  whole-program random mutants alone are a misleading selection measure.
  Permanent reduction differs from provisional regression selection.
- [Microsoft, Test Impact Analysis](https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops):
  full fallback, periodic refresh and shadow comparison; documented
  unsupported environments limit generalization. This is a precedent,
  not a recommendation to adopt that product.

## Prospective shadow comparison (unrun)

Freeze previous exact validated snapshot, later candidate revision, test
inventory, criticality, runner and independent all-test evaluator. Select
using only available prior evidence. Compare changed-file/direct ownership,
coarse reverse-dependency closure plus observed resources and full fallback,
and all required tests, on paired held-out historical changes and
change-related semantic/resource/configuration/cross-seam faults. Initially
run the independent full suite at every sampled revision. Use isolated
equivalent fresh instances; parallel execution only if shared resource,
cache and order contamination are excluded, otherwise randomize matched
order. Report cases even full tests cannot detect as evaluator blindness,
not selector success or a selector miss; separate flaky/unknown outcomes.

Measure time to first independently confirmed new failure, missed failing
test IDs, fault cases for which all revealing tests were omitted, missed
critical failures, total collection/update/setup/verification and repair
cost, fallback reasons, actual elapsed/CPU effort and uncertainty. Charge
mandatory final full checks in net cost. Report no-failure times as
censored and all failed/inconclusive evidence; never use later failure
names to tune the preceding selection. Reject a missed protected critical
failure, weakened verification, untrustworthy map, or no net gain against
simple ownership. Inconclusive evidence preserves full checks.

```text
researchStatus: experimentRequired
stopReason: Conservative selector, full fallback and independent fault-based shadow comparison identified; efficacy needs E10.
budgetUsed: Earlier separately authorized bounded preparation: four selected primary reads (three research papers and one official product document), one batched follow-up retrieval; exact source-fetch/token and cumulative limit status unknown; no new retrieval, official trial or allocation.
remainingWork: Owner review, Q001 and separately authorized matched held-out E10 replay with actual executable dependency map.
experimentProposals: Existing E10 refinement only, proposed/unrun; no backlog mutation.
followUpLeads: none.
allocationRequests: none; local comparative evidence is needed.
```
