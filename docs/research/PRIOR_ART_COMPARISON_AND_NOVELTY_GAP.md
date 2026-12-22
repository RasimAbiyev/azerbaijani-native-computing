# Prior Art Comparison and Novelty Gap

**Project:** Azerbaijani Native Computing (ANC)  
**Component:** AZERLANG  
**Document status:** Preliminary technical audit  
**Review date:** 2026-12-22  
**Assessment type:** Source-level review; not an independent runtime benchmark

## 1. Research Scope

This document consolidates the source-level audits of four language projects relevant to AZERLANG:

- FEYZ
- Sigun
- Kavun
- AzLang

The purpose is to identify architectural similarities, implementation gaps, and candidate areas for technical differentiation. This document does **not** establish that AZERLANG is novel, the first Azerbaijani programming language, or superior to the reviewed projects.

The review distinguishes:
1. Features visible in source code or project documentation.
2. Risks inferred from static source inspection.
3. Behaviors confirmed by actual execution or automated tests.

These evidence categories must not be treated as interchangeable.

## 2. Evaluation Methodology

The projects were compared using the following dimensions:

- Language purpose and target users.
- Lexer, parser, AST, interpreter, compiler, and transpiler architecture.
- Identifier character policy and Unicode handling.
- Integration of Azerbaijani or Turkish linguistic structures.
- Runtime, backend, and execution model.
- Scope, function, type-checking, and error-recovery design.
- Test, CI, build, and runtime evidence.

### Evidence labels

| Label | Meaning |
|---|---|
| Source-observed | Directly visible in the reviewed source code. |
| Documentation claim | Stated in README or documentation; not independently verified. |
| Static risk | A possible defect or limitation inferred from code; requires a reproducer. |
| CI evidence | Reported by a remote CI workflow. |
| Runtime-verified | Executed and checked locally or in a reproducible test environment. |

Unless explicitly stated otherwise, findings for FEYZ, Sigun, Kavun, and AzLang are source-level observations. No independent local runtime test was completed for those projects during this audit.

## 3. FEYZ Technical Audit

**Repository:** https://github.com/ysfemreAlbyrk/feyz

### Observed architecture

- C++ implementation.
- Lexer, recursive-descent parser, AST node types, and interpreter are present.
- Turkish-language keywords and ASCII variants are handled by keyword lookup.
- The grammar includes conditional statements, loops, functions, and expressions.

### Unicode and identifiers

The inspected identifier logic accepts ASCII letters and underscore, and also accepts UTF-8 leading and continuation bytes through permissive byte-level checks. Position and column counters advance by byte. The inspected implementation does not demonstrate Unicode XID_Start/XID_Continue validation, NFC normalization, or explicit rejection of Default_Ignorable_Code_Point and Bidi_Control characters.

### Static risks requiring runtime verification

- Byte-based columns may not correspond to Unicode scalar-value columns.
- Permissive UTF-8 byte acceptance may admit invalid or unintended identifier sequences.
- Function closure/environment behavior and memory ownership require dedicated tests.
- The standalone `!` operator appears to be rejected, while `!=` is treated separately.

These are source-level findings and risks, not claims about observed runtime failures.

### Implication for AZERLANG

A language-specific Unicode identifier policy can be made explicit, version-pinned, and conformance-tested. This is a concrete engineering direction, but its novelty must be checked against other language implementations and research.

## 4. Sigun Technical Audit

**Repository:** https://github.com/iremhttp/Sigun

### Observed architecture

- Java implementation.
- JFlex lexer and Java CUP LALR parser.
- Statement and expression objects used by an evaluator.
- Language constructs include conditions, loops, functions, lists, and text operations.

### Unicode and identifiers

The inspected identifier rule is ASCII-oriented: `[A-Za-z_][A-Za-z_0-9]*`. General Turkish Unicode letters are therefore not covered by that rule.

### Static risks requiring runtime verification

- List expression state may persist across repeated evaluations.
- Array/list conversion may copy data and affect mutation semantics.
- Function environment creation may limit access to outer/global scope.
- Break/continue flag logic requires targeted tests.
- Error handling that calls `System.exit()` may prevent controlled recovery.

