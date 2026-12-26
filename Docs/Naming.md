# UCC naming and placement

**UCC = UpperCamelCase**, also called PascalCase. Start each word with a capital, concatenate words and keep extensions lowercase. Prefer `ApiAdapter`, `AiReview`, `GitHub` and `G2Probe`. Use one spelling across both agents. Use descriptive names with stable IDs where relevant. Put dates and revisions in records unless naming distinct evidence.

| Content | Use | Avoid |
| --- | --- | --- |
| Guides and design explanations | `Docs/RetryPolicy.md` | `docs/retry_policy.md` |
| Governance and proposals | `Governance/Queue.md` | A parallel backlog in a README |
| Coordination and handoffs | `Collaboration/Tasks/Task123456789012.json` | Separate personal scratch logs |
| New research or owner evidence | `Sources/Research/CacheStudy.md`, `Sources/Owner/RetryApproval.txt` | Editing old evidence |
| Shared utilities and tests | `Tools/MeasureCache.py`, `Tests/TestMeasureCache.py` | `tools/measure-cache.py` |
| Future approved runtime | `Src/Adapters/RequestBuilder.py` | Production code under Docs or Sources |
| Branch, new shared field | `Task123456789012`, `NextStep` | `task/123`, `next_step` |

Use the same convention for new project-defined public types and schema names. Retain language conventions for internal symbols, framework hooks, external API names and existing schema keys. Python tests use `Test*.py` and `test_*` methods. Exact contracted names take precedence over cosmetic changes.

## Intentional exceptions

- Keep `README.md`, `AGENTS.md`, `main`, Git dotfiles, `.github/workflows/` and `.github/pull_request_template.md` as existing entry points. Leave the GitHub repository name unchanged.
- Source originals predating C002 retain their received basenames. For new originals with incompatible names use a UCC storage name and record the original filename in the registry origin. Preserve the bytes. Do not rename content inside archives.
- Prior ledger entries preserve original path strings. [Approved.json](../Approved.json) and [Sources/README.md](../Sources/README.md) resolve current locations. Old entries are historical even if a tool displays a stale link.
- Task IDs, Git SHAs, old IDs and existing field names such as `required_files` retain their formats. Use task-scoped IDs for new records.

The checker rejects lowercase starts, separators, case collisions, unsupported extensions and reserved device names. Review word boundaries and meaning manually. For a case-only rename on Windows or macOS, use `git mv` through a unique temporary name and inspect the staged paths.
