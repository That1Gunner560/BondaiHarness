# #397 | Give each subprocess an explicit input owner
Task261231035128. Normal-priority methods review; no Bonsai implementation, trial, adoption or repository change.

Decision: treat control-input isolation as a correctness contract, daemon scope as a build-system choice, and output batching as a latency/throughput choice. Do not roll them into one optimization. For a noninteractive child, propose disconnecting stdin or supplying a private finite input stream. For a genuinely interactive child, provide a deliberately routed input channel/PTY; never silently repurpose the agent control stream.

Evidence: [Python subprocess documentation](https://docs.python.org/3/library/subprocess.html) distinguishes default inherited streams, DEVNULL and private pipes. It establishes that isolation is implementable, not that Bonsai has a defect. [Aider issue 5624](https://github.com/aider-ai/aider/issues/5624) documents a reporter's Windows non-TTY case with per-character reads and flushes and a proposed block-read path. This is a motivating case, not a portable effect estimate or proof of adoption. [DoorDash engineering account](https://careersatdoordash.com/blog/automating-feature-flag-cleanup-at-scale-with-a-multi-agent-llm-system/) describes parallel worktrees; the specific daemon mitigation was not independently confirmed in the retrieved extract. A separate checkout alone is not proof of a separate daemon.

Overlap: #84 covers repeatable setup; #97 covers admission under contention. Unlike either, this lead asks whether the right reader gets the bytes and the right worktree gets the artifacts. Bound the producer backlog separately (#385) and retain per-stream completion semantics (#361).

Unrun comparator: change one boundary at a time. (a) Have a harmless child read input while synthetic control messages arrive; compare inherited stdin to null/private stdin, recording control-message losses and exact bytes received by the child. Check intentional interactive input separately. (b) Run simultaneous builds with identically named but distinguishable outputs against clean isolated references, varying shared daemon vs per-worktree daemon/cache vs no daemon where supported; control warm/cold state. Compare artifact contents, status and elapsed time. (c) Use a large burst, sparse no-newline prompt and split multibyte output on separate stdout/stderr. Compare per-character flush with bounded reads of available bytes plus a short flush deadline. Preserve decoder state/order within each stream and test EOF and cancellation. Measure first-visible-prompt delay, throughput, peak queued bytes and CPU. A blocking read waiting to fill a chunk is not equivalent. Require exact expected output and attribution before comparing speed. No numeric threshold or cross-platform effect is established.

researchStatus: experimentRequired
stopReason: Primary evidence distinguishes the three decisions; marginal literature cannot establish local behavior.
budgetUsed: Four external retrievals, including one follow-up; estimated ceiling 4,000 tokens, actual token usage unknown.
remainingWork: Identify the actual Bonsai launch paths and relevant daemon, then run paired controls on supported hosts.
experimentProposals: Attach the input/daemon/output comparisons above to existing workspace and stream experiments without assigning a new experiment ID.
followUpLeads: None.
allocationRequests: None.
