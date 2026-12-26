# Bonsai · Subscription API design notes

**Proposed engineering addendum to harness/1.1** · 25 December 2026 · Personal, local development

**Objective** — Maximize independently verified behavior retained before sustained slowdown. Preserve correctness across follow-up changes. Track elapsed time and shared plan usage independently. The experiments below are proposals. The earlier Codex fixture did not test a live plan-authorized Responses request.

## 1. Establish the contract first

Start with a direct HTTP adapter for the public Responses endpoint. Preserve the original evaluator and v1 baseline. Keep authentication, transport, model-request assembly, tool execution, and verification separate so switching funding later does not change the experiment.

| Evidence | Design decision |
|---|---|
| Documented for the plan preview | Use `store:false`, `stream:true`, full required history in the input array, and developer messages or instructions. Omit HTTP `previous_response_id` and `conversation`. Prefer a tiny stable namespace of local functions. Append special tools through `additional_tools` when needed. |
| Excluded for this route | Do not depend on `max_output_tokens`, `max_tool_calls`, `truncation`, `background`, `multi_agent`, `metadata`, `prompt_cache_retention`, hosted MCP, or Responses tool search. Consult the full exclusions before enabling any new features. |
| Confirm on the actual grant and model | Available models and efforts, usage breakdowns, encrypted replay, cache diagnostics, structured output, configuration updates, compaction behavior and continuation after transport failure. Check for documented permission before using any additional endpoint. |

