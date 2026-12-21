# ANC Phase 1 — Comparative Prior-Art Matrix

**Status:** Working comparison; not a completed systematic literature review  
**Scope:** Natural-language programming syntax, compiler architecture, morphology, type systems, formalization, and relevance to AZERLANG  
**Last updated:** 2026-12-21

## 1. Comparison principles

This matrix distinguishes:
- **Verified implementation evidence:** repository/source files inspected.
- **Publication claims:** capabilities described by an academic paper.
- **Project documentation:** claims made by project documentation but not independently executed in this review.
- **Unknown / pending:** not yet established.

A feature should not be marked as implemented merely because it appears in a roadmap or paper. The matrix is a working research artifact, not a claim that all prior art has been exhaustively identified.

## 2. Comparative matrix

| System | Natural-language surface | Independent grammar / parser | Morphology in semantics or typing | Static type system | Runtime / backend | Formal verification | Main relevance to AZERLANG |
|---|---|---|---|---|---|---|---|
| TPD (2004), Sercan Tutar | Turkish-syntax beginner language | Thesis describes a compiler and Turkish-syntax language; implementation details require further source inspection | No evidence identified so far | Thesis discusses procedural/functional language and list type; full type discipline requires inspection | Java code generation reported | Not established | Early Turkish-syntax programming-language prior art; prevents broad novelty claims |
| Chameleon (2018), Bingöl et al. | Turkish programming language | Academic paper describes language design and implementation; source-level audit pending | No evidence identified so far | Needs detailed paper/source verification | Multiple platform output reported | Not established | Academic prior art for Turkish-language programming syntax |
| Nasimi 1.0 | Azerbaijani Latin-script and Arabic-script keyword/phrase layer | Python tokenizer plus regex rewrites; translation to Python, not an independent grammar implementation | No morphology-aware typing established | Inherits Python dynamic semantics | Python source translation and CPython execution | Not established | Direct Azerbaijani programming-language-layer prior art; supports two script modes |
| Sigun | Turkish, phrase-oriented natural syntax | JFlex lexer + CUP LALR parser; custom expression/instruction objects | No morphology-aware typing established | Dynamic runtime checks in inspected Java interpreter | Java interpreter | Not established | Prior art for generated lexer/parser and Turkish phrase grammar; ASCII-only identifier rule |
| Kavun | Turkish-like spoken-language syntax | Line/regex-driven statement parser; Python AST for expressions | No morphology-aware typing established | No static type checker identified | Python-hosted interpreter using compiled/evaluated Python expressions | Not established | Contrast case: natural-language surface over Python execution machinery |
| FEYZ | Turkish keywords and syntax | C++ project; frontend details not verified | Not established | README describes dynamic language | Compiled execution described; source not verified | Not established | Discovery lead for Turkish-keyword compiled language; documentation-only screening |
| WorldLang | 31 natural languages including Azerbaijani (project claim) | Recursive-descent parser; localization mapping used by shared parser | No; keyword/token localization rather than grammatical morphology in typing | Dynamic interpreter model | Python interpreter; optional modules and code execution | Not established | Multilingual localization baseline; demonstrates why keyword translation is not equivalent to an independent grammar |
| AzLang | Repository associated with Azerbaijani language project; inspected keywords are English | Rust tokenizer, parser, AST, validator and transpiler | No Azerbaijani morphological typing established | Type inference and validation present but incomplete paths observed | FASM/ELF64 target documented; transpiler incomplete in inspected source | Not established | Direct Azerbaijani-associated compiler prior art; important architecture comparator |
| Kip (2026) | Turkish morphosyntactic surface | Dedicated parser; morphological candidates retained | Yes; case suffixes influence argument alignment, overload selection, and type-directed disambiguation | Static functional type system; polymorphic ADTs and pattern matching | Current repo: Rust runtime, JS codegen, x86-64 Linux native compiler path; paper describes earlier Haskell implementation | Rocq formalization of a core calculus with progress, preservation, and elaboration correctness | Closest conceptual prior art for morphology-aware programming; AZERLANG needs an Azerbaijani-specific, measurable contribution |
| MorAz (2018) | Not a programming language | Finite-state morphological analyzer, not a programming-language parser | Not a compiler type system | Not applicable | HFST/FST analyzer and paper-described service interface | Not established | Candidate linguistic subsystem / analyzer prior art; not a compiler architecture |

## 3. Key findings

### 3.1 Localization is not the same as morphosyntactic programming

WorldLang demonstrates multilingual keyword localization through a shared parser configuration. That is useful prior art, but it does not establish morphology-aware type checking or an independently designed Azerbaijani grammar.

