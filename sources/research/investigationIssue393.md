# Issue 393: Keep failure evidence without replaying the failed command
Task261231035128. Methods review only; no repository change, trial or adoption.

## Distinct decision
Test a reversible change in how the *same* failed tool event is shown to the next agent step. Do not discard the failure or forbid the command. Present one non-executable, runtime-derived receipt per unchanged state: action intent and target, failed precondition or error class, observed side effects (or unknown), and what changed since the attempt. Keep the exact trace available through an authorized pointer when a literal argument is needed for diagnosis. Repeated notices about the same event are not independent evidence. Unlike #64/E04's choice of what failure history to carry, this isolates how to render unchanged evidence inside that history. The #64 report also found no established general advantage for model-written lessons over transcripts; use the existing E04 evaluation rather than starting a new memory project.

## Evidence
[Gumaan, abstract](https://arxiv.org/abs/2608.23651): in simulated calls and MBPP repair on six small instruction-tuned checkpoints, showing a failed call verbatim made the same call more likely. Changing only how the failure was described mitigated much of the measured effect. The probability shifts are from restricted probes, not end-to-end success rates for Bonsai's coding models. Removing failure evidence can recreate the original bad decision; suppressing strings can block valid retries.
[Yang et al., abstract](https://arxiv.org/abs/2610.26062): repeating a procedural pattern in skill text biased action selection with state and relevance held constant. Visual encoding attenuated the shift; the authors distinguish visual encoding from layout. This supports testing repetition as a separate variable, not claiming that a text schema fixes it or proposing screenshot-based skills.

## Proposed comparison, not run
Pair recorded next-step decisions at identical task state and with identical tool access. Compare verbatim call + error, deterministic non-executable receipt preserving the same diagnostics, and a no-history control. Cross raw/receipt with one versus repeated copies of the same event; hold total context budget and placement comparable using neutral padding. Include unchanged deterministic failure, changed precondition or corrected input, transient failure where the exact retry is justified, and a case requiring literal diagnostic details. Separately count unchanged-state invalid repeats, missed justified retries, successful repair on independent acceptance tests, trace fetches and token cost; do not call fewer retries alone an improvement. Use receipts only if gratuitous repeats fall without sacrificing valid recovery or independent task success. Do not treat semantically identical retries with superficial argument reformatting as repairs. Cost, argument fidelity, and models not studied remain material uncertainties.

researchStatus: experimentRequired
stopReason: Bounded primary-source review complete; applicability to Bonsai requires paired local decisions.
budgetUsed: Four external retrieval requests, two distinct primary abstracts, one follow-up round; actual tokens unavailable.
remainingWork: Run the paired comparator on the active Bonsai model before deciding on the default representation.
experimentProposals: Extend E04 with a representation-by-repetition arm and a justified-retry guard.
followUpLeads: None; incorporate into E04.
allocationRequests: None.