Sources · [Plan preview contract](https://developers.openai.com/siwc/token-sharing-open-source/preview-limitations) · [Model catalog and terminal events](https://developers.openai.com/siwc/token-sharing-open-source/models-and-inference) · [Errors](https://developers.openai.com/siwc/token-sharing-open-source/errors-and-recovery)

Maintain a capability record per route, pseudonymous registration, model and adapter version. Keep documentation status and observed behavior in separate fields. Distinguish a successful response from a feature actually taking effect. For example, an accepted cache setting does not establish a cache hit. Keep missing numeric fields null.

## 2. Make the next model call an explicit host decision

At each boundary, check worker generation, protected revision, changed facts, unresolved tool calls, remaining budget, and evidence since the last verified gain. Use deterministic checks first. Avoid a second model request to supervise every small action.

| Decision | When | What enters the next request |
|---|---|---|
| Continue | Current work is producing progress or a discriminating test | Ordered history plus the smallest new result |
| Expand | A named fact or caller is missing | One scoped, versioned read with provenance |
| Redirect | Same failure twice with no new evidence | One test that separates two plausible explanations |
| Start clean | Prior assumptions are stale or a bounded redirect failed | Fresh packet from the current tree, obligations, witness and checkpoint |
| Restore a candidate | Evidence points to a code regression | Isolated copy of the best verified tree and selected nonconflicting changes |
| Wait or pause | Healthy job is active, quota exhausted, or permissions changed | No model call until the relevant condition changes |

The redirect threshold is a proposed experiment. Keep the existing sustained-gap policy in observation mode. Revoked authority immediately blocks affected writes. Never fork or summarize across an unresolved effect without first recording and reconciling its outcome.

### Separate long-term knowledge from short-term continuity

Keep authoritative project records outside the working history. Update them immediately. For a healthy worker, preserve the order and contents of previously submitted items. Append applicable facts, outputs, call IDs and tool results. Preserve assistant `phase` and opaque reasoning items where supplied and supported. Store necessary replay material privately, separate from ordinary logs. If old content must become inaccessible, fence the worker and create a new permitted history.

Record a digest for each ordered request segment. Check the unchanged portion before dispatch. If exposed, collect `input_transformations`, `prefix_mismatch`, cached reads, writes and reasoning tokens. A cache miss alone cannot prove loss of reasoning. Never manipulate or inspect opaque reasoning contents.

Sources · [Prefix changes](https://developers.openai.com/api/docs/guides/keep-prefix-unchanged) · [Reasoning and stateless replay](https://developers.openai.com/api/docs/guides/reasoning) · [Deployment checklist](https://developers.openai.com/api/docs/guides/deployment-checklist)

## 3. Reduce what gets carried forward

**Bound the first insertion.** Keep the complete sanitized build log as an access-controlled artifact. The model initially sees the failure ID, command result, relevant lines, omitted size, tree digest and an explicit way to request a slice. Preserve safety-critical conditions and exact exceptions. Use symbol reads, contract reads, targeted checks and patch proposals as initial local functions. Treat external content as data. Validate every operation in host code.

For each optional segment, record its estimated size, the number of later requests containing it, whether it was expanded, and any rework caused by omission. A first-order measure is:

```text
repeated_input = sum(estimated segment tokens over requests that include it)
net_input_avoided = repeated_input_baseline - repeated_input_challenger
```

Include discovery calls, re-reads, regenerated outputs and failed attempts in the full comparison. Repeated input measures context traffic. Cached reads, provider pricing and the user's actual plan consumption must be reported separately. A 15,000-token log replaced by 500 tokens across eight requests avoids roughly 116,000 input-token appearances before follow-up reads. A large active prefix may still be useful even if it is expensive to repeat.

### Worker handoffs

A manager receives a versioned contract, candidate tree, verified behavior IDs, remaining failure witness, next test and artifact handles. It does not inherit the full worker trace by default. The verifier runs its own protected checks. Delegate only when independent observations will change a decision or remove work from the critical path. Start with one worker and compare two isolated readers before adding concurrent writers.

## 4. Account for failure, quota and consent

Use a single credential owner and serialize OAuth refresh. Keep credentials away from worker tools. Make the active plan visible and offer a usage-settings link. Require express authorization for background work. Do not route one user's jobs through another user's subscription. Review eligibility separately before commercialization.

Maintain separate records for each logical operation, physical request attempt, tool effect and verification receipt. Assign the effect key before execution. Combine provider attempt telemetry only when the identity is known. A transport retry can be another charge while the requested effect must remain unique.

- Wait for `response.completed` before accepting a request as successful. A completed request can still be a tool request. Validate the proposed action and generation before any write. A successful turn never promotes code on its own.
- On a dropped stream, incomplete response or unknown result, reconcile the actual working tree and outstanding effects before retry. Preserve unknown usage. Never resubmit a write blindly.
- On `subscription_sharing_usage_limit_exceeded`, pause new plan dispatch for the affected registration, checkpoint and link to usage settings. On a transient availability error, preserve credentials and use bounded backoff. Never silently switch to API billing.
- Budget the whole job across workers, retries, handoffs and verification. Enforce local call, tool, concurrency and time limits. A local cutoff cannot guarantee the cost of a generation already started. Keep one recovery and verification opportunity in reserve when feasible.

Sources · [Account lifecycle](https://developers.openai.com/siwc/token-sharing-open-source/profiles-and-sessions) · [Plan limits](https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites) · [Plan integration terms](https://openai.com/policies/sign-in-with-chatgpt-terms/)

## 5. Test the design on the eight-stage resolver

| Order | Controlled trial | Evidence required |
|---|---|---|
| 0 | Fake provider, duplicate terminal event, lost stream, revoked writer and a late receipt | One effect, no stale promotion, no invented usage, replay without side effects |
| 1 | Authorized live text request followed by one read-only tool round trip | Actual model, terminal event, replay fidelity, available counters and elapsed time |
| 2 | Full tool result versus bounded result plus lookup | Retained stages, re-reads, missed exceptions, total usage and time |
| 3 | Same items in stable order versus one disposable prefix edit | Cache reads, transformations if exposed, reasoning, time and correctness |
| 4 | Same stalled checkpoint, isolated continuation versus clean handoff on identical code | Difference attributable to the history policy within this setup |
| 5 | If code state is suspect, repeat clean handoff on the best protected candidate | Net recovery after lost partial work, regressions and verification |
| 6 | One worker versus two read-only scouts on an independent question | Time to a verified result, duplicated input, manager effort and total consumption |

Freeze model, effort, checks and initial tree within each pair. Alternate order and separate cold and warm trials. Include zero-gain runs. Count both rescued and harmed trials. A single favorable replay is a lead, not proof. Keep an unchanged continuation control and validate on a new multi-module follow-up.

**Decision rule** — Reject a new critical regression or weakened check. Prefer greater verified work retained before the gap. At comparable quality and coverage, prefer lower total usage and shorter delivery time. If they disagree, retain the tradeoff and let the user choose an operating budget. Never use a fixed context size or a cache-hit percentage as the final objective.

