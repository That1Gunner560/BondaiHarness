# Coding harness · Decisions for the first working version

**25 December 2026 · Proposed changes to v1 · For product and engineering review**

**Goal** — Increase independently verified work retained before a sustained slowdown. Keep later work affordable and recover locally when a worker stalls. A productive session can end at a clean checkpoint.

## What to build first

| Order | Deliverable | Evidence it works |
|---|---|---|
| 1 | Local event journal, protected checks and snapshots | Replay one failed task, restore the best patch and reconcile all usage |
| 2 | Versioned context store and deterministic prompt assembly | A change for local tests leaves production intact and invalidates affected in-flight work |
| 3 | Provider adapter with context budgets and cache measurements | Tool output is bounded before first use. A stable prefix survives ordinary turns |
| 4 | Executable prerequisites and a supervisor in observation mode | A consumer starts on a passing interface and pauses when that interface changes |
| 5 | Bounded repair and clean reconstruction | Compare a fresh worker on the current tree with the last good tree plus optional changes |
| 6 | Limited parallel work, architecture checks and experimental tuning | New policies improve unseen follow-up tasks without weakening protections |

## Rules worth preserving

- Keep exact user decisions and evidence. Produce short active records with scope, dates, source and version. Keep obsolete records outside normal search. Confidence and graph weights rank eligible information. Authority, permissions and validity decide eligibility.
- Give a consumer the smallest tested interface contract plus one example. Give an implementer the current source. Give verification a wider view of affected dependencies.
- Keep active OpenAI histories append-only when possible. Shorten new logs locally, offer retrievable details, defer uncommon tools and measure cache reads, writes and lost reasoning. Native compaction and fresh workers solve different problems.
- Each manager and worker can resume from the database. Independent verification controls acceptance. Protect the integrated revision, the best verified candidate and current partial work separately.
- Use local programs for recording, retrieval filters, scheduling, scoring, spending, ownership and enforcement. Use models for ambiguous interpretation, plan alternatives, experiments and edits.
- A missing fact calls for a specific read. Repetition without progress calls for a new experiment. A stale decision blocks affected writes immediately. A long healthy build gets a deadline. A large context alone never proves overload.

## First comparison

Use the eight-stage resolver exercise. Compare unchanged v1 with one change at a time, starting with bounded tool results and a stable prompt prefix. Alternate run order, hold model and total budget fixed, and compare cool and warm cache conditions separately. Keep manager, recovery, verification and failed attempts in the totals. Use the accompanying policy exercises before interventions go live.

Report accepted stages, regressions, unknown checks, total tokens, dollars, latency, first sustained gap and retained behavior after follow-up changes. Keep the tests outside the worker’s workspace. Validate again on real multi-module work and long sessions. Optimize policies only on development cases.

**What remains unknown** — There is no established context optimum for this workload. The 60K figure in the earlier example was hypothetical. Microsoft/UIUC studied background compaction. Their main comparison against late synchronous compaction saved about 25.4% in cost and 4.9% in elapsed time. Against earlier synchronous compaction the pair was 11.7% and 9.6%. These are research baselines, not v1 forecasts. [CompactionBench, table 3](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/10/CompactionBench_preprint.pdf)

**Handoff** — Feed the implementation Markdown to the harness. Keep the conversation archive and grading code out of normal worker context. No particular application stack, provider credentials or v1 repository layout is assumed.

