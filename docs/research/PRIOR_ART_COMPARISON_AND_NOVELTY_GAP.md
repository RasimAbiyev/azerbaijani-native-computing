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