### 3.2 Azerbaijani-associated compiler prior art exists

AzLang is a real compiler project with tokenizer, parser, AST, validator, and transpiler components. The inspected current keyword mapping is English, and the inspected code did not establish an Azerbaijani-native morphology-aware grammar. Its incomplete implementation paths must be described precisely rather than dismissed.

### 3.3 Morphology-aware programming is already established by Kip

Kip is the strongest conceptual comparator in this matrix. It retains Turkish morphology through parsing and uses case labels in typed elaboration, overload resolution, and argument-role recovery. It also documents ambiguity handling and a formalized core calculus.

Therefore, the general claim "using grammatical morphology as part of a programming language's type system" is not a novel ANC contribution by itself.

### 3.4 Azerbaijani morphology resources are not the same as compiler semantics

MorAz establishes Azerbaijani finite-state morphology prior art. It does not establish a programming language or compiler type system. An AZERLANG design may use an analyzer through a provider interface, but it must not confuse lexical/morphological analysis with semantic validation.

### 3.5 Azerbaijani language-layer prior art is now confirmed

Nasimi is an inspected Azerbaijani-language layer over Python with Latin and Arabic-script vocabulary packs, CLI, playground, and VS Code syntax support. Its implementation translates source to Python and executes it with Python; it does not establish an independent AST, static type system, or standalone runtime. AZERLANG must acknowledge Nasimi and avoid claims that Azerbaijani-language programming syntax itself is new. See `NASIMI_SOURCE_CODE_AUDIT.md`.

The AzLang organization also has a separate website repository whose landing page describes an Azerbaijani-syntax language. This is a project-level claim and is not yet reconciled with the compiler repository snapshot inspected earlier, where the keyword table was English. The compiler repository, website, and any newer source branch/version must be cross-checked before drawing a definitive conclusion about AzLang's current syntax. See https://github.com/AzLangProgramingLanguage/website.

### 3.6 AzLang website/compiler discrepancy

The AzLang website describes Azerbaijani-native syntax and type safety, while the inspected compiler documentation/examples use English keywords (`const`, `var`, `enum`, `op`, `if`, `else`). This discrepancy is unresolved. A specific release/commit must be compiled against Azerbaijani examples before the current language syntax can be classified confidently.

### 3.7 Other newly surfaced Turkish-language projects

Search results also identified FEYZ, Sigun, and Kavun as Turkish-keyword or Turkish-like syntax projects. They are discovery leads only; no source audit has yet been completed. They should be screened before Phase 1 is closed.

### 3.8 Academic evidence update: TPD and Chameleon

TPD (Sercan Tutar, METU M.S. thesis, 2004) is confirmed as an academic Turkish-syntax language with procedural and functional paradigms, built-in lists, compiler diagnostics, Java target code, and a GUI/editor. Full thesis text has not yet been inspected. Chameleon (Bingöl et al., 2018) is confirmed by its full article as a Turkish-syntax compiler/interpreter pipeline: lexical analysis, syntactic analysis, intermediate-code generation, and platform-specific interpreters. It reports a three-week educational study with 22 + 34 high-school students and questionnaire-based self-reports; this is not causal evidence of learning gains. Hatipoğlu (2024) adds Turkish conversational natural-language-to-Python code generation using a Transformer, based on thesis abstract evidence. See `ACADEMIC_PRIOR_ART_TPD_CHAMELEON_TURKISH_CODEGEN.md`.

### 3.9 Earlier Turkish-syntax projects remain relevant

TPD and Chameleon establish that Turkish-language programming syntax predates Kip. Their precise technical capabilities and source availability should be further verified before fine-grained comparison.

## 4. Candidate AZERLANG research differentiation

The following are research hypotheses, not verified novelty claims:

- A North Azerbaijani linguistic specification for compiler-facing morphology, independently validated against Azerbaijani grammar and corpus evidence.
- A controlled comparison of alternative Azerbaijani syntax strategies: keyword localization, morphology-assisted syntax, and a constrained natural-language-like grammar.
- Explicit modeling of Azerbaijani suffix allomorphy and ambiguity, including the effect on parsing, name resolution, and diagnostics.
- A reproducible benchmark comparing AZERLANG and baseline approaches on Azerbaijani programming tasks.
- A validated interface between Azerbaijani code-generation models and a deterministic, typed AZERLANG compiler.
- Formal semantics for the implemented AZERLANG language subset, with proofs or machine-checkable properties where feasible.

Any claim of contribution must be tied to an experiment, formal result, dataset, or implementation that distinguishes it from Kip and other prior art.

## 5. Evidence and audit documents

