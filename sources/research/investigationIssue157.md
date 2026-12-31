# #157: Separate measured usage from attributed task cost
Task261231042316 · high priority · bounded methods review

**Decision for comparison:** One physical attempt creates at most one reconciled consumption entry per resource dimension. A retry is a different attempt; a repeated receipt or a forked transcript is not. A shared verifier touching two tasks is measured once, then split by an explicit allocation policy or left unassigned. Keep unknown usage visible; counting an attempt is not measuring its tokens. Do not base enforcement on sampled or cardinality-limited display metrics. #61 studied budget feedback and #97 studied host admission; neither is a reconciliation contract.

**Primary evidence.** [OpenCost specification, foundational definitions](https://opencost.io/docs/specification/) separates provisioned allocation, usage and overhead; workload and idle costs partition asset costs. It is a cost-allocation model, not a way to infer subscription usage. [OpenTelemetry Metrics SDK, cardinality limits](https://opentelemetry.io/docs/specs/otel/metrics/sdk/#cardinality-limits) requires each measurement to appear in exactly one normal or overflow aggregator. This conserves an additive total, not its owner identity or the uniqueness of input events. The Kubernetes job-tracking pointer was opened but not used as evidence for receipt durability or provider behavior.

**Applicability and regression fixtures.** “Candidate” below means a Bonsai inference, not a verified provider guarantee. Compare each candidate with deriving usage from retained successful task transcripts:

- Accounting counters vs records: candidate additive projection from unique receipts; replay a duplicate and interrupt projection halfway, then rebuild. Require the rebuilt total to equal the unique receipt sum within each comparable dimension and interval.
- Physical vs assigned/idle costs: OpenCost analogy. Keep measured demand, provisioned time and monetary allocations separate. Simulate idle capacity, verify it is not charged as consumed tokens.
- Shared tool/verifier: allocate fractions independently of the physical receipt; verify fractions plus unassigned conserve one shared invocation. No universally correct split.
- Worker counter resets: candidate delta only within a known worker epoch; retried or reordered cumulative snapshots must not increase usage. A reset without lineage is a gap, not evidence of zero.
- Retries/rejected updates: count observable attempts independently of durable accepted outputs. Model accepted, rejected and response-lost attempts; leave billing unknown without a receipt.
- Batches/background calls: candidate per-item reconciliation, not batch-success accounting. Reorder results and omit one item; unknown remains attached to that item. Backend contract not verified.
- Terminal outcome before cleanup: candidate durable receipt plus stable attempt identity; repeated terminal delivery counts once. If no durable identity or transaction, explicitly mark weaker guarantees.
- Pre-dispatch exact token estimate: no exactness claim without the actual serialized envelope, model tokenizer and hidden-wrapper accounting. Compare estimate vs final input units; do not silently replace one with the other.
- Missing final snapshot: disconnect midstream; partial observations remain provisional, not final and not zero.
- Settlement horizon: distinguish as-of observed vs reconciled totals. A late receipt corrects a prior provisional cut without creating a second charge. Authoritative cross-check unavailable without a comparable provider meter.
- Empty terminal choices: candidate process usage fields independently of rendered text. Nonstream and stream fixtures with identical usage must settle identically; actual transports unverified.
- Label overflow: SDK supports conserving aggregation. Cap distinct test labels, require known buckets plus overflow to equal accepted physical usage; never use overflow to recover individual task ownership.
- Deleted/forked transcripts: keep minimal original receipt separately, no prompt or response content; change or delete transcript fixtures without changing settled totals, subject to an explicit receipt-retention policy.

**Unrun comparator:** use synthetic, consent-free events with known physical truth and injected failures above. Compare successful-transcript tally to separate attempt receipts, allocation projection and bounded display aggregate. Count missing/duplicate units per dimension, spurious finalizations, unresolved units, allocation residual, retained bytes per attempt and settle latency. Require no known-unit discrepancy, duplicate attribution or unknown-to-zero conversion; publish overhead rather than assuming a break-even. Units, authority and identity are per backend. G0 can test local observable calls/shared verifiers only; G1 can exercise adapter fixtures, not claim provider-visible billing or subscription quota. No benefit or implementation verified.

researchStatus: experimentRequired
stopReason: Two primary specifications support separating measurement, attribution and telemetry; provider-specific mechanisms are hypotheses and a local comparator is needed.
budgetUsed: Four external retrievals (three page opens and one same-source follow-up); repository issue and two adjacent report headers inspected separately. Within 4,000-token estimated research budget; actual token usage unmetered.
remainingWork: Confirm adapter-specific receipt finality, identity and retention, then compare on an authorized local replay.
experimentProposals: Deterministic receipt-vs-transcript reconciliation fault fixture described above; not run.
followUpLeads: None separately queued.
allocationRequests: None.
