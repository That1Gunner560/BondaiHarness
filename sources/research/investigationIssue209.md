# #209 | Keep build dependency claims specific to the selected configuration
Task261231022320 · normal · external methods review only.

**Decision:** For a build-aware retrieval adapter, index an edge between configured target instances, not just two labels. Record source snapshot, build system, top-level target and invocation options, both endpoint configuration IDs, and evidence kind (configured, planned, or observed). Attribute an introducing command/location only when the build system explicitly links that origin to this edge in the same generated configuration. Otherwise preserve the dependency with origin unknown; a matching line of source text is not evidence of origin. Never promote configured/planned to executed or passed. Do not build a generic cross-stage provenance graph on this evidence.

**Primary evidence:** [Bazel cquery](https://bazel.build/query/cquery) documents evaluated selection, label/configuration pairs, and transitions that can give a dependency a different configuration than its parent. The top-level query universe and aspect settings affect coverage. cquery explicitly does not report build actions. [CMake File API](https://cmake.org/cmake/help/latest/manual/cmake-file-api.7.html) documents a versioned codemodel with a backtrace graph, and a reply index written after successful generation with generator/version information. Prefer following the current index rather than globbing old replies. The reviewed excerpt does **not** establish per-edge or per-flag backtrace completeness. A generated reply establishes generation, not execution, runtime activation or test success.

**Applicability and cost:** Use only for projects where matching configured metadata already exists or an analysis pass is explicitly authorized. Per-configuration analysis and indexing multiply cost across variants; indexing all possible variants is unnecessary for the requested target. If flags, snapshot, top-level universe or generator response do not match, do not assert active edges or infer absence. Never waive build or test verification. #86 addresses safe artifact reuse; this lead changes context selection and attribution, not cache keys or verdict reuse.

**Smallest proposed comparison (unrun):** One tiny Bazel target switches between two distinct library labels via one flag. Across the two flag values, compare a source-only union of dependencies against configured extraction with matching top-level target. Independently specify which branch is expected per flag. Count inactive branches incorrectly presented as active, omitted active branches, and extraction time. In both conditions, assert that no configured edge alone is presented as executed, passed, or source-attributed without an explicit origin. No fixture, trial, implementation, spending or adoption was performed or authorized.

**Scope:** Unverified scout pointers: aquery action plans, runtime configuration paper, Clang compilation database use, TypeChef cross-configuration fact checking, and cross-stage identity paper. CMake exact command-origin coverage is also unverified; the evidence supports optional origin with abstention, not universal attribution.

researchStatus: experimentRequired (bounded external decision complete)
stopReason: The primary docs distinguish configuration-specific reachability from execution sufficiently to decide what claims to permit. Returned CMake excerpt supports only a qualified optional origin; remaining questions do not block the decision.
budgetUsed: 4 total retrieval requests: 2 repository records (#209, #86), 2 external primary-document URLs (Bazel cquery, CMake File API) in one batch; no repeat/failed requests and no follow-up search. Estimated under 4,000-token working ceiling; actual token count unknown.
remainingWork: Confirm adapter-specific edge-to-backtrace coverage only if a CMake adapter is selected, and measure Bonsai benefit before adoption.
experimentProposals: E22/E19 proposed refinement, two-configuration stale-branch comparison; unrun.
followUpLeads: None queued.
allocationRequests: None.
Changes an attribution rule; applicability is build-system-specific, with no measured local gain.
