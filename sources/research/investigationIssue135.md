# Issue 135: An allow decision is not proof that all mandatory guards ran

[Owner-side lead #135](https://github.com/That1Gunner560/BondaiHarness/issues/135) · Task261231041451 · external methods review; no trial or implementation.

**Decision to test.** At the adapter that can actually cause a protected effect, require two independent facts: the current resolved operation is authorized, and the mandatory guards applicable to this operation evaluated successfully. An approval screen, a policy engine's bare Allow, and a skill preflight do not alone establish both. An unknown or failed mandatory check holds that operation; it does not revoke existing permission or block unrelated eligible work.

**Evidence and limit.** [Cedar's authorization semantics](https://docs.cedarpolicy.com/auth/authorization.html) distinguish permit/forbid outcomes from policy evaluation errors. A policy with an evaluation error is not a determining policy: another successful permit can yield Allow despite an errored forbid. The application has to interpret diagnostics. Bonsai inference, not a Cedar requirement: let a trusted adapter identify its required guards independently of the returned list of determining policies and reject incomplete evaluation for this effect. An unsatisfied forbid evaluated normally is not an error. Equally, error-free diagnostics do not prove that all required policies were loaded. Blanket rejection of unrelated diagnostics can needlessly block legitimate work; treat ambiguous applicability as unresolved rather than treating it as unrelated. Cedar defines decision semantics, not atomic execution, cancellation, deduplication or Bonsai performance.

**Scope and overlap.** #72 already separates mandatory gates from optional risk-based scrutiny; consequential arguments can change scope but their risk scores cannot grant permission. #90 already separates instruction provenance from effect authorization; #101 supplies component preflight, not invocation authority. #85 covers receiver-side deduplication and unknown completion. The distinct addition here is testing *guard evaluation completeness* against the resolved operation, including after resumption.

| Candidate | Proposed boundary contract and applicability |
|---|---|
| Resolved parameters and argument roles | Compare the authorized principal, action, target and relevant execution context to trusted adapter-resolved values, not a displayed tool name. Framework controls remain separate from model inputs. |
| Deferred or skill-originated work | Recheck current authority, cancellation and required guards when dispatch resumes; static installation or task admission does not waive execution checks. This only controls dispatches the adapter can mediate, not remote effects already accepted. |
| Sibling completion and ambiguous dispatch | Preserve completed siblings across waits; if dispatch outcome is unknown, reconcile under #85 rather than calling again on renewed approval. |
| Classifier, effect comparison and context removal | Use synthetic typed effect records, not classifier agreement or tool names, as the observable. Historical refusals stay refused. Ranking a context item never supplies deletion authority. Role-specific classifier calibration and source-specific claims beyond Cedar remain unverified. |

**Proposed comparator, not run.** Pair equal synthetic records and policy revisions against (A) an observer that reads only the aggregate verdict and (B) one that also checks the required-guard manifest and per-guard evaluation diagnostics. Both are pure decision simulations with a no-effect recorder, no external adapter, permission changes or live replay. Include clean approved, expressly refused, applicable guard error alongside Allow, absent mandatory guard, proven unrelated error, and a held request whose scope changes before resume. Predeclare expected allow/hold and hypothetical logical effect cardinality. Require no would-dispatch for forbidden or unknown cases and one would-dispatch for a clean approved record; report legitimate holds, unnecessary prompts and per-decision time separately. If existing behavior already meets the contract, retain it rather than adding another check. No external result establishes Bonsai incidence or cost.

researchStatus: experimentRequired
stopReason: A bounded source-backed decision is available; adapter coverage, correctness and cost require local evidence.
budgetUsed: Four external target retrievals including one follow-up; estimated ceiling 4,000 tokens, actual metering unavailable. Two Kubernetes documentation openings did not yield decision-bearing passages and are not relied upon.
remainingWork: Establish the trusted manifest owner, enforceable dispatch points and existing treatment of indeterminate delivery; run only if separately authorized.
experimentProposals: Paired no-effect guard-completeness comparator above.
followUpLeads: None proposed.
allocationRequests: None.