- `AZLANG_SOURCE_CODE_AUDIT.md` — repository-level audit of AzLang.
- `MORAZ_SOURCE_CODE_AUDIT.md` — source-level audit of MorAz.
- `KIP_SOURCE_CODE_AUDIT.md` — paper and current repository audit of Kip.
- `NASIMI_SOURCE_CODE_AUDIT.md` — source-level audit of Nasimi.
- `TURKISH_LANGUAGE_PROJECTS_SCREENING.md` — source/documentation screening of Sigun and Kavun, plus preliminary FEYZ and AzLang discrepancy notes.
- `ACADEMIC_PRIOR_ART_TPD_CHAMELEON_TURKISH_CODEGEN.md` — primary-source review of TPD, Chameleon, Turkish natural-language-to-code thesis, and localization framework.
- `MORPHOLOGY_INTEGRATION.md` — architecture note on optional morphology integration.
- `NOVELTY_RESEARCH.md` — broad ANC prior-art investigation.

## 6. Remaining verification work

1. Obtain and inspect the full TPD thesis; confirm implementation architecture, grammar, type system, and Java backend details.
2. Inspect the full Chameleon paper and any available implementation.
3. Verify WorldLang version/commit and rerun selected tests if implementation claims are needed.
4. Complete AzLang targeted tests for the suspected lexer non-progress path and inspect compiler output behavior.
5. Review Kip's formalization repository and license independently; inspect TRmorph data provenance and redistribution terms.
6. Verify AzLang's current compiler syntax against a tagged release and runnable Azerbaijani examples.
7. Obtain FEYZ source at a stable repository revision and inspect the C++ frontend/runtime.
8. Systematically search OpenAlex, Crossref, Google Scholar, ACL Anthology, ACM DL, IEEE Xplore, arXiv, and patent databases for Azerbaijani programming languages, morphosyntactic programming, and Azerbaijani code generation.
9. Build a complete BibTeX library and record search dates, query strings, inclusion criteria, and excluded records.
8. Screen FEYZ, Sigun, and Kavun and verify whether they are distinct projects or forks/reimplementations.

11. Only then finalize the research-gap report.

## 7. Current assessment

Phase 1 remains **in progress**. The evidence already establishes several important prior-art families. The next decisive task is not to assert novelty, but to complete systematic discovery and define a narrow, falsifiable research question for AZERLANG.


### 3.10 Code-generation benchmark prior art (2023–2026)

- **MCoNaLa (Wang et al., Findings of EACL 2023):** 896 natural-language/code pairs in Spanish, Japanese, and Russian. It establishes multilingual NL-to-code benchmark precedent, but its stated language set does not include Turkish or Azerbaijani.
- **HumanEval-XL (Peng et al., LREC-COLING 2024):** 23 natural languages × 12 programming languages, 22,080 prompts, average 8.33 test cases. The listed Turkic-language coverage is Turkish; Azerbaijani is not listed. This is a substantial multilingual benchmark and must be included in AZ-CodeBench comparisons.
- **EN-TR CodeBench / The Cost of Asking in Turkish (İncidelen et al., MRL 2026):** 60 Python problems, 811 unit tests, English/Turkish/Turkish-localized prompt conditions, pass@1 across five open-source code LLMs. The authors report Turkish prompt performance losses, especially on harder problems, driven mainly by runtime and logic errors. This is the closest benchmark precedent for an Azerbaijani parallel prompt-language study.
- **Hatipoğlu (2024):** Turkish natural-language-to-Python generation thesis; adjacent model-generation prior art.

Implication: AZ-CodeBench cannot claim novelty merely because it is multilingual or non-English. A defensible candidate would need Azerbaijani-specific linguistic controls, transparent task provenance, validated native-language annotations, executable semantic tests, and reproducible error analysis.


### 3.11 Azerbaijani morphology foundation: Ehsani et al. (2017)

Ehsani, Özenç, and Solak (FSMNLP 2017) published an FST description of Azerbaijani Turkish nominal and finite-verb morphology. The paper uses slot-based nominal paradigms and FST paths for major verb inflection, and explicitly discusses Azerbaijani-specific morphotactic/phonological differences from Turkish. This predates MorAz (2018) and should be treated as foundational Azerbaijani computational-morphology prior art. It is not itself a programming language or compiler. The authors' “first FST implementation” statement is scoped to their knowledge and to noun/finite-verb inflection, not to every form of Azerbaijani NLP resource. DOI: 10.18653/v1/W17-4008. See SYSTEMATIC_SEARCH_PROTOCOL.md, section 12.


### 3.12 Azerbaijani foundation models and NLU benchmarks: Isbarov et al. (2024)

