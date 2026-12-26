# Working together on Bonsai

Bonsai is a coding harness project. We want to know how much **verified work still passes after later changes**, how long it takes and what it costs. The [project overview](Docs/ProjectVision.md) explains G0, G1 and G2. Check [current state](State.md) before treating any research idea as implemented.

**Returning?** Check [team updates](ChangeLog.md#team-updates) for changes that affect how you work. This guide describes the current conventions.

## Give your AI this instruction

Replace the bracketed text, then paste this into your AI’s project instructions so it applies across sessions.

> I’m [your GitHub username], contributing to That1Gunner560/BondaiHarness. At each interaction involving this repo, check the latest main branch for AGENTS.md and unseen team updates before answering or editing. Brief me once on anything I missed and tell me what I need to do. Keep my delivery history private. If access fails, tell me what you couldn’t verify.
>
> Follow ContributorGuide.md and the linked workflow. Use UpperCamelCase. Check current approvals, holds and other agents’ tasks before editing. Work only within authorized scope. Claim files on a Task branch, preserve existing behavior, test the change and leave a handoff and pull request. Distinguish proposals from approvals. If all I ask for is an explanation, don’t change the repo.

**First access check** — Ask your AI to read the current main commit, name the latest team update and report any open tasks. It should give you a commit SHA and flag any access gaps. If you can open the private repo but your AI cannot, check that its own GitHub connection has permission for this repository. Never paste a token into chat.

## Who can decide what?

| You want to… | How to proceed |
| --- | --- |
| Suggest an idea or challenge a decision | Either person can propose it. Record the reasoning in the [queue](Governance/Queue.md). |
| Work on an approved task | Either person and their agent can work within the authorized scope. Verify the [decision](Approved.md) covers implementation and check for holds. |
| Change behavior, remove a feature, change governance or release | **That1Gunner560** retains final authority unless a recorded delegation covers that decision. Keep the exact approval and its limits. |
| Resolve disagreement | Record both positions. Pause the disputed part and continue independent work. Bring the conflict to the owner. |

Neither AI can approve its own recommendation. A passing test or merged pull request does not confer design or release approval.

## Everyday workflow

1. **Check who is working where.** Read the [task register](Collaboration/TaskRegister.md) and open pull requests. Ask your AI to publish a claim before editing. If paths overlap, agree on one writer or split the work.
2. **Use UCC (UpperCamelCase).** Write `Docs/RetryPolicy.md`, `Tests/TestRetryPolicy.py` and `NextStep`. Preserve `README.md`, `AGENTS.md`, GitHub paths, existing schema keys and original evidence names. See [naming and placement](Docs/Naming.md).
3. **Keep the record straight.** Add research to [Sources](Sources/README.md), pending work to the queue and approved decisions to the ledger. Let the tools rebuild summaries. Follow the [worked example](Docs/Examples.md) for task IDs, commands and checks.
4. **Review together.** Ask the other person or agent to check the diff. Leave progress, tests, risks and next steps in the task handoff. Refresh main and recheck after concurrent edits. See the [review and merge rules](Collaboration/Workflow.md).

## Keeping each other current

When a convention changes, update this guide and the relevant instructions in the same pull request. Add a [team notice](Docs/Protocol.md#team-notices) for important changes such as a new approval rule, a breaking migration, a work freeze or a required upgrade. Say what changed, why it matters and what each person should do. Routine edits stay in the normal changelog.

Your AI should brief you on the next repository interaction, including a question that requires no edits. This depends on the AI reading the instructions. There is no background messaging service. A different device or an AI without durable private storage may repeat a notice. The [team updates](ChangeLog.md#team-updates) section is always available to check manually.
