# #262 — Record what a documentation example actually tested
Task261231025820 | Normal priority. Research only; no example execution, code change, paid work, or adoption.

**Distinct decision.** #94 already deals with matching a dependency release, and #242 checks a helper against every requested behavior. Even with the correct release and exact symbol, a passing documentation test can mean the displayed snippet was *supposed to fail compilation*, or only compiled and was never run. Do not promote published examples to “working usage” from their rendered text or an aggregate green test result.

**Primary evidence.** The [Rustdoc Book, Documentation tests](https://doc.rust-lang.org/stable/rustdoc/write-documentation/documentation-tests.html) documents hidden source lines and generated wrapper/crate setup, plus five meanings: normal (compile and execute), no_run (compile only), compile_fail (expected compiler rejection), should_panic (expected panic) and ignore (not tested). An ordinary successful run with no assertion is not proof of an application-specific outcome. An expected failure cannot establish the reason for failing from the success flag alone. The manual describes tool semantics, not retrieval effectiveness or Bonsai performance.

**Proposed minimum.** Present a release/source anchor and rendered block; attach the raw block including hidden setup, edition/target and declared test mode by reference. Independently store observed outcome and provenance if available. A mode declaration is not an observed result. Hosted reading can label expected modes without a compiler; missing source, environment or per-case run evidence stays unknown. Local evidence could come from previously authorized records tied to the exact revision/configuration. Do not execute third-party examples during retrieval. This adds source-to-render mapping and target-aware cache invalidation; avoid sending full setup unless necessary.

**Scope limits.** A docs inventory might locate a named symbol but is not evidence a code path ran. The Sphinx versioned inventory, executable knowledge units (2608.16295), cross-language semantic summaries (DOI 10.1145/3324884.3416558), and CrossLink integrity index were not independently verified here. No cross-language integrity, ABI, performance or portability claim. Prefer one Rust example-type distinction to a new general-purpose index until measured.

**Proposed fixture, not run.** Extend the earlier release-matched helper comparison, holding model, context budget and release constant. Pair superficially identical blocks that differ in hidden setup or expected mode, with normal asserted positive cases, compile-only, expected rejection, expected panic, skipped and missing-observation controls. Compare rendered snippet + version against the same with source/setup reference, mode and per-case evidence. Blind-label whether each actually establishes an ordinary successful run, separately whether it establishes the requested behavior. Record false runtime claims, lost true positives, abstentions, added tokens and latency. Retain the richer metadata only if it reduces false claims without merely shifting them to abstentions on verified positives. No new experiment ID.

researchStatus: experimentRequired
stopReason: Rustdoc's documented counterexamples settle the narrow evidence-labeling decision; local usefulness is unmeasured.
budgetUsed: 4 retrieval targets total: 3 internal GitHub records (#262 and the #94 and #242 research files) and 1 external primary document; 0 repeats, 0 failures, 1 source round after intake. Estimated token ceiling 4,000; actual usage unknown.
remainingWork: Run the comparator only if separately authorized. The other intake methods remain unverified.
experimentProposals: Unrun source/mode/observation fixture above, as a refinement of existing versioned-helper evaluation.
followUpLeads: none
allocationRequests: none