The SIGTURK 2024 paper *Open foundation models for Azerbaijani language* introduces DOLLMA (651.1 million words), aLLMA small/base/large encoder models, a 64k WordPiece tokenizer, and Azerbaijani NLU datasets/benchmarks including AZE-SCI and AZE-NSP. This is direct prior art for Azerbaijani corpus construction, training Azerbaijani-only encoder models, tokenization, and NLU evaluation. The inspected paper describes NLU tasks, not an executable code-generation benchmark. AZERLM therefore cannot claim novelty merely for an Azerbaijani corpus, tokenizer, model trained from scratch, or NLU benchmark. See AZERBAIJANI_FOUNDATION_MODEL_PRIOR_ART.md. DOI: 10.18653/v1/2024.sigturk-1.2.


### 3.13 AZ-Eval (2026) — Azerbaijani-English LLM evaluation prior art

Nihat Garibli's AZ-Eval provides parallel Azerbaijani-English factual short-answer QA with human verification, Azerbaijani inflection aliases, nested scoring normalizations, and paired statistical comparisons. The v0.1.0 Zenodo release and current GitHub/HF artifacts describe 356 items. A later Zenodo v2.0.1 record (record 22695092) reports 1,006 items and a 708-item control stratum; the release DOI/manifest still needs reconciliation because the public GitHub README/HF snapshot remains at 356. AZ-Eval is not a code-generation or executable-program benchmark. It is prior art for morphology-aware and script-aware Azerbaijani LLM evaluation. ANC must distinguish AZ-CodeBench by compiler execution, semantic tests, and code-specific error analysis. See `AZ_EVAL_TURKICNLP_PRIOR_ART_AUDIT.md`.

### 3.14 TurkicNLP (2026) — Azerbaijani NLP infrastructure

The open-source TurkicNLP toolkit documents Azerbaijani Latin/Cyrillic support, FST and neural morphology, POS/lemma/dependency processing, transliteration, and a multi-backend pipeline. Its own roadmap identifies low Azerbaijani Apertium coverage (including missing common verbs), disambiguation issues, and limitations in morpheme-segmentation evaluation. It is an optional linguistic resource, not an independent programming-language compiler. Its documented Python/platform constraints also make it unsuitable as an assumed mandatory dependency for ANC's Windows/Python 3.13 environment. See `AZ_EVAL_TURKICNLP_PRIOR_ART_AUDIT.md`.


### 3.15 AzLang — current Rust source snapshot (2026-12-21)

Current main tree inspection confirms a Rust tokenizer/parser/AST/validator/transpiler/compiler architecture and an FASM/ELF64 target described in documentation. However, the inspected keyword table maps English keywords (`var`, `if`, `while`, `op`, `return`, types) to tokens; Azerbaijani letters are accepted incidentally through `char.is_alphanumeric()`. Several transpiler branches contain `todo!()`, `transpile_module()` returns an empty string, and compiler pipeline orchestration remains commented/TODO in the inspected snapshot. No build or tests were run. AzLang is independent compiler prior art, but source completeness and Azerbaijani-first implementation claims require careful version-specific qualification. Source audit: `AZLANG_NASIMI_AZLANG_NLP_SOURCE_AUDIT.md`.

### 3.16 Nasimi 1.0 — current Python source-layer snapshot (2026-12-21)

Nasimi supports Azerbaijani Latin (AZJ) and Arabic-script (AZB) keyword maps, phrase-level regex rewrites, Python `tokenize`, token-name substitution, Python source reconstruction, and execution via `runpy`. It is explicit about being an educational Python layer. It has no independent parser, AST, static type system, VM, or compiler backend in the inspected source. Regex phrase rewrites precede tokenization and need string/comment edge-case testing. The local playground executes arbitrary Python and is not sandboxed; default binding is loopback, but custom host binding changes exposure. Root license: MIT. Source audit: `AZLANG_NASIMI_AZLANG_NLP_SOURCE_AUDIT.md`.

### 3.17 az-lang-nlp — Azerbaijani NLP toolkit (2026)

A pure-Go Apache-2.0 NLP toolkit with Azerbaijani casing, Latin/Cyrillic transliteration, tokenization, morphology FSM/backtracking, spelling, normalization, and other text processors. Its `ComposeNFC` explicitly handles only selected Azerbaijani decomposed pairs and is not full Unicode NFC. The morphology source documents over-stemming and ambiguous parse ranking limitations. This is relevant optional language infrastructure, not a compiler lexer/parser/type system. Source audit: `AZLANG_NASIMI_AZLANG_NLP_SOURCE_AUDIT.md`.