These points should be validated with minimal executable examples before being described as confirmed defects.

### Implication for AZERLANG

The separation of lexical and syntactic analysis is a useful architectural reference. AZERLANG should define its own error model and scope semantics rather than relying only on grammar-level feature declarations.

## 5. Kavun Technical Audit

**Repository:** https://github.com/DemieroX/kavun

### Observed architecture

- Python-based interpreter.
- Regex and line-oriented processing rather than a clearly separated conventional lexer/parser pipeline.
- Expressions are translated to Python code and evaluated using Python compilation and `eval()`.
- Function bodies and parameters are represented through stored code and environment structures.

### Static risks requiring runtime verification

- The inspected `eval()` call does not explicitly provide a restricted builtins environment; Python may supply builtins. It should not be treated as a secure sandbox for untrusted programs.
- Function arguments are bound using `zip()`; missing and extra argument behavior may be permissive.
- Environment lookup combines active frames in a way that may produce dynamic-scope-like behavior.
- Argument splitting does not appear to account for all nested delimiters and quoted strings.
- Animation thread state management requires further testing.

### Implication for AZERLANG

AZERLANG should define language semantics independently of Python evaluation. A dedicated AST and explicit runtime/environment model will make behavior easier to specify and test.

## 6. AzLang Version Comparison

**Compiler repository:** https://github.com/AzLangProgramingLanguage/AzLang  
**Documentation repository:** https://github.com/AzLangProgramingLanguage/website

Two code states were reviewed and must be kept distinct.

### 6.1 v0.1.0 tag

**Tag:** `azlangv0.1`  
**Commit:** `87fc1e2eb0083dce5bf2177ed80d4e09d16ecf75`

Source inspection showed:

- Rust tokenizer, parser, AST, and validator.
- A separate interpreter module and runner.
- CLI commands including `azcli run` and `azcli build`.
- A compiler path that transpiled Rust-side language structures to Zig and invoked `zig build-exe`.
- Example source files, including a Hello World example.

Static risks noted in the interpreter include argument-count handling in function calls and the absence of an obvious robust scope stack in the inspected runner. These observations have not been confirmed through local execution.

### 6.2 Current main branch

**Reviewed commit:** `1037bdc558e7480b850a7dc218627d0ebdff436e`

Source inspection showed:

- Rust tokenizer, parser, AST, validator, and transpiler components.
- A FASM-based Linux ELF64 backend path.
- Unicode scalar iteration in tokenization, but no demonstrated complete XID/NFC/security policy.
- Incomplete validator and transpiler paths, including `todo!()` implementations.
- Some tests were commented out or inconsistent with current structures.

A remote CI run reviewed on 2026-12-21 failed during parser test compilation because tests referenced fields that were not present in the current function-definition structure. This is CI evidence for that run, not proof that every build or runtime path fails.

### 6.3 Version distinction

The v0.1.0 tag contained an interpreter, while the current main branch documentation describes a compiler-oriented execution model without a runtime interpreter for source scripts. The two states must not be conflated.

### Implication for AZERLANG

A multi-stage compiler architecture is established prior art. AZERLANG cannot claim novelty merely because it has a lexer, parser, AST, validator, or backend. Any differentiation must be grounded in specific language semantics, formal linguistic integration, implementation details, and reproducible tests.

## 7. Cross-Project Comparison Matrix

| Dimension | FEYZ | Sigun | Kavun | AzLang |
|---|---|---|---|---|
| Implementation language | C++ | Java | Python | Rust |
| Lexer | Present | JFlex | No clearly separate conventional lexer | Present |
| Parser | Recursive descent | Java CUP LALR | Regex/line-oriented processing | Present |
| AST | Present | Object-based expression/statement structures | No clearly independent AST pipeline observed | Present |
| Execution model | Interpreter | Java evaluator | Python-backed evaluation | v0.1.0 interpreter and Zig build path; current main FASM compiler path |
| Identifier policy | Permissive UTF-8 byte checks | ASCII-oriented rule | Python/runtime-dependent | Unicode character handling; no complete XID/NFC policy observed |
| Formal morphology integration | Not established in this audit | Not established in this audit | Not established in this audit | Not established in this audit |
| Static type system | Not established as complete | Not established as complete | Dynamic Python values | Validator/type-checking components, incomplete in reviewed main |
| Independent runtime verification in this audit | No | No | No | No |
| Additional evidence | Source inspection | Source inspection | Source inspection | Source inspection and remote CI result |

