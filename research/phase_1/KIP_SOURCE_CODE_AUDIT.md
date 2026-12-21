# Kip Source Code and Paper Audit

**Project:** Azerbaijani Native Computing (ANC)  
**Research phase:** Phase 1 — Prior Art Review  
**Status:** Source and paper audit; current repository snapshot inspected  
**Project:** Kip — Turkish morphosyntactic programming language  
**Repository:** https://github.com/kip-dili/kip  
**Paper:** Korkut, Keles & Akdemir, *Morphosyntactic Programming: Case, Mood, and Type-Directed Disambiguation for Turkish-Like Syntax*  
**Paper:** https://joomy.korkutblech.com/papers/kip.pdf  
**Conference listing:** HATRA 2026

## 1. Executive summary

Kip is the closest conceptual prior art identified so far for the morphology-aware direction being explored in AZERLANG. It does not merely translate programming keywords into Turkish. It uses Turkish inflectional morphology as part of function interfaces, argument-role alignment, overload resolution, type-directed ambiguity resolution, and a syntactic purity/effect boundary.

The paper also presents a Rocq mechanization of a core calculus with machine-checked progress, preservation, and elaboration-correctness results. This is a substantially stronger formal-methods contribution than a surface-language prototype alone.

Kip is explicitly experimental and research/educational in scope, not a production language. Its authors describe limitations including constrained syntax, morphology-related diagnostic complexity, restricted ambiguity resolution, and the lack of a full effect type system.

## 2. Evidence scope and version caution

This audit uses two evidence streams:

1. The research paper and HATRA 2026 conference listing.
2. The public GitHub repository's current `main` snapshot, including Rust source, tests, build configuration, README, and LICENSE.

The paper describes an earlier implementation of approximately 16,000 lines of Haskell plus a small C wrapper, using Megaparsec, TRmorph/Foma, a tree-walking interpreter, and JavaScript code generation. The current repository snapshot inspected here is a Rust project (Cargo package, Rust source tree, Rust compiler backend). The paper and current repository therefore represent different implementation snapshots or a substantial implementation evolution. Do not combine implementation-language claims from the paper with the current repository without stating the version distinction.

The repository was inspected statically. Tests were not executed in this audit.

## 3. Language design

Kip's central design decisions include:

- Turkish noun-case morphology is retained as a typing/elaboration signal.
- Function parameter roles can be marked through case suffixes.
- When case labels distinguish parameters, arguments can be supplied in a non-positional order.
- When case labels do not uniquely distinguish roles, positional order remains relevant.
- Morphological ambiguity is retained as multiple candidate analyses and later pruned using scope, arity, case, and type information.
- Pure definitions are expressed through nominal forms; effectful computations use infinitival/imperative verbal forms.
- Pattern matching uses Turkish conditional morphology.
- Algebraic data types and polymorphic data structures are supported.

This is a genuine morphosyntactic programming design, not merely localized keyword spelling.

## 4. Morphology subsystem

The current repository contains `src/morphology.rs`, a morphology table implementation, and `vendor/trmorph.fst`. The Rust code decodes the bundled Foma transducer data and provides both analysis and generation operations.

The name-resolution layer uses morphological analyses to produce candidate identifiers and grammatical-case labels. Candidate sets are then filtered against lexical scope and contextual information. The type checker consumes case-marked candidates during overload and argument resolution.

This architecture provides a useful example of separating a morphology engine from compiler name resolution and type checking, even though the morphology data is bundled with the compiler distribution.

## 5. Lexer, parser, and AST

The current Rust lexer:

- Uses Unicode general-category letter classes for word starts and continuations.
- Supports Turkish letters as part of ordinary word scanning.
- Recognizes suffix-bearing literals and punctuation.
- Tracks source spans.
- Handles nested block comments and reports unterminated comments/literals.

The lexer does not, by itself, establish a complete Unicode identifier policy equivalent to XID_Start/XID_Continue or a normalization policy such as NFC. This audit did not find evidence of a full confusable-character policy.

The parser is a dedicated implementation for Kip's case-marked, postfix-style syntax. The AST explicitly represents grammatical case annotations, primitive and compound types, function types, patterns, expressions, and statements.

## 6. Type system and elaboration

The current type checker implements type inference and overload resolution around case-marked signatures. The code includes a solver abstraction, function signatures, candidate rejection information, type and pattern errors, and exhaustiveness checking.

At a high level, call resolution uses:

1. Arity compatibility.
2. Case compatibility.
3. Type compatibility.
4. Argument reordering into the selected signature's parameter order.

Ambiguous morphological analyses are not silently reduced to the first reading. They can remain candidates until context and typing resolve them; unresolved ambiguity or absence of a valid overload is reported.

The paper describes local, deterministic typed-elaboration steps rather than a search for a globally principal solution across all parses and overloads.

## 7. Effects, execution, and code generation

