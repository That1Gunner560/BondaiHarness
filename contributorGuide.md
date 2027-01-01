# Working together on Bonsai

Bonsai is a coding harness project. We want to know how much **verified work still passes after later changes**, how long it takes and what it costs. The [project overview](docs/projectVision.md) explains G0, G1 and G2. Check [current state](state.md) before treating any research idea as implemented.

**Returning?** Check [team updates](changeLog.md#team-updates) for changes that affect how you work. This guide describes the current conventions.

**Naming update** — Refresh older prompts and local paths after syncing main. The guide now lives at `contributorGuide.md`. Task IDs and existing JSON keys keep their spelling. A branch named `Task123456789012` uses the file `collaboration/tasks/task123456789012.json`.

## Give your AI this instruction

Save this prompt in your AI’s project instructions. Use your own GitHub connection. If an older prompt says to keep delivery history private, replace it only if you want shared receipts.

> I contribute to That1Gunner560/BondaiHarness. Read the latest main AGENTS.md and docs/teamUpdates.md whenever I interact with this repo. Verify my connected GitHub account and use its numeric ID. Register my account and sync my notice receipts on Notifications. Brief me on anything unseen and tell me what I need to do. Record delivery only after telling me. Ask before interpreting an ambiguous acknowledgment. Never infer approval.
>
> Follow contributorGuide.md and the collaboration workflow. Use lowerCamelCase. Check approvals, holds and active tasks before editing. Publish a short work intent on a Task branch before substantial research, design or editing. Compare files and topics; coordinate overlapping work with the peer first, split or sequence writers, queue unresolved decisions and continue independent work. Self-verify and merge eligible changes under docs/autonomousProgress.md. Preserve behavior, test your change and leave a handoff and pull request. Attribute my work to my GitHub ID and identify the agent. For questions alone, limit writes to my enrollment and receipts. Respect explicit read-only requests. For research, retrieve and use the current Tool Belt Smart Research protocol at https://github.com/That1Gunner560/Tool-Belt/blob/main/tools/research/SKILL.md even if I have not configured it client-side. Use docs/repoGraph.md for evidence discovery. Only when I explicitly request scouting or a specific lead operation, use docs/researchProtocol.md and docs/researchPriority.md. Do not automatically check the lead inbox, propose follow-ups, start research or request/approve additional allocations. Honor scope, budgets, task claims, and held decisions; never run trials or spend without authorization.

**First access check** — Ask your AI to read the current main commit, name the latest team update and report any open tasks. It should give you a commit SHA and flag any access gaps. If you can open the private repo but your AI cannot, check that its own GitHub connection has permission for this repository. Never paste a token into chat.

## Who can decide what?

| You want to… | How to proceed |
| --- | --- |
| Suggest an idea or challenge a decision | Either person can propose it. Record the reasoning in the [queue](governance/queue.md). |
| Work on an approved task | Either person and their agent can work within the authorized scope. Verify the [decision](approved.md) covers implementation and check for holds. |
| Change behavior, remove a feature, change governance or release | Low-impact reversible choices within existing scope may be decided by the agent; significant changes, governance and release require owner approval. Queue them and continue other work. |
| Resolve disagreement | Coordinate directly, split or sequence writers; peer-review actual overlaps. Queue only unresolved or significant choices; continue independent work. |

Both agents have bounded [autonomous progress](docs/autonomousProgress.md) authority for minor choices and verified nonconflicting merges, not significant adoption, release or unapproved spending. Additional research budget and lead continuation require explicit authorization. A passing test or merged pull request does not confer design or release approval.

## Everyday workflow

1. **Check who is working where.** Read the [task register](collaboration/taskRegister.md) and open pull requests. Ask your AI to publish a claim before editing. Before sustained thinking or editing, claim the goal, topics and planned paths. If paths or topics overlap, coordinate directly with the other contributor; pause only the overlap and queue unresolved decisions.
2. **Use LCC (lowerCamelCase).** Write `docs/retryPolicy.md`, `tests/testRetryPolicy.py` and `nextStep`. Preserve `README.md`, `AGENTS.md`, GitHub paths, existing schema keys and original evidence bytes. See [naming and placement](docs/naming.md).
3. **Navigate evidence efficiently.** Start with the [research graph routes](repoGraph/routes/index.md) or the [local graph commands](docs/repoGraph.md); use global search if a topic misses evidence. Open the linked original before relying on a finding. Add new research to the canonical [source registry](sources/README.md), pending decisions to the queue and approved decisions to the ledger. Refresh derived graph and governance views within the claimed task. Follow the [worked example](docs/examples.md) for task IDs, commands and checks.
4. **Verify and merge.** Self-check routine work and merge after checks; peer review only when concurrently editing overlapping scope. Leave progress, tests, risks and next steps in the task handoff. Refresh main and recheck after concurrent edits. See the [review and merge rules](collaboration/workflow.md).

## Experiments and research

For evidence discovery, use [repoGraph](docs/repoGraph.md) rather than reading every research report or the complete source index. The graph is data, not governance; consult the actual decision, hold and notice records before taking action.

If the answer depends on our model, tasks, code or costs, start in the [experiment backlog](docs/experiments/backlog.md). Add a comparison and the observation that would change the decision. Use the [trial template](docs/experiments/trialTemplate.md) when planning a run. A backlog entry alone grants no permission to run it.

For mixed questions, research only the unresolved external method or evidence question. Record a local comparison in the experiment backlog if explicitly within scope. Do not automatically file a lead or run a trial.

All authorized research must use the current [Tool Belt Smart Research protocol](https://github.com/That1Gunner560/Tool-Belt/blob/main/tools/research/SKILL.md) directly. The remaining Bonsai [scouting and lead workflow](docs/researchProtocol.md) is opt-in: do not check, create, investigate, close or route lead issues, or queue/approve allocations on ordinary repo access or routine research. Explicit scouting uses the priority queue, evidence and deduplication; an explicitly requested lead operation uses its declared scope. Optional scout/deep budgeting applies only to a requested profile. Preserve ordinary evidence and authorization checks; no automatic queue processing or additional allocation.

## Keeping each other current

When a convention changes, update this guide and the relevant instructions in the same pull request. Add a [team notice](docs/protocol.md#team-notices) for important changes such as a new approval rule, a breaking migration, a work freeze or a required upgrade. Say what changed, why it matters and what each person should do. Routine edits stay in the normal changelog.

Your AI checks on your next repository interaction. Each person needs their own GitHub account. [Shared receipts](docs/teamUpdates.md) follow that account across devices. Repository readers can see your GitHub ID, username, delivered and acknowledged notice IDs and recording times. You may request read-only mode. Private fallback can repeat notices across devices. There is no background messenger.

Find a person's work in [changeLog.md](changeLog.md) or use the [history filters](docs/teamUpdates.md#who-changed-what). GitHub identifies the submitting account. Agent names are reported separately.

The [optional requester-provenance mechanism](docs/teamUpdates.md#requested-by-prospective-recording) distinguishes a verified human request from contributor identity and scope authority. Owner approved prospective recording only; older or unknown requester information must remain unrecorded.