## 8. AZERLANG Candidate Differentiation

The following are **candidate hypotheses**, not established novelty claims.

### 8.1 Formal Azerbaijani linguistic layer

Hypothesis: AZERLANG may define a formal relationship between Azerbaijani linguistic structures and programming-language syntax or semantics, rather than merely translating keywords.

Evidence required:
- A precise grammar and semantic specification.
- Explicit treatment of suffixes, ambiguity, agreement, and context where relevant.
- Examples showing which constructs depend on Azerbaijani morphology.
- Comparisons against existing Turkic-language and morphology-aware language projects.

### 8.2 Explicit Unicode identifier policy

Current project implementation and tests provide a concrete starting point:

- Unicode version pinned to 15.1.0.
- XID_Start and XID_Continue policy.
- NFC normalization.
- Rejection of Default_Ignorable_Code_Point and Bidi_Control characters.
- Unicode table generator.
- Runtime implementation in `azerlang/runtime/unicode_identifiers.py`.
- 27 automated tests reported as passing.

This establishes implementation progress within ANC. It does not establish that the approach is globally novel. The lexer must still integrate this policy and be tested end-to-end.

### 8.3 Independent compiler pipeline

Candidate target architecture:

`Source → Lexer → Parser → AST → Semantic Analysis → Type System → IR → Backend`

This is a design target, not a completed implementation. Compiler phase separation is established practice; differentiation would need to come from the language design and verified implementation details.

### 8.4 Reproducible lexical conformance oracle

The project has a token specification and an 80-case JSON oracle. This can become a reproducible conformance suite for:
- Token kinds and lexemes.
- Source offsets and line/column positions.
- Invalid input diagnostics.
- Recovery behavior.
- Unicode edge cases.

At present, the oracle validates expected cases and structures; it does not prove that a lexer conforms because the lexer has not yet been implemented.

### 8.5 Future AZERLANG–AZERLM integration

A future connection between a native Azerbaijani programming language and Azerbaijani-oriented language-model research may be worth exploring. No integrated system has been demonstrated. Any future claim should specify the interface, use case, evaluation method, and measurable benefit.

## 9. Evidence and Verification Gaps

Before making a novelty claim, conduct a documented search across:

- Google Scholar and OpenAlex.
- Scopus and Web of Science, where accessible.
- University theses and dissertations.
- GitHub and GitLab.
- Patent databases.
- Conference proceedings and technical reports.

Search in Azerbaijani, Turkish, English, and Russian. Relevant search concepts include:

- Azerbaijani programming language and compiler.
- Azerbaijani-language programming language.
- Azerbaijani morphology-aware programming language.
- Turkic-language programming language.
- Turkish morphology and compiler.
- Natural-language-based programming language.
- Unicode identifier normalization in programming languages.
- Morphology-aware syntax and language implementation.

For each relevant result, record:
1. Exact source and publication/release date.
2. Project or paper architecture.
3. Implemented features versus stated goals.
4. Direct overlap with AZERLANG.
5. Concrete differences.
6. Evidence type and confidence.
7. Unresolved questions.

A search-result count alone is not evidence of novelty. Similarity must be assessed at the level of language design and implementation.

## 10. Preliminary Novelty Assessment

**Status: Undetermined.**

The current evidence supports the following limited conclusions:

- Prior art exists for Turkish-language and other natural-language-oriented programming languages.
- Lexer/parser/AST/interpreter/compiler architectures are established techniques.
- Unicode-aware identifier handling is a known area of language implementation; AZERLANG's exact policy must be compared against relevant standards and implementations.
- The reviewed projects differ in architecture and completeness, but this audit did not execute them locally.
- AZERLANG's formal linguistic integration remains a candidate direction that requires a complete specification and comparative research.

No claim that AZERLANG is the first, unique, or scientifically novel Azerbaijani programming language should be made on the basis of this document.

