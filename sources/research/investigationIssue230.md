# #230 · Let receivers cap optional context before a producer fans out
Task261231023610 · 5/10 usefulness (typical actionable result, not a measured gain).

First test a manager-enforced admission rule: before dispatch, calculate each receiver’s residual input capacity after mandatory instructions, evidence and output/tool-return reserves. A producer offers optional packets by ID and conservative token length. Admit a packet only if it fits the receiver’s remaining allowance and the run’s shared allowance; otherwise defer it by immutable, authorized reference. Deduplicate offers and grants by receiver, call epoch and packet ID. A retry is not new credit. If mandatory evidence alone does not fit, split or replan rather than silently omit it. This controls when optional material enters; #77 controls who needs it, #61 covers run budgets, #54 consolidation, and #194 evidence coverage.

Primary evidence and limits:
- [QUIC §4.1](https://datatracker.ietf.org/doc/html/rfc9000#section-4.1) uses receiver-advertised stream and connection limits. Transfer the two levels and duplicate-safe accounting, not network byte offsets verbatim. New model calls get newly computed input headroom; replayed prompt tokens may still incur cost. Do not wait indefinitely for a worker to request more.
- [Dask task ordering](https://docs.dask.org/en/stable/order.html) shows that ordering dependency-ready work can reduce simultaneous live intermediates. A secondary tie-break can prefer a ready consumer that makes large optional material releasable after its last consumer. Dependency-safe order, critical path and starvation matter; static task graphs have better-known dependencies than agent traces.
- [Wimmer & Mössenböck](https://www.usenix.org/legacy/publications/library/proceedings/vee05/full_papers/p132-wimmer.pdf) exploit holes in compiler live intervals; this supports testing omission across *known* phase boundaries, not predicting an agent’s future needs. Keep stable version, authorized rehydration route and provenance. A pointer is not evidence if the receiver cannot reopen it. Do not drop safety instructions or unresolved obligations.
- [Banakar et al., OBASE](https://www.usenix.org/conference/osdi26/presentation/banakar) show that mixing differently accessed objects in physical pages keeps cold bytes resident. This supports logging cold-sibling tokens paid per packet read; it does not establish that repacking prompt text by hotness helps. Splitting can destroy necessary context and prefix-cache reuse, so defer repacking until traces show avoidable co-loads.

Hosted/local: admission and release apply to newly assembled requests, not a provider’s hidden memory or an already-submitted prompt. Require observable packet sizes, future-call assembly and accessible versioned artifacts; local routes may additionally instrument resident memory. Cost: offer/grant metadata, added retrieval calls and possible serial waits. If packets already fit or references are slow, eager delivery can win.

Unrun E05 extension: paired replays on identical fork/join tasks, model, seed set, mandatory packet scope and budget. Compare eager delivery with receiver+shared admission only; separately add ready-task ordering to isolate its effect. Record peak live optional tokens, input tokens actually sent and replayed, rehydration calls, blocked time, verified task success and missed obligations. Reject if constraints are missed or savings are offset by stalls/rehydration. No effect size, thresholds, local trial or adoption claimed.

researchStatus: experimentRequired
stopReason: External mechanisms distinguished; net benefit is a local measurement question.
budgetUsed: 4 external requests / 4 allowed (4 direct primary-source opens, 0 repeats/failures, 0 follow-up rounds); estimated-token ceiling 4,000, actual token use unknown. Internal repository lookups separate.
remainingWork: Obtain authorized matched traces for comparator and measure costs; no external work pending.
experimentProposals: E05 extension, unrun; admission first, ordering as separate arm.
followUpLeads: None.
allocationRequests: None.
