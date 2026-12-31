# #125: Preserve editable evidence; compare selection with transformation
Task261231040929. Owner-side scout; no repository changes, trial, adoption, or additional allocation.

**Decision:** Exact source should be the control for edits. Distinguish navigation from editing: a compressed map can suggest where to look, but before writing, reacquire the current unmodified source around the intended edit. Do not assume a compiler-equivalent rewrite preserves an agent's ability to produce an applicable patch. This does not imply that every file should always be shown whole.

**Evidence.** [Yang et al., SWE-rebench study](https://arxiv.org/html/2610.21073v1) compared context policies at matched per-issue budgets on 300 repairs. Selecting whole, verbatim files improved test-graded resolution by 6.3 percentage points over the strongest of three compressors on each of two models. The authors distinguish selecting the wrong file from altering the correct file's patch anchors. In one illustrative repair a deleted f-string prefix mattered. [Hrubec & Cito, DirectSolve replication](https://arxiv.org/abs/2606.01326) report a countervailing benefit: minification reduced average input tokens by 42%, but resolution fell 12 percentage points. These results are not independent estimates of the same contrast, and neither establishes the effect in Bonsai with on-demand rereads. [Shaft & Vessey](https://aisel.aisnet.org/misq/vol30/iss1/4/) found modification performance depended on the fit between the comprehension task and subsequent edit in an experiment with IT professionals; this motivates measuring the actual repair, not transferring a human effect size to agents.

**Distinction.** #95 addresses discovering reusable utilities; #98 compares language and token cost. Here the language and repository stay fixed, and retrieval success is measured separately from fidelity of returned code. A full file may displace another necessary file; the original studies do not prove whole-file selection beats exact spans from oversized files.

**Unrun comparison.** At the same input ceiling, model, tools, and snapshot, compare current Bonsai context; suspected edit files selected verbatim; and the same ranked candidates represented compactly with a mandatory exact-span read before editing. Charge selection and all rereads to each arm. Include a file larger than the budget, an otherwise similar path with misleading names, and a cross-file edit. Use exact spans when a file exceeds budget; disclose such fallbacks. Grade held-out task tests and regressions first; record patch application, files reached, reacquisitions, total tokens/time per verified resolution, and comparator uncertainty. Historical edit paths are diagnostics only, never inputs or oracles of correctness. Never disable checks or patch stale/derived bytes. Keep current behavior unless repeatable gains survive end-to-end grading.

researchStatus: experimentRequired
stopReason: External review supports a distinct comparator, not local adoption. Retrieval cap reached.
budgetUsed: Four external requests to three primary works, one follow-up; scout ceiling 4,000 estimated tokens, actual usage unknown.
remainingWork: Local comparison unrun. Cleanliness/revisits, graph visualization, reasoning-width/depth taxonomy, failure routing and outdated comments were not independently checked; no recommendation for those mechanisms.
experimentProposals: Matched-budget context selection, representation, and exact-read repair comparison above; proposed only.
followUpLeads: None newly queued.
allocationRequests: None.