## 11. References

### Reviewed projects

- FEYZ repository: https://github.com/ysfemreAlbyrk/feyz
- Sigun repository: https://github.com/iremhttp/Sigun
- Kavun repository: https://github.com/DemieroX/kavun
- AzLang compiler repository: https://github.com/AzLangProgramingLanguage/AzLang
- AzLang documentation repository: https://github.com/AzLangProgramingLanguage/website

### AZERLANG / ANC project artifacts

- ANC repository: https://github.com/RasimAbiyev/azerbaijani-native-computing
- Unicode identifier implementation: `azerlang/runtime/unicode_identifiers.py`
- Lexical model: `AZERLANG_LEXICAL_MODEL.md`
- Literal and comment specification: `AZERLANG_LITERAL_COMMENT_SPECIFICATION.md`
- Token specification and test oracle: `AZERLANG_TOKEN_SPECIFICATION_AND_TEST_ORACLE.md`
- Token oracle: `benchmarks/azerlang/token_oracle_v1.json`

The ANC artifact paths above are recorded from the project work context and should be checked against the current repository tree before publication of a formal research paper.

## 12. Audit Limitations

- The four external projects were primarily reviewed through source code and project documentation.
- FEYZ, Sigun, Kavun, and AzLang were not independently built and runtime-tested locally during this audit.
- Static risks are hypotheses requiring minimal reproducible test cases.
- The AzLang CI result is specific to the reviewed workflow run and commit state.
- Repository branches and dependencies may change after the review date.
- This document is a preliminary engineering comparison, not a systematic literature review.
- No novelty, priority, security, performance, or correctness claim is established by this document.

**Next review requirement:** Update this document only when new sources, reproducible tests, or verified implementation changes materially alter the comparison.


---

# Research Addendum — 2026-12-22

This addendum records additional literature and project evidence identified after the initial comparison matrix. It materially changes the assessment of the proposed morphology-related differentiation of AZERLANG.

## A1. Kip: Direct Prior Art for Morphology-Aware Programming

**Project:** https://github.com/kip-dili/kip  
**Paper:** Joomy Korkut, Alperen Keles, and Onur Akdemir, *Morphosyntactic Programming: Case, Mood, and Type-Directed Disambiguation for Turkish-Like Syntax* (2026).  
**Preprint:** https://joomy.korkutblech.com/papers/kip.pdf  
**HATRA 2026 program:** https://conf.researchr.org/details/splash-issta-2026/hatra-2026-papers/3/Morphosyntactic-Programming-Case-Mood-and-Type-Directed-Disambiguation-for-Turkish

### Verified design characteristics

The paper describes Kip as a statically typed functional programming language whose surface syntax is Turkish and whose type checking is guided by Turkish morphology. Specifically:

- Grammatical case suffixes help identify the parameter role of each argument.
- Arguments may be supplied in different orders when case markings identify their roles unambiguously.
- Morphological ambiguity is retained after parsing and resolved using scope, case-role compatibility, and type constraints.
- Noun-phrase and infinitival/imperative syntax distinguishes pure definitions from effectful computations.
- The paper describes a Rocq mechanization covering core calculus properties and algorithmic overload elaboration.

The paper reports an implementation of approximately 16,000 lines of Haskell, with a small C wrapper for morphological analysis. Parsing uses Megaparsec; morphology is supplied by TRmorph through Foma. The paper explicitly notes that the formalization is narrower than the complete implementation and does not establish one end-to-end theorem from raw source programs to fully resolved core terms.

The HATRA 2026 program lists the work as an accepted paper/talk. The preprint metadata includes a PACMPL-style citation placeholder; this addendum does not independently assert a final journal/volume/issue publication.

### Consequence for AZERLANG

The broad hypothesis that integrating Turkic morphology into programming-language syntax or type checking is itself a new contribution is not tenable. Kip is direct prior art for that general idea.

AZERLANG must not claim novelty for:
- Turkish/Turkic case suffixes influencing argument-role assignment in general.
- Morphological ambiguity being deferred from parsing to type-directed elaboration in general.
- Grammatical mood or sentence form being used to distinguish pure and effectful computations in general.
- A morphology-aware programming language as a general concept.

