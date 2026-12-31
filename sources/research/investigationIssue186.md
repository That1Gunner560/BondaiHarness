# Preserve visual evidence for questions that arrive after compaction

[High-priority lead #186](https://github.com/That1Gunner560/BondaiHarness/issues/186) · 2026-12-31 · Task261231194316 · Owner scout · Base `42edb41bb54b3b60f26ef313c35b8f56884bf6d5`

**Decision.** Where authorized, keep a recoverable link to the original visual evidence and test whether it should also remain in the active context. A caption written for today's question can omit the only detail relevant to tomorrow's question. If the source cannot be recovered, record that limitation before depending on a summary.

The original [adaptive compaction pointer](https://arxiv.org/abs/2611.36644) was inaccessible. [ColPali](https://arxiv.org/abs/2407.01449) motivates visual retrieval for documents whose layout, figures and typography carry evidence. [OCRBench](https://arxiv.org/abs/2305.07895) documents limitations of text recognition across visual tasks. [OpenAI's vision guide](https://developers.openai.com/api/docs/guides/images-vision) establishes that supported API models can consume images and that image inputs count toward usage. These sources do not establish an optimal image retention policy, a lossless provider representation or support on a particular subscription route.

## Smallest useful fixture · E05/E28

Use permitted synthetic interface captures or document pages with independently labelled text, layout and status indicators. Ask the first task to identify the heading. After the compactor commits its state, reveal an independently selected follow-up asking which row contained a warning, whether a setting was enabled or what changed across two revisions. Keep that question unavailable to the compactor. Include an answer absent from the image to measure guessing.

| Arm | Retained evidence | Failure to watch |
| --- | --- | --- |
| Full reference | Original permitted image and surrounding instruction, within a feasible common window | Visual errors even with the full input set the reference ceiling. |
| Text only | Caption and recognized text | Layout, icons and links between labels and values can disappear. |
| Retrievable original | Same text plus a source ID, revision, location and permitted retrieval operation | A stale ID, access change, extra round trip or failure to request the image can erase the benefit. |
| Adaptive active set | Reserve required text and tool state first. Keep high-value original images that fit and use references for the rest. | Images may crowd out current instructions or displace evidence about an earlier revision. |

Match the allowance for the deployable arms and separately report the cost of a larger full reference. Vary visual density and available capacity. Distinguish storing the original, making it retrievable and actually sending it to the model. Recheck authority and revision at every read. Do not retain private images outside the approved scope. If access has expired or the model cannot process images, test whether the agent reports missing evidence instead of reconstructing details.

Score surprise-question accuracy and current task completion separately, including false assertions, original retrieval rate, latency, image and text tokens, any storage cost and lost required instructions. Compare against a fixed most-recent-image policy as a cheap alternative. Require gains under a representative mix of future questions before adding an adaptive selector. No visual assets were collected and no model calls were run for this comparison.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Transfer to Bonsai requires local evidence. The external read cap was reached. The follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 4/4 including repeats and failed attempts, follow-up rounds 1/1. Earlier discovery usage recorded separately in the issue.

remainingWork: Confirm image input and approved retention capabilities. Construct labelled surprise queries and measure visual gains against displaced text and retrieval overhead.

experimentProposals: [Experiment E05/E28](../../docs/experiments/backlog.md#e05e28--research-lead-186) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
