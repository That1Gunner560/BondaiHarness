# #398: Separate grammar pressure from confidence in the chosen action

Task261231035424 · Normal priority · External methods review only. #68 addresses tool contracts; #277 versions prompt/schema behavior; #352 repairs rejected calls. Here the risk is a *valid* but wrong call that ordinary validation will not reject.

**Backtracking decision.** [Li et al., AdapTrack](https://arxiv.org/html/2510.17376v1) revisit earlier token choices when newly discovered constraints make a prefix less promising, rather than merely renormalizing the surviving next-token alternatives. The authors report gains on API completion and code benchmarks, not on Bonsai tool routing. Independent correctness matters: a result may match the model's unconstrained preference but still be wrong for the task. Consider a bounded rollback arm only on a backend that can revise token prefixes and access model probabilities. A whole-response retry is not this algorithm.

**Diagnostic decision.** For a decision-bearing prefix, grammar pressure is the mass rejected before renormalization: one minus the sum of original next-token probabilities over allowed tokens. It is not the probability the chosen action is wrong. Label any post-mask entropy as conditional on the grammar. [Parvatikar](https://aclanthology.org/2026.uncertainlp-main.26/) found a reversal in first-token uncertainty rankings in a deliberately constructed comparison, on two models; the reversal disappeared when prompts explicitly requested the format. Its scope does not establish a general failure detector or an escalation threshold. Measure forced formatting tokens separately from tool-name/argument decisions.

**Backend gate.** A strict output schema alone establishes neither visibility into pre-mask probabilities nor prefix rollback. No evidence inspected establishes either for the Bonsai subscription/native route. Treat both as unavailable for planning unless verified for the selected route; truncated top-token lists cannot recover exact allowed mass. On an opaque backend report these metrics as unavailable, not zero. Do not bypass refusal or authorization to obtain a valid action.

**Unrun local comparator.** Freeze the model, prompt (explicitly requesting format), schema, tool permissions and token/latency ceiling. Replay synthetic no-side-effect cases with an independent oracle: a uniquely correct tool, multiple equivalent valid serializations, and missing information requiring abstention. Ensure abstain is representable. Compare strict masking against capped backtracking if supported; otherwise compare strict output against prompt-only generation with the same validator and do not label that comparison backtracking. Score syntax validity, oracle-correct action/arguments, inappropriate actions on abstention cases, and latency/tokens including discarded prefixes. Canonicalize equivalent calls. If mass is observable, test whether it flags wrong-but-valid answers beyond post-mask entropy on held-out fixtures at matched review volume. Reject a proposed change if it only improves parse rate or merely flags obligatory punctuation. No execution of proposed calls.

- researchStatus: experimentRequired
- stopReason: Primary methods and counterexample identify a bounded decision; route capabilities and local effects are unverified.
- budgetUsed: External retrievals: two primary abstract pages and one full-text targeted follow-up. One follow-up round; actual token usage unknown under a 4,000-token estimated budget.
- remainingWork: Confirm exact backend capabilities, then measure semantics and cost only if authorized.
- experimentProposals: Offline paired replay and held-out diagnostic comparison above; not run.
- followUpLeads: None.
- allocationRequests: None.