Potential research questions remain, but they must be narrower and explicitly compared with Kip. For example:
- Which Azerbaijani-specific morphophonological or grammatical phenomena are not represented by Kip's Turkish-oriented design?
- Does AZERLANG adopt a fundamentally different formal semantics, or merely substitute Azerbaijani surface forms?
- Is there a demonstrable advantage in a language-specific compiler, diagnostics, identifier policy, or language tooling?
- Can an Azerbaijani grammar and morphology model be integrated with a reproducible compiler pipeline and evaluated against a defined task suite?

A mere translation of Kip's syntax from Turkish to Azerbaijani would not establish a strong novelty claim.

## A2. Azerbaijani Morphology Infrastructure: MorAz

**Paper:** Berke Özenç, Razieh Ehsani, and Ercan Solak, *MorAz: an Open-source Morphological Analyzer for Azerbaijani Turkish* (EMNLP 2018).  
**ACL Anthology:** https://aclanthology.org/D18-2005/  
**DOI:** https://doi.org/10.18653/v1/D18-2005

MorAz is a two-level Azerbaijani Turkish morphological analyzer based on Helsinki finite-state transducers, exposed through a web interface and REST service. It is NLP infrastructure, not a programming language or compiler.

### Consequence for AZERLANG

Azerbaijani morphological analysis is existing prior art. AZERLANG should not imply that it invents Azerbaijani morphological parsing. If a morphological analyzer is needed, the project should evaluate whether MorAz or another maintained analyzer can be reused, adapted, or serve as a baseline. The compiler-specific contribution would need to be in the language semantics, elaboration rules, diagnostics, or verified integration—not in claiming the existence of Azerbaijani morphology analysis.

## A3. Generic Syntactic Parser for Turkic Languages (2011)

**Thesis:** Harun Reşit Zafer, *A generic syntactic parser for Turkic languages*, Fatih University, 2011.  
**Record:** https://tezara.org/theses/290261

The thesis abstract describes a generic parser based on context-free grammar rules, morphological analysis, and validation rules. It reports implementation for Turkish and adaptation to Turkmen through language-specific files and changes.

This is relevant prior art for configurable Turkic-language syntactic parsing. It is not, based on the available abstract, a general-purpose programming language compiler.

### Consequence for AZERLANG

A language-specific grammar/parser combined with a morphological analyzer is not a novel architecture by itself. AZERLANG's claim, if any, must concern the formal mapping from Azerbaijani linguistic structures to programming-language constructs and their static/runtime semantics.

## A4. Turkish Natural-Language-to-Python Code Generation (2024)

**Thesis:** Ayşegül Hatipoğlu, *Türkçe doğal dil metinlerinden Python programlama dili kodu üretilmesi* (2024), Bursa Technical University, thesis record no. 849557.  
**Record:** https://tezara.org/theses/849557

The abstract describes a Transformer-based system trained on Turkish natural-language requests to generate Python code. This is natural-language-to-code generation, not an independently specified Turkish programming language with its own compiler and runtime.

### Consequence for AZERLANG

Natural-language interfaces that generate code in an existing language are a related but distinct category. The prior-art review must keep separate:
1. A native programming language with its own grammar and semantics.
2. A localized syntax layer that translates to an existing language.
3. A natural-language-to-code generation model.
4. A morphological analyzer or natural-language parser.

These categories overlap in user experience but differ substantially in technical contribution.

## A5. Updated Prior-Art Classification

| Work | Year | Main contribution | Category | Direct relevance |
|---|---:|---|---|---|
| Kip / Morphosyntactic Programming | 2026 | Turkish morphology in typed programming-language elaboration; case-based argument roles; mood/effect syntax; Rocq mechanization | Morphology-aware programming language | Very high |
| MorAz | 2018 | Azerbaijani Turkish two-level morphological analyzer | Morphological NLP infrastructure | High |
| Generic syntactic parser for Turkic languages | 2011 | CFG + morphological analysis + validation for Turkic-language parsing | Natural-language parser | Medium |
| Turkish natural-language-to-Python thesis | 2024 | Transformer-based Turkish request to Python code generation | NL-to-code generation | Medium |
| FEYZ | Repository audit | Turkish-keyword interpreter/compiler-like language implementation | Localized programming language | High |
| Sigun | Repository audit | Turkish-language Java evaluator with lexer/parser | Localized programming language | High |
| Kavun | Repository audit | Turkish-syntax Python-backed interpreter | Localized scripting language | High |
| AzLang | Repository audit | Azerbaijani-oriented language implementation with compiler/interpreter history | Localized programming language | High |

