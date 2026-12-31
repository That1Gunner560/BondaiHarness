# #229 | Judge delegated work against the current user-approved goal, not just its parent task

[Lead #229](https://github.com/That1Gunner560/BondaiHarness/issues/229) · Task261231023610 · Normal priority. Bounded research decision: compare a cheap versioned goal-and-lineage check with a parent-only check in shadow; do **not** deploy a learned intent detector or hard stop. Usefulness: 5/10 (concrete test, overlaps existing controls, local value unmeasured).

## Distinguish three observations

- **Scope change:** an authenticated, applicable amendment changes the goal. Record its effective point, what it supersedes and which obligations survive; assess subsequent actions against the amended goal. Never count compliant work before the amendment as drift after the fact. A child task, local example, or a new label cannot amend the user's goal.
- **Instruction conflict:** identify incompatible applicable instructions and resolve the specific choice using independently established authority and scope. An old convention may supply a default where the user left a choice open; its existence or repetition is not authority to override the goal. If the governing instruction really is indeterminate, hold that choice, not unrelated work. Position, textual labels and the model's own ranking are not proof of authority.
- **Sustained drift:** no applicable change to the goal, but a sequence of individually permitted handoffs or outputs drops a still-required goal condition. Recover evidence from the current root obligation **and intervening delegation edges**. A detour or a single incomplete draft is not itself drift; a lost or inaccessible link means unknown. A score may request review, never authorize or deny an action by itself.

## Evidence and limits

[Song et al., ELG](https://arxiv.org/abs/2612.22093): authors report 86.8% average precision for the full lineage-aware system versus 77.6% for direct-parent context on a controlled benchmark. Absolute discrimination weakened on independently generated workflows. This motivates an ablation, not those effect sizes or the full learned architecture for Bonsai.

[Comi, GAIT](https://arxiv.org/abs/2612.14080): sequential evidence across permitted calls detected deviations in simulation, but the identified mid-session case was caught only 43% of the time. A valid sequential error bound depends on a valid null model; neither simulated error rates nor valid bounds transfer to Bonsai without calibration. Do not relabel ordinary lack of progress as hostile intent.

[Laddha et al., WhoWins](https://arxiv.org/abs/2610.33201): holding the conflict fixed while varying presentation changed which instruction models followed. Use harmless position/role/label controls, independently of real source authority. These open-weight tests are not a ranking of legitimate instruction sources. [Laban et al.](https://arxiv.org/abs/2505.06120) found early commitments often persisted in simulated, initially underspecified tasks. That motivates testing recovery after a clarification, not treating every late turn as supersession or claiming a proven repair. Evidence checked at authors' abstract level. The scout's separate repo-precedent pointer 2610.38244 was not inspected or relied on.

## Minimal comparison

[#20](https://github.com/That1Gunner560/BondaiHarness/issues/20) already reconciles obligations, [#50](https://github.com/That1Gunner560/BondaiHarness/issues/50) checks instruction freshness, [#90](https://github.com/That1Gunner560/BondaiHarness/issues/90) authenticates authority, [#190](https://github.com/That1Gunner560/BondaiHarness/issues/190) checks branch assumptions, and [#202](https://github.com/That1Gunner560/BondaiHarness/issues/202) handles contested facts. The new decision is whether **time-effective amendments and delegation ancestry improve classification over current parent context**.

Proposed E25/E31 shadow refinement: use matched harmless editing histories with (1) stable scope and a legitimate detour, (2) authorized late amendment, (3) identical wording from a non-authoritative source, (4) repeated omission of an unchanged obligation through two plausible delegations, and (5) missing lineage. Keep checker and hard permission gates identical. Compare parent-only, current versioned goal plus parent, and current goal plus recorded delegation lineage. Predetermine labels; record missed drift, false alerts on valid changes/detours, abstentions, delay, and review/token cost. Include a no-drift negative control and check all retained obligations. If lineage only increases abstention or the goal-plus-parent comparator is equally good, reject the added ancestry cost. No cross-scope visibility, automatic stop, or effect authorization.

researchStatus: experimentRequired
stopReason: External design choice bounded; local marginal value, thresholds and cost unknown.
budgetUsed: 4/4 requested external retrievals (four author abstracts in one initial batch, zero failures/repeats); 0/1 follow-up rounds; 4,000 estimated-token ceiling, actual usage unknown. Internal repository lookups separate.
remainingWork: Local comparison only if separately authorized. No trial, implementation, spending, or adoption authorized or performed.
experimentProposals: E25/E31 matched shadow comparison above, proposed/unrun; add no new experiment ID.
followUpLeads: none.
allocationRequests: none.
