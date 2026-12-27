# Issue 16 — constrained structured rename versus ordinary contextual edits

**Status:** Existing preparation evidence archived for review. This is a
methods recommendation and a narrowly scoped synthetic feasibility observation,
not a Bonsai performance trial, product implementation, approved interface,
allocation, release or benchmark improvement.

**Scope:** [research lead #16](https://github.com/That1Gunner560/BondaiHarness/issues/16)
and the [published archival claim](https://github.com/That1Gunner560/BondaiHarness/tree/Task261226200205)
([issue receipt](https://github.com/That1Gunner560/BondaiHarness/issues/16#issuecomment-8111407129)).
The prior preparatory comparison was separately authorized local work; its
results are not the result of an official Bonsai trial. This archive records
already inspected source locators and independently verified synthetic facts;
no further source retrieval, model request or experiment run is included.

**Pinned context:** [main 3d85dbc0](https://github.com/That1Gunner560/BondaiHarness/tree/3d85dbc0aa30594290750a8e1102e6551848ec05),
S010 implementation proposal, S018 G2 playbook and existing decision IDs
D243359284510N02–N03, D297162547456N01 and D860017756807N02. Q001 remains
open: the actual comparable G1 revision, authorized workload and independent
evaluation must be established before a Bonsai performance claim.

## Methods recommendation

Start with ordinary exact-context text edits as the general reviewed path.
For a narrowly defined symbol rename with trustworthy binding evidence, consider
an optional structured adapter. Its one logical operation must resolve into
explicit reviewer-visible concrete edits, each tied to the intended workspace,
all document revisions and exact content preimages. Use the same independent
scope, approval, validation, conflict, transaction/recovery and test controls
for both representations. If binding evidence is ambiguous or unsupported,
return a hold or an explicit reviewed contextual edit; do not guess, globally
replace text or expand scope. Do not make a general semantic editing engine a
prerequisite for building G1.

A typed request can express intent once rather than repeat contextual strings,
but carries a schema and a trusted resolver cost. It is not inherently more
correct, safer or cheaper. An ordinary contextual edit is not a naive global
search/replace. Exact preimage, scope, independent validation and atomicity
matter regardless of the representation. Reviewers need the resolved patch,
not merely a compact instruction.

## Previously inspected external evidence (method pointers)

- [Language Server Protocol 3.17, WorkspaceEdit](https://github.com/microsoft/language-server-protocol/blob/gh-pages/_specifications/lsp/3.17/types/workspaceEdit.md)
  is a practical interface precedent. It distinguishes plain text changes from
  document changes and resource operations, supports versioned text-document
  edits and capability-dependent failure handling. Treat language-server output
  and client capability as evidence to verify, not a guarantee of atomic
  application or binding correctness. This is not an LSP implementation claim.
- [Aider benchmarks](https://aider.chat/docs/benchmarks.html) supply a primary
  benchmark-method pointer for evaluating model editing on actual coding tasks.
  Distinguish format adherence from task correctness; edit format performance
  depends on the model. This is useful comparison context, not a
  matched Bonsai test of a semantic rename, and no cross-model or token advantage
  is inferred here.
- [SWE-Edit, arXiv:2604.26102](https://arxiv.org/abs/2604.26102) and
  [AdaEdit, arXiv:2604.27296](https://arxiv.org/abs/2604.27296) are prior
  literature-method locators relevant to edit-interface evaluation. SWE-Edit
  studies separation of viewing from editing and adaptive edit formats; AdaEdit
  studies syntax-coherent blocks/functions and adaptive edit representation.
  Their measurements, workloads and resource assumptions are not local Bonsai data.
  This archival note deliberately does not import numeric effects or infer
  transferable effectiveness from their existence. Reuse as comparison
  design context only, with source-specific methods verified before any later
  authorized trial.

## Existing synthetic development-support feasibility evidence

The fixture used a deliberately closed two-file Python grammar: one provider
function definition, one unaliased import and one call; unrelated functions,
comments and a string literal containing the old name are preserved. The typed
representation derives exactly three name-token spans; the exact-context
baseline supplies three corresponding contextual replacements. Both share the
same binding admission and output validation and apply through one local
SQLite transaction. The final byte validator uses the typed span planner;
separate hard-coded expected-byte and actual isolated synthetic Python runtime
checks help address circularity on these fixtures. This is not general language
binding analysis or distributed/native-filesystem multi-document atomicity.

The original v1 suite passed 20/20 tests as written. Independent review then
identified an important **cross-workspace replay defect**: with identical
initial document bytes and revisions, a manifest minted for workspace A could
be accepted in independent workspace B, in both representations. The original
finding was preserved. The revised v1.1 fixture added a generated logical
workspace UUID to the trusted local journal, manifest and receipt, checked
inside the same transaction before any effect. It explicitly rejected stale
v1 format and missing or wrong workspace identity. Ordinary identity mutation
was denied within the fixture schema; it is not an authenticated or OS-backed
identity, capability or security boundary, and a copied database can preserve
its logical identity.

Revised v1.1: 24/24 tests passed and were separately rerun by an independent
reviewer. The A-to-B negative test verified zero mutations and zero receipts;
fresh correct-target requests in both workspaces succeeded. Both modes also
rejected stale revision/content, duplicate or unsupported bindings,
destination conflict, missing document/version, unsupported extra document,
and invalid partial/overlapping edits. A real synthetic subprocess interruption
after the first uncommitted document update left both stored documents and
receipt count unchanged on reopening. Concurrent same-manifest attempts
produced one commit and one conflict; committed replay was refused. These are
trusted local synthetic SQLite effects rather than native Windows or remote
workspace claims.

The v1.1 canonical comparison, including logical workspace and document
preimages in both compact JSON requests:

| Measure | Typed rename | Exact contextual edit |
| --- | ---: | ---: |
| Compact request bytes | 346 | 654 |
| Requested logical operations | 1 | 3 |
| Resolved concrete edit spans | 3 | 3 |
| Resolved preimage bytes in spans | 33 | 77 |
| Resolved replacement bytes in spans | 33 | 77 |
| Output bytes across documents | 332 | 332 |
| Documents changed | 2 | 2 |
| Renamed name tokens | 3 | 3 |

Both produced byte-identical expected output and passed isolated execution of
the same known synthetic Python fixture. Two fresh-source variations (spacing
and parenthesized import; a docstring with repeated declaration-like text)
passed with the typed binder. The baseline initially refused the missing or
ambiguous context and a corrected fresh exact context also passed to the same
expected bytes. This is a useful example of an intent adapter reducing request
representation in a narrow setting, not evidence that text patches cannot
handle those cases. The 346 versus 654 bytes are not model tokens, API usage,
wall-clock agent time, total editing cost, reviewer effort or a measured speedup.
There were no live providers, model-generated patches, hidden evaluation
fixtures or measured repair turns in this comparison.

## Smallest useful future comparison, not authorized here

If the reviewed architecture has a trustworthy binding provider, compare a
single narrowly specified rename adapter with the ordinary exact-context path
on the same representative held-out fixtures. Freeze the target workspace
identity, revisions, materialized inputs, allowed operations, models and
settings (if a model is evaluated), evaluator, budget and independent acceptance
criteria. Include ambiguous references, conflicting destination names, stale
versions, partial failures at each recoverable boundary, legitimate formatting
variation and protected/unrelated behavior. Use the same governance and
recovery path in each arm, including failure reporting and reviewed fallback.

Measure actual correct changes without protected regressions, first-attempt
acceptance, number of clarification/rejection/repair turns, successful recovery
without duplicate side effects, reviewer effort and full realized time/usage
including resolver and verification cost. Preserve unsuccessful and inconclusive
attempts. Require positive correctness and repair-cost evidence beyond a shorter
request; if the benefit disappears with a fair contextual baseline, if binding
confidence cannot be established, or if any protected behavior is lost, keep
ordinary reviewed edits. Budget/caps and run authority must be established
separately; do not adopt from this feasibility fixture.

The useful open question is now local comparative evidence, not a request for
more external-source rounds; route a reviewed candidate through the existing
experiment backlog intake only if the owner wants a separately authorized
trial. No experiment ID, backlog row, lead disposition or project behavior is
changed by this archive.

```text
researchStatus: experimentRequired
stopReason: narrow interface recommendation and existing preparation evidence archived; correctness and full repair cost require controlled local comparison; owner review pending.
budgetUsed: prior read-only literature method locators and separately authorized synthetic preparation; exact cumulative source/round/token counters and token-limit status unknown; no new source retrieval, model request, allocation or official trial here; no claim of cumulative budget compliance.
remainingWork: independent owner review; Q001 comparable baseline and separately authorized resource-capped local comparison with independent evaluation if pursued.
experimentProposals: candidate comparison of one version-bound typed rename adapter and ordinary exact-context edit, proposed/unrun; no new experiment ID or backlog edit.
followUpLeads: none.
allocationRequests: none; remaining question requires local comparative evidence.
```
