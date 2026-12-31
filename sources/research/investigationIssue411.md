# #411 — Vary the task framing, not its obligations

Task261231035938. External methods review only; no local run or product change.

**Decision.** Test whether framing diversity adds anything after all candidates receive the same verified evidence. Do not replace repeated sampling on the strength of the published portfolio advantage.

**What supports it.** [Ouatiti et al., Statement Portfolios](https://arxiv.org/html/2612.38031v1) gave a software-agent teacher redrafts drawing on linked PR context, without the patch. At the same rollout count, 574 of 2,094 tasks had at least one passing solution, versus 445 with one repeated baseline statement. Crucially, the authors attributed 229 of 242 portfolio-only wins to information absent from the baseline. That makes improved evidence access a plausible cause, not proof that equivalent wording alone helps. The reported counts also imply 113 baseline-only wins: the portfolio was not uniformly better. These are retrospective distillation tasks with a hidden-test oracle, not evidence of what a live Bonsai selector can deliver.

[Chun and Xue, ACL](https://aclanthology.org/2026.acl-long.1362/) associate each source and uncertainty cue with its span before assigning event attribution. Borrow the span rule, not a claim that their modal parser can verify requirements. In “retain the schema; the reporter suspects caching,” suspicion belongs to caching only. Neither the cache hypothesis nor an outsider’s suggested fix becomes an obligation.

**Guard.** Freeze authoritative, as-of-task evidence and a separately adjudicated obligation ledger before drafting. Retain exact normative text or stable clause references in every formulation; vary only ordering, example presentation, and investigation framing. Mark each auxiliary claim with an evidence span, speaker and modality. Bidirectionally check every variant: all original obligations, exceptions and negations remain, and nothing new is required or prohibited. Unresolved disagreements revert to the canonical wording or clarification; no invisible expansion of scope from later discussion, tests or patches. An agreement check against a wrong ledger is insufficient. [#20's archived reconstruction](https://github.com/That1Gunner560/BondaiHarness/pull/37) provides the upstream independent check; this lead tests downstream candidate generation, not initial extraction or [#345’s](https://github.com/That1Gunner560/BondaiHarness/issues/345) selection policy.

**Proposed comparison (unrun).** Within each task compare repeated original wording, repeated canonical wording enriched with the frozen evidence, and a same-evidence portfolio with the canonical statement in one slot. Keep the solver, candidate count, branch isolation, selector and evaluation fixed; count drafting and guard costs against the same total token allowance. Hide post-resolution evidence and final patches. Have a blinded reviewer judge each candidate against original sources plus independent acceptance checks. Primary contrast: portfolio versus repeated enriched wording, measured by fraction of tasks with at least one acceptable candidate; separately report paired rescues/losses, actual selected acceptance, drift, and total cost. The original arm identifies gains from evidence alone. Stratify already-complete versus initially incomplete specifications. If only enrichment helps, prefer one canonical enriched statement; never count a drifted candidate as a rescue. Oracle coverage without better selected outcomes is not a shipping benefit.

researchStatus: experimentRequired
stopReason: Both external methods identified; transfer and incremental framing effect require a local comparison.
budgetUsed: Three external retrievals (two primary-source pages plus one full-text follow-up); one follow-up round. Estimated-token allowance 4,000; actual token usage unavailable.
remainingWork: Independently freeze sources, adjudicate constraints and assess the separately authorized comparison; no effects measured for Bonsai.
experimentProposals: Paired evidence-enrichment versus constraint-preserving portfolio comparison above, proposed/unrun.
followUpLeads: None.
allocationRequests: None.
