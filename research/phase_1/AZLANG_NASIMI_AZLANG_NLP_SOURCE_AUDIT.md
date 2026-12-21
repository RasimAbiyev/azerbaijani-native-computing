# Source Audit: AzLang, Nasimi, and az-lang-nlp

**Audit date:** 2026-12-21  
**Method:** Public GitHub repository metadata, recursive source trees, README/docs, and selected source files inspected. No local build, test-suite execution, or independent runtime reproduction was performed. Findings are therefore source-inspection findings, not verified runtime behaviour.

## 1. AzLang — Rust language/compiler project

**Repository:** https://github.com/AzLangProgramingLanguage/AzLang  
**Default branch:** main  
**Inspected tree:** `a6fd9ae0f427de192ddaa761d4cb254c227fac39`  
**Repository metadata:** Rust, GPL-2.0, version 0.1.1 in root Cargo.toml; repository metadata reports a push on 2026-12-20.

### 1.1 Architecture visible in source

The repository has distinct Rust crates for tokenizer, parser, validator, transpiler, CLI, and compiler. The parser defines a structured AST with declarations, functions, conditions, loops, expressions, structs, unions, enums, and calls. A validator tracks variable scopes, mutability, functions, and types. The documented target path is FASM assembly and Linux ELF64.

This is materially more than a keyword-replacement script: it has an independent tokenizer/parser/AST and a semantic validation layer.

### 1.2 Azerbaijani-language claim versus implementation

The inspected tokenizer's keyword table maps English spellings such as `while`, `var`, `if`, `op`, `return`, `int`, and `bool` to token kinds. The source uses Rust `char.is_alphanumeric()` plus underscore for word scanning, so Azerbaijani letters can be accepted as identifier characters incidentally. The inspected keyword table itself is English.

No deliberate Unicode XID_Start/XID_Continue policy or NFC normalization layer was found in the inspected tokenizer files. This audit does not establish whether other branches/releases contain different behaviour.

### 1.3 Completeness caveats visible in current source

The inspected source snapshot contains explicit incomplete paths:
- `Transpiler::decl` handles string declarations but uses `todo!()` for other values.
- `transpile_expr` has `todo!()` for variable references and several other expression kinds.
- `transpile_ast` has a catch-all `todo!()` path.
- `transpile_module` returns an empty string.
- The compiler pipeline file contains commented-out validation/transpilation orchestration marked TODO.
- The docs describe a type-safe, assembly-generating pipeline, but the inspected implementation snapshot does not establish that all documented language features compile end-to-end.

These are direct source observations, not a claim that every code path fails. No build or executable test was performed.

### 1.4 ANC relevance

AzLang is strong prior art for an independent Rust-based tokenizer/parser/AST/validator and an assembly-oriented backend. ANC cannot claim novelty for merely having these components, static types, or native assembly output.

The defensible comparison should focus on language-specific semantics, Azerbaijani-first grammar, Unicode policy, morphology-aware design (if adopted), formal grammar/specification, test coverage, and reproducible end-to-end compiler correctness. The current source indicates a substantial version discrepancy between the Azerbaijani-first positioning in project documentation and the English keyword table inspected in the compiler.

## 2. Nasimi 1.0 — Azerbaijani source layer over Python

**Repository:** https://github.com/arazgray/nasimi  
**Inspected tree:** `15a31a91e476822d77d66a11b06b1c82bff24831`  
**License:** repository root identifies MIT.  
**Maintainer's own description:** experimental Azerbaijani language layer over Python, intended for beginner/children education.

### 2.1 Architecture

The current `nasimi.py` implementation:
1. loads a JSON keyword map for `azj` (Latin) or `azb` (Arabic script);
2. applies configured phrase/loop/condition regex rewrites;
3. tokenizes the resulting source with Python's `tokenize` module;
4. maps NAME tokens to Python keywords/built-ins;
5. reconstructs Python source with `tokenize.untokenize`;
6. executes the translated Python using `runpy.run_path`.

It includes CLI run/translate/serve commands, examples for both scripts, local playground, and VS Code syntax packages.

### 2.2 Strengths and limitations

Strengths:
- supports two Azerbaijani writing systems;
- uses Python tokenization rather than blind global keyword substitution for ordinary NAME tokens;
- exposes readable Azerbaijani examples and beginner-oriented documentation;
- has a clear, honest project description as a Python layer.

Limitations:
- Python remains the grammar, runtime, semantics, and execution engine; there is no independent parser, AST, type checker, VM, or compiler backend in the inspected implementation.
- Phrase rewrites occur before Python tokenization. Consequently, those regex rules should be tested against strings/comments and multiline edge cases; tokenization alone does not protect text before this rewrite stage.
- A `qoy` / `dəyişən` mapping is a placeholder removed from generated Python, rather than a new declaration semantic.
- Execution uses `runpy` without a sandbox. The playground binds to `127.0.0.1` by default, but the CLI allows a different host; exposing it beyond a trusted local environment would permit submitted code to execute with the server process's privileges. CORS is set to wildcard in the handler.
- The implementation does not establish a dedicated Unicode identifier policy or canonical normalization contract.

### 2.3 ANC relevance

Nasimi is meaningful prior art for Azerbaijani syntax design, bilingual/script variants, educational ergonomics, and source translation. It is not an independent compiler architecture. ANC should not dismiss it as “only keyword replacement”: the Python tokenizer and phrase-level grammar rewrites are deliberate implementation choices, although Python remains the underlying language.

