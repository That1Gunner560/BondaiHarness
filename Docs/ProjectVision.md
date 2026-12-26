# Project vision

Bonsai is an experimental harness for coding agents. The practical question is how much independently verified behavior still works after sustained development, interruptions and later changes for a given budget. Long histories can make agents repeat searches, overlook earlier decisions or spend time recovering from mistakes. We want to measure those failures and test interventions individually.

## Working model

A supervisor can select relevant context, record requests and tool results, coordinate workers and call independent checks. An event journal can support recovery from a known revision. A provider adapter can isolate model transport from planning and evaluation. These are design ideas from the [early brief](../Sources/Archive/Harness-Implementation.md). Confirm G1's actual interfaces before building on them.

| Track | Question | Evidence boundary |
| --- | --- | --- |
| G0 | Can a small layer around native Codex improve repeated work cheaply? | The probe is an experiment. No accepted improvement is recorded. |
| G1 | What does the working harness actually do? | Source and verified traces have yet to be reconciled here. Treat the subscription notes as proposals. |
| G2 | Can better control over requests, evidence and recovery improve retained work? | The playbook and lab describe candidates. They do not authorize implementation. |

## Judging progress

Count behavior that passes independent checks on one integrated revision and survives follow-up work. Compare equivalent tasks, model and budget. Include failed attempts, verification, latency, plan usage and recovery. Separate observed facts, simulations and predictions. Report regressions, missing measurements and uncertainty. A shorter prompt alone establishes no quality gain.

Check [State](../State.md) for current priorities and the [queue](../Governance/Queue.md) for unresolved questions. Use the [approval history](../Approved.md) for adopted and superseded scope. Keep rejections in the queue with evidence and reasoning. No historical rejection is inferred from missing source code.
