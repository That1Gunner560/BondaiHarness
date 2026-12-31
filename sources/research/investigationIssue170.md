# Shorten tool descriptions without changing what a call means

[High-priority lead #170](https://github.com/That1Gunner560/BondaiHarness/issues/170) · 2026-12-31 · Task261231190240 · Owner scout · Base `d87279225f213a41f5cc9fc264715168f75f7d13`

**Recommendation.** Test a smaller model-facing description against an immutable input and output contract. Preserve field presence as part of the request. If the model-facing format cannot express two operations with different effects, retain the original format for that tool.

## What the sources support

- [TSCG](https://arxiv.org/abs/2605.04107) describes deterministic conversion of tool schemas into structured text and reports that the effect varies by model and catalog. Its results motivate separating a change in presentation from a reduction in length. They do not establish gains on Bonsai's provider routes.
- An [MCP TypeScript SDK issue](https://github.com/modelcontextprotocol/typescript-sdk/issues/2612) describes a delayed call whose output is checked with a replacement validator after a catalog refresh. Treat this as a reported regression scenario, not a claim about an installed release.
- [From Docs to Descriptions](https://arxiv.org/abs/2602.18914) studied MCP descriptions and varied their quality. It supports auditing inaccurate parameters, missing return details and ambiguous purpose. It does not establish that an automated rewrite is correct.
- The attempted patch-format reference was inaccessible. The example below is a deliberately specified fixture. Provider isolation and field effects remain local design proposals.

## Contract and negative control

For a hypothetical configuration tool, start with a custom label and an inherited default of “build”. The fixture explicitly defines five cases.

| Request | Required effect |
| --- | --- |
| Omit the label operation | Keep the custom value |
| Set the label to an empty string | Store an explicit empty value |
| Set it to “build” | Store a literal override even if it equals today's default |
| Reset the label | Remove the override and inherit the current default |
| Delete the label | Store an explicit absence that suppresses inheritance |

Change the inherited default to “release” after each case. Reset must now follow it. The literal override must stay “build”. This second observation catches two states whose first rendered values match. In this fixture a bare null is ambiguous and must be rejected. A real adapter must honor the actual tool's null contract. Use an explicit operation when a provider requires all keys and the ordinary presence encoding cannot survive.

## Proposed checks · E11/E31

| Mechanism | Baseline and fixture | Acceptance boundary and cost |
| --- | --- | --- |
| Compact descriptions | Compare native schema, equivalent prose and compact view on matched calls. Include a length-matched presentation control where feasible. | Check intended tool, argument meaning and final effect. Measure prompt tokens, generation time, correction turns and failures. Count any mandatory native schema still transmitted. |
| Separate validation | Submit nested unions, additional keys, boundary values, empty arrays and omitted fields to the reference validator and candidate path. | Both must accept and reject the same inputs, and accepted operations must have identical effects. A model-facing hint cannot authorize a call. |
| Pin pending calls | Dispatch under revision A, refresh to B in flight, return an A response, then send a new B call. Also inject a response incompatible with A. | Preserve the original validator until completion. Reject incompatible output and reconcile an ambiguous result before retry. Check current authorization independently before any further effect. |
| Isolate provider translation | Translate A→B→A and two simultaneous requests from the same source. Compare the source and each result with clean independent translations. | No mutation or cross-account carryover. Key any cache by contract, provider capabilities, compiler revision and allowed catalog. Include retained memory and rebuild cost. |
| Lint descriptions | Compare ordinary wording with reviewed fixes under similar tools. Contradict a type, omit a return, and create overlapping selectors. | A linter should identify the specific discrepancy. Count false alarms and wrong-tool selections. Review changes against the authoritative contract. |

Start with field-effect equivalence and the in-flight race before measuring shorter prompts. If the provider owns serialization, report only changed host-visible bytes until actual token telemetry is available. Keep full schemas on unsupported paths. This extends #68 and #169.

## Research handoff

researchStatus: experimentRequired

stopReason: The external evidence supports the scoped comparison. Applicability and effect size require local verification. The external read cap was reached.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual usage and token ceiling status unknown. External reads 4/4 including repeats and failed access, follow-up rounds 0/1. Prior discovery usage recorded separately in the lead.

remainingWork: Map actual adapter capabilities and field contracts. Verify effect equivalence and in-flight validator isolation before measuring token savings.

experimentProposals: [Experiment E11/E31](../../docs/experiments/backlog.md#e11e31--research-lead-170) — proposed and unrun. Requires a pinned baseline and separate authorization.

followUpLeads: None.

allocationRequests: None.
