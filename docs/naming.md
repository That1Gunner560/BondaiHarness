# LCC naming and placement

**LCC = lowerCamelCase**. Start with a lowercase letter. Capitalize each following word, omit separators and keep the extension lowercase. Examples include `apiAdapter`, `aiReview`, `gitHub` and `g2Probe`. Use one spelling across both agents. Use descriptive names with stable IDs where relevant. Put dates and revisions in records unless naming distinct evidence.

| Content | Use | Avoid |
| --- | --- | --- |
| Guides and design explanations | `docs/retryPolicy.md` | `docs/retry_policy.md` |
| Governance and proposals | `governance/queue.md` | A parallel backlog in a README |
| Coordination and handoffs | `collaboration/tasks/task123456789012.json` | Separate personal scratch logs |
| New research or owner evidence | `sources/research/cacheStudy.md`, `sources/owner/retryApproval.txt` | Editing old evidence |
| Shared utilities and tests | `tools/measureCache.py`, `tests/testMeasureCache.py` | `tools/measure-cache.py` |
| Future approved runtime | `src/adapters/requestBuilder.py` | Production code under docs or sources |
| New shared field | `nextStep` | `NextStep`, `next_step` |

Use the same convention for new project-defined public types and schema names. Retain language conventions for internal symbols, framework hooks, external API names and existing schema keys. Python tests use `test*.py` and `test_*` methods. Exact contracted names take precedence over cosmetic changes.

## Intentional exceptions

- Keep `README.md`, `AGENTS.md`, `main`, Git dotfiles, `.github/workflows/` and `.github/pull_request_template.md` as existing entry points. Leave the GitHub repository name unchanged.
- Use a lowerCamelCase storage name and record the original filename in the registry origin. Preserve the bytes. Do not rename content inside archives.
- Prior ledger entries preserve original path strings. [approved.json](../approved.json) and [sources/README.md](../sources/README.md) resolve current locations. Old entries are historical even if a tool displays a stale link.
- Keep the `Notifications` branch, Task IDs and matching branches, Git SHAs and existing schema keys such as `TaskId` and `required_files` stable. For example, branch `Task123456789012` owns `collaboration/tasks/task123456789012.json`. Use LCC for new fields and classification values. Use task-scoped IDs for new records.

The checker rejects uppercase starts, separators, case collisions, unsupported extensions and reserved device names. Review word boundaries and meaning manually. For a case-only rename on Windows or macOS, use `git mv` through a unique temporary name and inspect the staged paths.