## A6. Revised Novelty Assessment

**Status remains: Undetermined. The morphology-integration hypothesis is substantially narrowed.**

The available evidence now establishes:
- Turkish morphology can participate directly in programming-language type checking and elaboration (Kip, 2026).
- Azerbaijani Turkish morphological analysis has published prior art (MorAz, 2018).
- Generic Turkic-language syntactic parsing using morphology and CFG rules has prior art (Zafer, 2011).
- Turkish natural-language requests have been used to generate Python code (Hatipoğlu, 2024).

Therefore, AZERLANG's potential contribution cannot be framed simply as “a programming language based on Azerbaijani morphology.” A credible differentiation claim would require a specific, demonstrably distinct design or implementation, such as an Azerbaijani-specific semantic system, a rigorously evaluated compiler integration, or a verified toolchain with properties not provided by the closest prior art.

## A7. Immediate Research Tasks

1. Compare Kip's formal grammar, morphology pipeline, type-directed elaboration, and effect discipline against AZERLANG's current syntax and specifications.
2. Inspect Kip's source and mechanized metatheory repositories; distinguish implemented behavior from paper-level formalization.
3. Inspect MorAz's available code, license, maintenance status, coverage, and API before considering reuse.
4. Obtain and inspect the full text of the 2011 and 2024 theses where accessible; do not infer implementation details from abstracts alone.
5. Search Azerbaijani-language theses and publications specifically for native language implementations, localized compilers, and morphology-aware syntax.
6. Update AZERLANG's design document to state explicitly which features are inspired by or differ from Kip and related prior art.

**Method note:** The new entries above are based on the linked paper, conference record, ACL Anthology record, and thesis abstracts. Full-text inspection of the two theses and source-level reproduction of Kip and MorAz remain outstanding.


## A8. Kip Source Repository Review: Paper Snapshot vs Current Main

A follow-up inspection of the public Kip repositories found an important version distinction. The 2026 paper describes an implementation of approximately 16,000 lines of Haskell plus a small C wrapper for TRmorph. The current public `kip-dili/kip` main branch is instead a Rust project (Cargo package `kip`, Rust edition 2024, minimum Rust 1.92). The paper's implementation-language description must therefore be attributed to the paper's described snapshot, not presented as the current repository architecture.

### Current repository features visible in source and documentation

The current repository contains distinct source modules for lexer, parser, AST, morphology, type checking, runtime/engine, compiler, and JavaScript code generation. Its README documents:
- A `kip check` command for parsing and type-checking without evaluation.
- An interpreter/runtime and a native compilation path for x86-64 Linux.
- Native compilation that emits Rust source and invokes `rustc`.
- JavaScript and ES-module code generation.
- A language server, VS Code extension, Vim plugin, and WASM playground.
- A fixture-based integration test suite and benchmark runner.

These are current repository/documentation observations, not independently executed verification in this ANC audit.

### Current source-level observations

- `src/lexer.rs` defines token kinds, lexical errors, source spans, comments, literals, and tokenization.
- The inspected `is_letter` predicate uses Unicode general categories for letter classes. Word scanning accepts letters and apostrophes. This is not the same as a full Unicode XID_Start/XID_Continue identifier policy; no NFC normalization or explicit Default_Ignorable/Bidi_Control rejection was established from the inspected lexer excerpt.
- `src/morphology.rs` documents and implements lookup over a bundled Foma 1.0-format TRmorph transducer, including analysis and generation.
- `src/typecheck.rs` implements type inference/checking and case-aware signatures, consistent with the paper's core design.
- `src/codegen.rs` emits JavaScript and ES modules.

### Formalization repository

