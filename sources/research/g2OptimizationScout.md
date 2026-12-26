# Which G2 optimizations merit deeper tests?

26 December 2026 · Codex scout · [G2 playbook](../archive/bonsaiG2Playbook.html)

The first experiment I would prioritize is whether one extra caller removes a full model request. Compare the same cross-module failure with and without that caller, keeping all required facts. Count requests, elapsed time, observed usage and behavior still passing after a follow-up change. Track reads that would have shared a request with another action. They offer little opportunity to eliminate a turn.

## Findings and open leads

- [Evidence selection · #5](https://github.com/That1Gunner560/BondaiHarness/issues/5). [Context Has a Price](https://arxiv.org/abs/2611.22238) reports 18–34% fewer search and read commands alongside 33–42% higher modeled cost under a tenth-price cache assumption. [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) reports that extra repository guidance can encourage wider exploration. Measure the extra work optional guidance induces, keeping required policies in force. Test a single caller separately from broad evidence packages.
- [Recovery · #6](https://github.com/That1Gunner560/BondaiHarness/issues/6). [Continue or Restart?](https://arxiv.org/abs/2610.35971) found early predictions weak at distinguishing attempts on the same issue. Compare one diagnostic with continuation and fresh context on identical code. For a retry mismatch, check both the policy and its consumer. Different values narrow the search to the path between them. Count productive runs disrupted as well as failures rescued.
- [Local tools · #7](https://github.com/That1Gunner560/BondaiHarness/issues/7). [Tool-Making and Self-Evolving LLM Agents](https://arxiv.org/abs/2607.08010) evaluated reusable operations in alarm handling. Check whether diagnostic sequences recur often enough in coding to justify a versioned helper. Compare ordinary batching first and charge for upkeep and fallback.

## Limits

Four indexed abstract or excerpt reads out of four. No further round out of one allowed. Shared estimated ceiling of 4,000 research tokens, actual use unknown. No full-paper review or Bonsai trial. G1 baseline remains open under Q001. See each issue for comparators and stop conditions. No design or implementation change.
