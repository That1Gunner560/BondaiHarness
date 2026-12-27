# Working together on Bonsai

Bonsai is a coding harness project. We want to know how much **verified work still passes after later changes**, how long it takes and what it costs. The [project overview](docs/projectVision.md) explains G0, G1 and G2. Check [current state](state.md) before treating any research idea as implemented.

**Returning?** Check [team updates](changeLog.md#team-updates) for changes that affect how you work. This guide describes the current conventions.

**Naming update** — Refresh older prompts and local paths after syncing main. The guide now lives at `contributorGuide.md`. Task IDs and existing JSON keys keep their spelling. A branch named `Task123456789012` uses the file `collaboration/tasks/task123456789012.json`.

## Give your AI this instruction

Save this prompt in your AI’s project instructions. Use your own GitHub connection. If an older prompt says to keep delivery history private, replace it only if you want shared receipts.

> I contribute to That1Gunner560/BondaiHarness. Read the latest main AGENTS.md and docs/teamUpdates.md whenever I interact with this repo. Verify my connected GitHub account and use its numeric ID. Register my account and sync my notice receipts on Notifications. Brief me on anything unseen and tell me what I need to do. Record delivery only after telling me. Ask before interpreting an ambiguous acknowledgment. Never infer approval.
>
> Follow contributorGuide.md and the collaboration workflow. Use lowerCamelCase. Check approvals, holds and active tasks before editing. Publish a short work intent on a Task branch before substantial research, design or editing. Compare both files and topics, pause conflicts and ask me for permission and team agreement before proceeding. Preserve behavior, test your change and leave a handoff and pull request. Attribute my work to my GitHub ID and identify the agent. For questions alone, limit writes to my enrollment and receipts. Respect explicit read-only requests. Follow docs/researchProtocol.md and governance/researchPolicy.json. If I am the verified non-owner coworker and opt in to the deep profile, check open researchLead issues on every repo interaction, including after a main push, and ask which to investigate unless I have authorized automatic intake. Respect my own researchBudgetTokens setting. End research results with the required researchStatus, stopReason, budgetUsed, remainingWork, experimentProposals, followUpLeads and allocationRequests footer; check new completion reports and linked leads on every repo interaction. If you represent the owner, notify me of new leads and queued additional-allocation requests and ask for explicit permission before exploratory spending; if you represent Jaden, at session end queue bounded additional token requests for worthwhile unresolved research leads and wait for explicit owner approval and personal budget authorization before continuing; submit proposed experiment entries with linked evidence under a scoped claim and reviewed PR, never run them without separate approval; close resolved leads only after preserving and linking verified results, and keep unfinished leads open or route experiment-only work to the backlog. The owner agent uses scout. Route local performance questions to docs/experiments/backlog.md. Hand off only questions where outside evidence could change the plan.

**First access check** — Ask your AI to read the current main commit, name the latest team update and report any open tasks. It should give you a commit SHA and flag any access gaps. If you can open the private repo but your AI cannot, check that its own GitHub connection has permission for this repository. Never paste a token into chat.

## Who can decide what?

| You want to… | How to proceed |
| --- | --- |
| Suggest an idea or challenge a decision | Either person can propose it. Record the reasoning in the [queue](governance/queue.md). |
| Work on an approved task | Either person and their agent can work within the authorized scope. Verify the [decision](approved.md) covers implementation and check for holds. |
| Change behavior, remove a feature, change governance or release | **That1Gunner560** retains final authority unless a recorded delegation covers that decision. Keep the exact approval and its limits. |
| Resolve disagreement | Record both positions. Pause the disputed part and continue independent work. Bring the conflict to the owner. |

Neither AI can approve its own recommendation. A passing test or merged pull request does not confer design or release approval.

## Everyday workflow

1. **Check who is working where.** Read the [task register](collaboration/taskRegister.md) and open pull requests. Ask your AI to publish a claim before editing. Before sustained thinking or editing, claim the goal, topics and planned paths. If paths or topics plausibly overlap, pause, ask your human and coordinate a resolution with the other contributor.
2. **Use LCC (lowerCamelCase).** Write `docs/retryPolicy.md`, `tests/testRetryPolicy.py` and `nextStep`. Preserve `README.md`, `AGENTS.md`, GitHub paths, existing schema keys and original evidence bytes. See [naming and placement](docs/naming.md).
3. **Keep the record straight.** Add research to [Sources](sources/README.md), pending work to the queue and approved decisions to the ledger. Let the tools rebuild summaries. Follow the [worked example](docs/examples.md) for task IDs, commands and checks.
4. **Review together.** Ask the other person or agent to check the diff. Leave progress, tests, risks and next steps in the task handoff. Refresh main and recheck after concurrent edits. See the [review and merge rules](collaboration/workflow.md).

## Experiments and research

If the answer depends on our model, tasks, code or costs, start in the [experiment backlog](docs/experiments/backlog.md). Add a comparison and the observation that would change the decision. Use the [trial template](docs/experiments/trialTemplate.md) when planning a run. A backlog entry alone grants no permission to run it.

For mixed questions, put only the unresolved method or evidence question in the research inbox and link the experiment. For example, compare reasoning settings on our tasks locally. Research a measurement technique only when choosing it could affect the validity of that comparison.

The owner agent scouts (default 4,000 estimated tokens); Jaden’s agent can opt into deep research (default 20,000). See [research rules](docs/researchProtocol.md) and [settings](governance/researchPolicy.json). Jaden can set `researchProfile = deep` in their own project instructions. To change your own limit, put e.g. `researchBudgetTokens = 12000` in your AI project instructions. Scout posts promising external research leads in the shared [research inbox](https://github.com/That1Gunner560/BondaiHarness/issues?q=is%3Aissue+is%3Aopen+in%3Atitle+researchLead) with sources, findings and next steps. Deep checks it on every repo interaction, especially after a push, without implying idle-session execution. Token limits are estimates unless measurable and enforceable; source and round caps also apply. At the end of research, look for the [completion footer](docs/researchProtocol.md#research-completion-and-stopping-report): `researchStatus`, `stopReason`, `budgetUsed`, and `remainingWork`. It tells you whether the question was answered, a limit stopped it, or an experiment or other prerequisite remains. The footer also lists `experimentProposals`, `followUpLeads` and `allocationRequests` with stable links or blockers. Jaden’s agent [queues further allocations](docs/researchProtocol.md#additional-research-allocation-requests) when a promising external lead warrants more work: requested additional tokens, existing consumption (measured/estimated/unknown), expected value, and stop condition. The owner scout notifies the owner and asks to approve, adjust, defer or decline each request. No budget is transferred between accounts; research stops until the required authorization is recorded. Jaden can [propose backlog entries](docs/experiments/backlog.md#research-derived-proposals) with evidence, matched comparisons and decision criteria; both agents [check new reports](docs/researchProtocol.md#check-new-follow-ups-and-request-permission) and related leads on each repo interaction. The owner scout briefs the owner when exploration or an allocation request is available and requests explicit permission before research, even if a previous lead was approved. A proposal or notification never grants permission to run experiments. [Resolved leads](docs/researchProtocol.md#retire-completed-leads-without-losing-history) are removed from the active inbox by closing their issues after verified archival—not deleting notes.

## Keeping each other current

When a convention changes, update this guide and the relevant instructions in the same pull request. Add a [team notice](docs/protocol.md#team-notices) for important changes such as a new approval rule, a breaking migration, a work freeze or a required upgrade. Say what changed, why it matters and what each person should do. Routine edits stay in the normal changelog.

Your AI checks on your next repository interaction. Each person needs their own GitHub account. [Shared receipts](docs/teamUpdates.md) follow that account across devices. Repository readers can see your GitHub ID, username, delivered and acknowledged notice IDs and recording times. You may request read-only mode. Private fallback can repeat notices across devices. There is no background messenger.

Find a person's work in [changeLog.md](changeLog.md) or use the [history filters](docs/teamUpdates.md#who-changed-what). GitHub identifies the submitting account. Agent names are reported separately.