## 3. az-lang-nlp — Azerbaijani NLP toolkit

**Repository:** https://github.com/az-ai-labs/az-lang-nlp  
**Inspected commit:** `9341272f87ad32763563cf1cc40bb7b7ff41e9c9` (2026-02-25)  
**License:** Apache-2.0 in repository metadata.  
**Go requirement:** `go 1.25.7` in go.mod.

### 3.1 Scope

The toolkit is a pure-Go Azerbaijani NLP library with packages for:
- Latin/Cyrillic transliteration;
- tokenization with byte offsets;
- stem and suffix-chain morphological analysis;
- Azerbaijani-aware casing;
- number/text conversion;
- entity extraction;
- date/time parsing;
- diacritic normalization;
- spelling;
- language detection;
- keyword extraction, validation, sentiment, and text chunking.

It includes unit tests, golden test data, fuzz tests, and selected security tests in the repository tree. These are evidence of test infrastructure, not proof that all tests pass or that quality is independently established.

### 3.2 Linguistic implementation details

The morphology package documents a table-driven morphotactic finite-state/backtracking analyzer. It uses vowel harmony, consonant assimilation, suffix ordering, and a dictionary of approximately 12K stems. The source explicitly documents limitations: unknown stems may be over-stemmed; some vowel-drop restoration requires dictionary presence; and ambiguous analyses can be ranked incorrectly.

The `azcase` package handles Azerbaijani dotted/dotless I case conversion. Its `ComposeNFC` function explicitly states that it composes only known Azerbaijani NFD pairs and is **not full Unicode NFC**; full normalization must be provided externally. This is a useful distinction for ANC's Unicode policy.

The morphology package documents Azerbaijani Latin NFC input and recommends transliteration for Cyrillic. The tokenizer documents byte-offset invariants and also lists sentence-splitting limitations (e.g. quote/parenthesis nesting and some abbreviations).

### 3.3 ANC relevance

This toolkit is the strongest new candidate for an optional Azerbaijani linguistic adapter. It may inform:
- Azerbaijani casing and normalization tests;
- suffix/allomorph inventories;
- morphology-aware diagnostics or optional language tooling;
- test-corpus construction and Unicode edge cases.

It must not be treated as a compiler lexer/parser or as an authoritative grammar engine. Its morphology is a natural-language analyzer, not a programming-language semantic system. Do not make it a required dependency until license/data provenance, API stability, version compatibility, and actual integration tests are completed.

## 4. Comparative boundary

| Project | Independent lexer/parser/AST | Independent semantic/type layer | Runtime/backend | Azerbaijani writing support | Classification |
|---|---|---|---|---|---|
| AzLang | Yes, Rust tokenizer/parser/AST | Validator exists; completeness is not established | FASM/ELF64 target documented; inspected transpiler has incomplete paths | Azerbaijani letters can occur in identifiers; inspected keywords are English | Independent language/compiler project, implementation incomplete in inspected paths |
| Nasimi | Python tokenizer plus regex phrase rewrites; no independent parser/AST | No independent static type system | Python `runpy` | AZJ Latin and AZB Arabic keyword maps | Azerbaijani source layer over Python |
| az-lang-nlp | NLP tokenizer, not programming-language lexer/parser | Morphological analysis, not programming-language type checking | NLP library/API | Azerbaijani Latin/Cyrillic | Language technology toolkit, not a programming language |
| TurkicNLP | NLP pipeline tokenization/parsing, not compiler frontend | Linguistic POS/morphology, not compiler typing | NLP toolkit backends | Azerbaijani components documented | Turkic NLP infrastructure |

## 5. Revised research implications

The source audit further narrows what ANC can credibly claim:
- Independent lexer/parser/AST/compiler architecture already exists in AzLang.
- Azerbaijani-first educational source syntax and dual-script keyword mapping already exist in Nasimi.
- Azerbaijani casing, transliteration, tokenization, normalization, and morphology tooling already exists in az-lang-nlp and other projects.
- A standalone natural-language morphology engine is not equivalent to morphology-aware programming-language semantics.
- A claim of “first Azerbaijani programming language” or “first Azerbaijani language technology stack” is not supported.

Potential research contribution remains to be demonstrated through a carefully specified Azerbaijani-native grammar/compiler, reproducible semantic tests, and a compiler-aware code-generation evaluation. A specific morphology-to-static-semantics integration would require a precise formal definition and comparison against Kip and other prior art.

## References

1. AzLang source repository: https://github.com/AzLangProgramingLanguage/AzLang
2. AzLang frontend documentation: https://github.com/AzLangProgramingLanguage/AzLang/blob/main/azlang-docs/src/internals/frontend.md
3. Nasimi source repository: https://github.com/arazgray/nasimi
4. Nasimi implementation: https://github.com/arazgray/nasimi/blob/main/nasimi.py
5. az-lang-nlp repository: https://github.com/az-ai-labs/az-lang-nlp
6. az-lang-nlp source: `morph/morph.go`, `morph/fsm.go`, `morph/suffixes.go`, `azcase/nfc.go`, `azcase/case.go`, `tokenizer/tokenizer.go`
7. TurkicNLP repository: https://github.com/turkic-nlp/turkicnlp
