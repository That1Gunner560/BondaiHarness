# Issue 18 — fault-localization evidence before model diagnosis

**Status:** Methods recommendation and archival synthetic preparation evidence
only; owner review pending. No official Bonsai trial, measured model gain,
implementation, allocation, product/policy adoption or release is included.

**Scope:** [research lead #18](https://github.com/That1Gunner560/BondaiHarness/issues/18),
[published archival claim](https://github.com/That1Gunner560/BondaiHarness/tree/Task261226201250)
and [issue receipt](https://github.com/That1Gunner560/BondaiHarness/issues/18#issuecomment-8111603460).
This note preserves already inspected literature-method locators and a
separately authorized synthetic development-support calibration. It does not
run a new experiment or retrieve additional literature. The calibration is
not official Bonsai performance evidence.

**Pinned context:** [main 3d85dbc0](https://github.com/That1Gunner560/BondaiHarness/tree/3d85dbc0aa30594290750a8e1102e6551848ec05),
S008 blueprint §§6–7 and the existing [experiment backlog](https://github.com/That1Gunner560/BondaiHarness/blob/3d85dbc0aa30594290750a8e1102e6551848ec05/docs/experiments/backlog.md).
Relevant rules D243359284510N02–N03, D297162547456N01, D860017756807N02.
E02–E04 cover related but distinct caller-context, recurring diagnostic and
stall-recovery questions; their records and statuses remain unchanged. Q001
still requires a comparable baseline revision and independent evaluation
before local performance claims.

## Methods recommendation

Start with the actual reproducible failure, its closest relevant stack frame,
underlying cause chain when available, and the directly implicated source.
This is often informative without expensive additional evidence. If a wrapper
conceals the origin or a wrong-result assertion gives no useful source frame,
consider bounded differential line/function coverage from matched passing and
failing tests. Expose candidate groups, exact coverage counts, source revision,
missing evidence, ambiguities and ties; treat the result as a region to inspect,
not an automatic repair, proven cause or edit authority. Avoid repeatedly
editing the same nearest frame without a new observation.

For each executed candidate, define `ef` as the number of failing logical
tests covering that candidate, `ep` as passing logical tests covering it and
`F` as the number of failing logical tests. A conventional Ochiai-style score
is `ef / sqrt(F * (ef + ep))`. Retain exact rational squared values to group
true ties without incidental floating-point ordering. The score is a
correlation in this evidence set, not the probability that the location is
faulty. Unexecuted source and missing instrumentation do not justify
exoneration or forced ranking.

Minimum observations for the narrow method are a reproducible known failure
and comparative passing test on unchanged materialized source, with reliable
case identities, instrumentation and outcome provenance. The fixture refuses
differential ranking when either class is absent or coverage is missing, and
when repetitions disagree. With only one logical pass or fail, label any
ranking sparse and provisional. Two logical cases in each class and two
repetitions are only toy calibration criteria, not a general sufficiency or
statistical-confidence threshold. If evidence is unavailable, identical,
unstable or ambiguous, fall back to inspecting actual trace/cause, obtaining
an authorized cause-separating test or reproducing/minimizing the failure;
do not repeatedly issue speculative edits or invent confidence. Stop if
appropriate instrumentation or reproduction is not feasible, and escalate
only under the normal scope, authority and recovery controls. No new input
minimization technique was tested here.

## Previously inspected primary method pointers

- [Abreu, Zoeteweij and van Gemund, On the Accuracy of Spectrum-Based Fault
  Localization (2007)](https://doi.org/10.1109/TAICPART.2007.4344104), with
  [author-institution publication abstract](https://researchportal.ulisboa.pt/en/publications/on-the-accuracy-of-spectrum-based-fault-localization/).
  The study considers the quality and quantity of program execution spectra
  in diagnostic accuracy. Its benchmark setting and measured effects are
  not Bonsai data; the useful method implication is to retain evidence
  quantity and quality rather than treat score as a causal conclusion.
- [Leveraging Stack Traces for Spectrum-based Fault Localization in the
  Absence of Failing Tests, arXiv:2405.00565](https://arxiv.org/abs/2405.00565).
  The authors describe combining stack-trace information with coverage.
  This synthetic fixture does not implement their approach and deliberately
  abstains from differential ranking without reproducible failing and passing
  comparators. No external effect size or claim about performance without
  failing tests is imported into this note.

## Existing synthetic preparation calibration

The prior development-support fixture executed only fixed local Python
programs in fresh subprocesses. Two observations per logical test were
collected against the same source revision with instrumented line/function
sets, outcome and actual current exception traceback. Both methods used
exactly the same observations, which were validated and collapsed to one
logical test only when repeat outcome, result, coverage and stack agreed.
The stack baseline selected the nearest actual fixture frame per failed
logical test and recorded absent frames. It did not reconstruct hidden cause
chains, inspect dynamic state or add test probes; a stronger debugger could
perform those steps. The coverage comparator ranked only executed candidate
locations. The calibration was disclosed separately, not a concealed
or held-out evaluator.

**11/11 test methods passed** in the author run and a separate independent
rerun. The author evidence records **54 actual instrumented fixture process
invocations** (46 in group comparisons and eight extra real captures for
invalid/missing observation checks), **24 separate actual corrected-fixture
calibration invocations**, and **seven parser-only observation mutations**.
These are not 54 independent faults, 78 agent repairs or repeated official
Bonsai trials. Each of three known one-line corrections was made only in a
separate disposable fixture copy, then the same four logical tests were
rerun twice and all four passed; the original source remained unchanged.

| Synthetic case | Actual observation invocations | Stable logical pass/fail | Nearest fixture stack | Differential line candidates / top tie |
| --- | ---: | --- | --- | --- |
| Misleading wrapper | 8 | 2/2 | Wrapper line 16 only, not planted line 6 | 8 / **3**, lines 6, 15 and 16 tied |
| Direct exception | 8 | 2/2 | Correct planted line 21 | 3 / 1, same line 21 |
| Wrong-result assertion after fixture returns, same coverage | 8 | 2/2 | No fixture frame for either failure | 3 / **3**, all executed lines 26–28 tied, including planted 26 |
| Controlled unstable logical case | 10 | 2/2 stable; one unstable | Stable observed actual frames only | No differential ranking |
| No passing tests | 4 | 0/2 | Observed failure frame | No differential ranking |
| No failing tests | 4 | 2/0 | No failure frame | No differential ranking |
| Sparse | 4 | 1/1 | Observed failure frame | 3 / 1, **provisional** |
| Empty | 0 | 0/0 | None | No differential ranking |

The wrapper example's two observed functions also tie at the highest
function score. Coverage supplies a wider relevant evidence region but does
not differentiate the planted line from its downstream exception handling.
The direct case gives no unique gain over the stack baseline. The wrong-value
case exposes a source region where the stack baseline has none, but equal
execution paths give no discriminating line evidence. The unstable case
uses a controlled perturbation across repeat observations, not demonstrated
real nondeterministic flakiness. The invalid-data cases include missing,
duplicate, malformed and inconsistent observations and missing instrumentation;
validated absence is reported rather than guessed.

The principal eight-invocation groups took about 0.49–0.98 seconds to collect
on the author's controlled test host, including subprocess startup, tracing
and serialization. Both methods use the same instrumented data; no separate
uninstrumented baseline is measured. These elapsed observations do not
establish the incremental tracing overhead, repair time, model usage, agent
productivity, general codebase behavior or speed/cost improvement. The tiny
single-fault fixtures do not test real-world flakiness, multiple interacting
faults, external effects, dynamic dependencies, data/control-flow slicing or
native process containment.

## Smallest useful future comparison, not authorized here

If the owner wishes to pursue a later local trial after Q001 baseline
reconciliation, compare ordinary trace/cause inspection with optional
matched differential-coverage groups on the same held-out reproducible
failures. Freeze authorized source/workspace/checkpoint, permitted
instrumentation, baseline evidence, evaluator and resource caps. Include
failures with misleading wrappers, direct exceptions, identical execution
paths, absent passing/failing comparators, unstable outcomes, and faults
outside instrumented regions. Preserve all eligible outcomes, including
inconclusive ones; compare complete diagnostic paths and actual repairs,
not the best-scoring source candidate alone.

Measure actual test and instrumentation calls, collection overhead including
setup/reproduction and comparison with ordinary trace inspection, candidate
set sizes including ties, independently verified correction without protected
regressions, subsequent repair/rejection turns, human interventions and full
realized time/usage. Require independently verified outcomes and a bounded
stop/fallback on unresolvable evidence. A method that ranks the planted
location but does not improve repair correctness or burden, increases
unnecessary instrumentation, or causes protected regressions is not an
adoption result. If stack evidence already suffices, no additional
coverage collection is warranted merely to use the helper. Preserve the
ordinary trace route and hold unclear effects. A trial, implementation or
policy change requires its own reviewed claim/scope/authorization.

This is a bounded feasibility recommendation. The useful remaining question
is controlled local comparative evidence, not additional literature rounds;
no new experiment or backlog row is created here. E02–E04 remain separate,
and no lead disposition is changed by this archive.

```text
researchStatus: experimentRequired
stopReason: conditional trace-first/coverage-fallback method and existing synthetic calibration archived; actual diagnostic repair value and overhead require a controlled local comparison, owner review pending.
budgetUsed: prior primary-method source reads and separately authorized synthetic preparation; exact cumulative source/round/token counters and token-limit status unknown; no new source retrieval, model call, trial or allocation here; no claim of cumulative budget compliance.
remainingWork: independent owner review; Q001 comparable baseline and separately authorized resource-capped local diagnostic comparison if pursued.
experimentProposals: candidate trace baseline versus conditional differential coverage on identical held-out reproducible failures, proposed/unrun; no formal experiment ID/backlog change, E02–E04 untouched.
followUpLeads: none.
allocationRequests: none; remaining question requires local comparative evidence.
```