The paper describes a tree-walking interpreter and a JavaScript backend, both consuming a resolved/annotated AST.

The current repository has evolved beyond that snapshot. The inspected README and source include:
- A Rust-based interpreter/runtime.
- JavaScript code generation.
- A language server and editor integration.
- A native compiler path for x86-64 Linux that emits Rust source and invokes `rustc` to produce an executable.
- A REPL and module/cache support.

These capabilities are based on the current repository documentation and source layout; they were not independently built or executed during this audit.

## 8. Formalization

The paper describes a separate Rocq mechanization repository containing seven theory files:

- `Syntax.v`
- `Static.v`
- `StaticFacts.v`
- `Dynamic.v`
- `DynamicFacts.v`
- `Soundness.v`
- `Elaboration.v`

The mechanized core covers case-aware interfaces, overloaded application, pattern matching, the purity boundary, small-step semantics, progress, preservation, and elaboration correctness.

Important scope limitation: the paper states that the formalization does not model the full parser, full-expression elaboration, or the implementation's end-to-end heuristic search strategy. The proof results therefore apply to the formalized core and stated assumptions, not automatically to every behavior of the full implementation.

## 9. Tests and implementation maturity

The current repository contains:
- Positive and negative program fixtures.
- Integration tests.
- REPL tests.
- LSP tests.
- JavaScript parity tests.
- CLI tests.
- Formatting tests.

The README documents `cargo test` as the test command. The tests were not run as part of this audit, so no pass/fail claim is made.

The repository itself describes Kip as experimental and not intended for production use. This is the project's stated scope, not an independent quality judgment.

## 10. Known limitations documented by the authors

The paper explicitly discusses:

- The gap between Kip syntax and ordinary Turkish: valid Turkish paraphrases may not be valid Kip syntax.
- Flattening linguistically different suffix classes into one uniform case-label mechanism.
- Instrumental suffixes that can have distinct grammatical functions.
- Morphology-driven diagnostics that require users to understand both type and inflection mismatches.
- Constrained surface syntax rather than unrestricted natural-language programming.
- Local deterministic disambiguation rather than principal global disambiguation across all parses and overloads.
- A lightweight syntactic effect discipline rather than a full polymorphic effect system.
- The absence of an empirical usability study as a central evaluation component.

These limitations are important design evidence for AZERLANG; they should not be presented as defects without context, because several are deliberate scope choices.

## 11. License

The current `kip` repository contains an MIT License. The separate `metatheory` repository should be checked independently before reusing any of its artifacts. A repository license does not automatically establish the licensing status of every bundled third-party resource; the TRmorph/Foma data and its provenance should be reviewed separately before redistribution.

## 12. Implications for AZERLANG

Kip establishes that morphology-aware programming language design, including type-directed disambiguation, is already a demonstrated research direction. Therefore, ANC must not claim novelty simply for:
- Using Azerbaijani suffixes in code.
- Making grammatical case influence parameter roles.
- Retaining morphological ambiguity until type checking.
- Using an FST analyzer in a programming-language frontend.
- Adding formal semantics to a morphosyntactic language.

Potential AZERLANG differentiation must be framed more narrowly and tested empirically. Candidate directions include:

1. A systematic linguistic analysis of North Azerbaijani rather than Turkish morphology.
2. A validated Azerbaijani morphological resource and explicit handling of Azerbaijani-specific phonological alternations.
3. A compiler grammar and semantic model designed for Azerbaijani rather than adapting Kip's Turkish design.
4. An evidence-based comparison of case-marking strategies, suffix ambiguity, and developer comprehension in Azerbaijani.
5. A distinct integration with Azerbaijani code-generation models, if that integration demonstrates measurable benefits beyond a generic model-to-code pipeline.
6. Formal semantics and reproducible benchmarks for the actual AZERLANG subset, with explicit comparison against Kip's formalized core.

These are research hypotheses, not established novelty claims.

## 13. Conclusion

Kip is a direct and highly relevant prior-art system. It raises the novelty bar for AZERLANG's morphology-aware design. ANC should use Kip as a primary comparator and should avoid independently reproducing its Turkish case/type mechanism without a clear Azerbaijani-specific research question.

## References

- Korkut, J., Keles, A., & Akdemir, O. (2026). *Morphosyntactic Programming: Case, Mood, and Type-Directed Disambiguation for Turkish-Like Syntax*. HATRA 2026 listing: https://conf.researchr.org/details/splash-issta-2026/hatra-2026-papers/3/Morphosyntactic-Programming-Case-Mood-and-Type-Directed-Disambiguation-for-Turkish
- Paper PDF: https://joomy.korkutblech.com/papers/kip.pdf
- Kip source repository: https://github.com/kip-dili/kip
- Kip formalization repository: https://github.com/kip-dili/metatheory
- TRmorph: https://github.com/coltekin/TRmorph