The separate repository https://github.com/kip-dili/metatheory contains Rocq source files for syntax, static semantics, dynamic semantics, soundness, and elaboration. Its README specifies Rocq 9.0 or newer and a Makefile-based build. The existence and organization of these proof sources is source-observed; this audit did not run Rocq or independently verify the proof build.

### Updated comparison implication

Kip is not merely a conceptual language or a keyword-localization example. Its current public repository documents a substantial toolchain, including parser, type checker, runtime, compiler/code generators, tests, and editor integration. It is therefore an especially close comparator for AZERLANG's planned compiler pipeline and morphology-aware language design.

The exact current behavior, build status, test results, and platform limitations still require reproducible execution. Do not infer successful native compilation or passing tests solely from README instructions.


## A9. Focused AZERLANG–Kip Specification Comparison (2026-12-22)

This comparison uses the current ANC specification files:
- `research/AZERLANG_SYNTAX_GRAMMAR_ARCHITECTURE.md`
- `research/AZERLANG_MORPHOLOGY_ENGINE_ARCHITECTURE.md`
- `research/AZERLANG_LEXER_GRAMMAR_CONSISTENCY.md`
- `research/AZERLANG_TOKEN_SPECIFICATION_AND_TEST_ORACLE.md`
- `research/AZERLANG_LEXICAL_MODEL.md`

It also uses source files from the current public Kip repository, including `src/lexer.rs`, `src/morphology.rs`, `src/names.rs`, `src/parser/types.rs`, `src/typecheck.rs`, `src/ast.rs`, and `src/case_order.rs`. This is a static source/specification comparison; neither project's full compiler pipeline was executed as part of this comparison.

### Feature-by-feature matrix

| Dimension | Kip current repository | AZERLANG current specification | Assessment |
|---|---|---|---|
| Primary syntax model | Turkish natural-language-like grammatical syntax | Conventional programming-language grammar with Azerbaijani keywords, braces, semicolons, explicit operators | Materially different current surface design |
| Morphology in ordinary lexing | Lexer emits words/literals; later name resolver consults TRmorph | Lexer emits ordinary identifiers; morphology is not called during ordinary lexing | Similar boundary principle |
| Morphology provider | Bundled TRmorph Foma-format transducer; analysis and generation | Provider-neutral interface proposed; provider and implementation not selected | AZERLANG is at design stage; Kip has an implemented provider |
| Ambiguous analyses | Name resolver retains candidate analyses and uses lexical scope/context; type checking and case compatibility participate in resolution | Specification requires zero/one/multiple analyses and forbids arbitrary first-result selection; no parser/type constraint implementation | Conceptually aligned; Kip is more implemented |
| Grammatical case | Case is represented in AST/type annotations and used for argument matching/order | No case-bearing grammar production or semantic rule is currently specified in the conventional EBNF | No current AZERLANG feature to compare as implemented |
| Flexible argument order | Supported where case/type information determines argument-to-parameter mapping | Function calls use ordinary positional argument lists | Not present in AZERLANG baseline |
| Mood/effect distinction | Turkish infinitive/imperative and converb constructions participate in pure/effectful syntax and typing | No effect system or morphology-based effect syntax specified | Not present in AZERLANG baseline |
| Parser | Dedicated parser modules; grammar uses Turkish sentence-like constructions | Preliminary token-oriented EBNF; parser not implemented | Kip is substantially ahead in implementation |
| Type system | Static type inference/checking, function types, overloads and case-aware constraints | Type expressions sketched; type-system rules not specified or implemented | AZERLANG design incomplete |
| Unicode identifiers | Lexer accepts Unicode general-category letters and apostrophes; inspected excerpt does not establish XID/NFC/security policy | XID_Start/XID_Continue, NFC, pinned Unicode 15.1.0, Default_Ignorable and Bidi_Control exclusions specified and identifier module/tests exist | Potential concrete engineering difference; end-to-end lexer integration still absent |
| Compiler/runtime | Current README documents interpreter, x86-64 Linux native compiler via generated Rust, JS codegen and runtime | Compiler/runtime not implemented | Kip is substantially ahead in implementation |
| Diagnostics/tooling | Stable diagnostic codes, JSON check output, LSP/editor integrations documented | Lexical diagnostic codes and source spans proposed; no parser/compiler diagnostics or IDE tooling implemented | Kip is substantially ahead in implementation |
| Formal metatheory | Separate Rocq repository contains core syntax/semantics/soundness/elaboration proofs; build not independently run here | No formal semantics or mechanized proofs | No AZERLANG counterpart currently |
| Test evidence | Fixture-based tests documented; not executed in this audit | Human-reviewed grammar/token corpora and 27 Unicode identifier tests reported; no lexer/parser implementation to test | Test categories are not directly equivalent |

