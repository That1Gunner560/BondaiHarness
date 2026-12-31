# Reuse verified harness behavior without hiding adapter differences

[High-priority lead #184](https://github.com/That1Gunner560/BondaiHarness/issues/184) · 2026-12-31 · Task261231194316 · Owner scout · Base `42edb41bb54b3b60f26ef313c35b8f56884bf6d5`

**Decision.** Test adapter fidelity before comparing harness variants. If the bridge changes what an agent can see, do or receive credit for, the comparison measures the bridge as well as the harness.

[General Agent Evaluation](https://arxiv.org/abs/2602.22953) presents a common evaluation protocol across architectures and benchmarks. It reports differences that vary with the model and task. [A GUI environment study](https://arxiv.org/abs/2611.23946) separates reward, data and feature coverage and finds that evaluation weighting can change conclusions. Its setting is GUI training. [Oathkeeper](https://www.usenix.org/system/files/osdi22-lou-demystifying.pdf) derives candidate semantic rules by comparing regression traces on faulty and fixed versions of distributed systems. The [specialization pointer](https://arxiv.org/abs/2610.28380) was inaccessible. Inheritance and multi-step proposal planning below are unverified design choices.

## Method matrix · E20/E40

| Mechanism | Minimal comparison | Rejection condition or limit |
| --- | --- | --- |
| Shared behavior with narrow extensions | Compare a fixed base plus one replaceable strategy with a separately rebuilt candidate. Keep accounting, authority, event identity, verification and recovery outside strategy overrides. | Run the same contract cases on every variant. Inheritance alone cannot certify that an override preserves behavior. Include migration and retest cost. |
| Native benchmark adapter | Translate task setup, observations, calls, results, timeouts, completion and usage through a typed interface. Run the same deterministic action script natively and through the adapter. | Reject hidden hints, altered permission, reordered effects, different retry semantics or divergent final state. Declare unsupported capabilities explicitly. Measure translation time and extra context. |
| Environment simplification | Vary one axis at a time — which valid paths receive credit, which relevant and distracting records are present, and which operations exist. Recheck selected candidates in the original environment. | Keep alternative valid paths and negative controls. Track task-weighted and family-weighted results. A reversal after restoring the full setting rules out a general improvement claim. |
| Multi-step proposal planning | Compare a direct next edit with forecasting a short sequence and executing only the first ranked change. Replan from the observed result. | Charge rejected plans and evaluation calls. Compare independently verified gains per total budget. A forecast is never a test result. |
| Regression-derived monitors | Compare a known-bad and fixed execution with the same inputs. Infer candidate event relationships. Check them on independent good variants and unrelated failures before any enforcement. | Measure false alarms, missed violations, observation coverage and overhead. A rule tied to one incidental event order stays advisory. |

**Fixture.** A tool verifies revision A. The workspace changes to B before publication. A stale receipt must not certify B. A legitimate implementation may run independent checks in either order. The adapter must preserve subject revision, result identity and final workspace state. A monitor that rejects a legal reordering or accepts the stale receipt fails. Remove an event from the log as a separate control. Incomplete coverage should produce an unresolved check.

Start with the adapter comparison and this fixture. If the provider hides the necessary state, report observable outcomes separately and withhold a parity claim. Only after equivalence is established should specialized strategies be compared against the same base under equal cost. This refines #44, #88, #162 and #168. It does not authorize a production monitor.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Transfer to Bonsai requires local evidence. The external read cap was reached. The follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 4/4 including repeats and failed attempts, follow-up rounds 1/1. Earlier discovery usage recorded separately in the issue.

remainingWork: Pin the native reference and permitted adapter surface, identify missing event fields and verify parity on final state as well as score.

experimentProposals: [Experiment E20/E40](../../docs/experiments/backlog.md#e20e40--research-lead-184) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