### A9.1 Key distinction: current AZERLANG is not yet morphology-aware

The current AZERLANG EBNF specifies conventional syntax:
- `funksiya name(parameter: Type) -> Type { ... }`
- `əgər (condition) { ... } əks halda { ... }`
- `dövr (identifier içində start..end) { ... }`
- Calls use parenthesized comma-separated argument lists.
- Logical operators are the words `və`, `və ya`, and unary `deyil`.

No current production uses Azerbaijani case suffixes to assign argument roles, reorder arguments, or resolve overloaded calls. No mood/converb construction specifies purity or effects. The morphology document proposes a future provider interface and grammar-authorized analysis points, but explicitly leaves morphology-aware syntax undecided.

Therefore it would be inaccurate to describe the current AZERLANG grammar as a morphology-aware programming language. It is presently a conventional Azerbaijani-keyword syntax proposal with a possible future morphology-aware extension.

### A9.2 Where AZERLANG has a real design choice

The current provisional direction is a conventional semantic core with an optional, tightly scoped morphology-aware surface layer. This is not yet a demonstrated differentiator: Kip already demonstrates morphology-aware syntax and type-directed disambiguation. The design decision must be based on a specifically Azerbaijani linguistic requirement, not on the general appeal of suffix-based syntax.

The current documents do not yet identify a concrete Azerbaijani phenomenon that:
1. is linguistically validated for the intended Azerbaijani variety;
2. is not already covered by Kip's Turkish-oriented analysis or can be shown to behave materially differently;
3. maps to a precise programming-language construct;
4. can be elaborated into the same well-defined core AST and typing rules; and
5. produces a measurable improvement over conventional syntax.

No such differentiating feature should be invented or added to the grammar until these conditions are investigated.

### A9.3 Important implementation asymmetry

Kip currently has source code for morphology lookup, candidate name resolution, case-aware type checking, and argument ordering. AZERLANG currently has a provider-neutral architecture proposal and a conventional grammar sketch, but no morphology provider, parser, type checker, or compiler.

The fact that AZERLANG's proposed Unicode identifier policy is stricter in the inspected areas is a possible engineering distinction, but it does not offset the implementation gap or establish language-level novelty. It must be integrated into the actual lexer and tested end-to-end before claiming compiler behavior.

## A10. Updated Decision and Next Research Gate

**Decision: retain the conventional grammar as the only defined baseline. Do not add Kip-like case-driven argument ordering or mood/effect syntax at this stage.**

Before authorizing morphology-aware syntax design, complete a focused Azerbaijani linguistic gap study:
1. Select the intended language variety explicitly (the project currently targets standard Azerbaijani; the precise variety/scope should be written into the language specification).
2. Ask an Azerbaijani linguist or qualified native-speaker reviewer to validate candidate case, possessive, person, mood, and converb phenomena and their ambiguity.
3. For each candidate, document the exact surface forms, analyses, contexts, and counterexamples.
4. Compare each candidate directly against Kip's current grammar and source-level resolution pipeline.
5. Reject candidates whose only difference is replacing Turkish suffix spellings with Azerbaijani equivalents.
6. Keep the conventional form as the control condition and define an experiment before adding an alternative form.

**Implementation gate:** continue lexical specification and token-oracle review, but do not start the lexer until the remaining literal/comment/recovery decisions and corpus annotations are reconciled. Do not begin parser or type-system implementation on the assumption that morphology integration will later be straightforward.

**Current novelty conclusion:** the general morphology-aware programming-language idea is established prior art (Kip, 2026). A distinct Azerbaijani-specific contribution remains possible but has not yet been identified or demonstrated.
