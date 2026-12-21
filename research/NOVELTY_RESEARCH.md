# ANC Novelty Research

**Project:** Azerbaijani Native Computing (ANC)

**Research Status:** In Progress — initial prior-art findings, AZERLANG design comparison, MorAz source inspection, and a provisional morphology candidate set are documented; systematic AZERLM and integrated-architecture review remains incomplete.

**Objective:** Establish the scientific and technical novelty of ANC
through systematic investigation of existing research and implementations.

---

## 1. Research Objectives

Determine whether an integrated Azerbaijani-native computing ecosystem
combining a programming language, language model, and execution
architecture represents a meaningful research gap.

## 2. AZERLANG: Prior Art Investigation

Investigate:

- Azerbaijani programming languages.
- Natural-language-based programming languages.
- Multilingual programming language architectures.
- Native-language compiler implementations.
- Language-specific syntax and semantic systems.
- Existing Azerbaijani programming tools.

Research questions:

1. Does an independently implemented Azerbaijani-native programming
   language already exist?
2. Are there existing Azerbaijani-language compilers?
3. How do existing natural-language programming systems work?
4. What technical limitations remain unresolved?

## 3. AZERLM: Prior Art Investigation

Investigate:

- Azerbaijani language models.
- Azerbaijani foundation models.
- Low-resource language model architectures.
- Multilingual versus language-specialized models.
- Azerbaijani reasoning and code-generation capabilities.
- Linguistic tokenization and morphology.

Research questions:

1. What Azerbaijani-focused foundation models already exist?
2. What are their architectural characteristics?
3. What linguistic limitations have been documented?
4. Is there an identifiable research gap in native Azerbaijani reasoning?

## 4. Integrated ANC Architecture

Investigate existing approaches combining:

- Natural language understanding.
- Programming language generation.
- Compiler infrastructure.
- Runtime execution.
- AI-assisted software development.

Research question:

Does a dedicated architecture integrating an Azerbaijani
foundation model with an independently developed Azerbaijani
programming language offer a demonstrable research contribution?

## 5. Research Sources

Search and document findings from:

- Google Scholar
- Semantic Scholar
- OpenAlex
- Crossref
- arXiv
- ACL Anthology
- IEEE Xplore
- ACM Digital Library
- GitHub
- Google Patents
- WIPO PATENTSCOPE

## 6. Comparative Analysis

For every relevant existing solution, record:

| Attribute | Description |
|---|---|
| Project | Name of the existing solution |
| Year | Publication or release year |
| Language | Supported natural or programming languages |
| Architecture | Technical architecture |
| Capabilities | Main functionality |
| Limitations | Identified limitations |
| Relevance | Relationship to ANC |
| Source | Verifiable URL or DOI |

## 7. Research Gap

This section will identify:

- Existing capabilities.
- Unresolved technical problems.
- Linguistic limitations.
- Architectural limitations.
- Potential original contributions.

No novelty claim should be made before this investigation.

## 8. Potential Research Contributions

To be determined through evidence-based investigation.

## 9. Conclusions

Pending research.

## 10. References

All references must be verifiable and accurately attributed.

# Initial Prior-Art Findings
**Research date:** 2026-12-19

## AZERLANG

### 1. AzLang
Repository:
https://github.com/AzLangProgramingLanguage/AzLang

Description:
An Azerbaijani-syntax programming language project.

Reported components:
- AST
- Transpiler
- Validator
- Core components

Status:
Direct prior art. Full source-code and implementation analysis required.

### 2. Azedev AzLang
Website:
https://www.azedev.com/

Description:
A minimal programming language listed as a beta product.

Status:
Direct prior art. Compiler architecture and language specification
require further investigation.

### 3. WorldLang
Repository:
https://github.com/ZiadRabea/WorldLang

Description:
A multilingual programming language interpreter supporting
31 natural languages, including Azerbaijani.

Status:
Relevant multilingual programming prior art.

## AZERLM

### 1. Khazri 3
Model:
https://huggingface.co/Yusiko/khazri-3

Reported characteristics:
- Approximately 1 billion parameters.
- Trained from scratch.
- Azerbaijani, English, Russian and Turkish.
- Dedicated tokenizer.

Status:
Direct prior art for Azerbaijani-focused foundation models.

### 2. Prometheus
Website:
https://llm.az/prometheus/

Description:
A model marketed as natively built for Azerbaijani.

Status:
Direct prior art. Independent technical verification required.

### 3. SIBA Meristem 1.0
Model:
https://huggingface.co/aghasalim/siba-meristem-1.0

Description:
A multilingual model adapter based on Qwen.

Status:
Relevant prior art for Azerbaijani multilingual model adaptation.

### 4. Open Foundation Models for Azerbaijani Language

Publication:
https://aclanthology.org/2024.sigturk-1.2/

Authors:
Jafar Isbarov, Kavsar Huseynova, Elvin Mammadov,
Mammad Hajili and Duygu Ataman.

Year: 2024

Contributions:
- Azerbaijani text corpus.
- Encoder-only language models.
- Evaluation datasets.
- Comparative model evaluation.

Status:
Established academic prior art.

### 5. Azercell and AWS

Publication:
https://aws.amazon.com/blogs/machine-learning/training-azerbaijani-language-models-on-amazon-sagemaker-ai/

Date: 2026-05-28

Reported contributions:
- Custom Azerbaijani tokenizer.
- Continued pretraining.
- LoRA fine-tuning.
- Token efficiency improvements.

Status:
Relevant industrial prior art.

## Preliminary Research Assessment

The existence of Azerbaijani-syntax programming languages and
Azerbaijani-focused foundation models is established.

Therefore, ANC must not claim originality based solely on
creating either component.

The potential research contribution may instead concern
their formal integration, linguistic architecture,
compiler semantics, and verifiable execution.

Further investigation is required before any novelty claim.

## Follow-up Prior-Art Review — Azedev AzLang
**Research date:** 2026-12-21

### Project identity clarification

The Azedev product page links to `https://azlang.pages.dev/`, whose GitHub link identifies the repository as `https://github.com/Prestgg1/AzLang`. This is a separate project identity from `AzLangProgramingLanguage/AzLang`, examined earlier. Findings about one repository must not be attributed to the other without evidence.

### Publicly documented claims

The Azedev product page lists AzLang as a beta developer tool. Its product page identifies version 0.0.2 and describes the language as Azerbaijani-language, type-safe, performance-oriented, cross-platform, and implemented in Rust. These are project-page claims, not independently benchmarked results.

The public documentation landing page describes Azerbaijani keywords, a strong type system, object-oriented support, and pattern matching. Its introductory example is:

```text
Çap ("Salam Dünya")
```

The homepage also displays the following syntax elements:

- `növ` for an enum/type declaration in the displayed example;
- `funksiya` for function declaration;
- `çap` for output;
- `gözlə` for an async/await-related feature;
- `al` for HTTP requests;
- `json` for JSON parsing.

These examples establish that the project publicly demonstrates Azerbaijani-language keywords and constructs. They do not establish the complete grammar, parser behavior, compiler architecture, or semantic rules.

### Evidence limitations

The detailed documentation routes for variables, text, functions, and conditionals were not retrievable during this review. The linked GitHub repository could not be inspected through the available repository-file interface. Therefore, the following remain unverified:

- lexer and parser implementation;
- AST representation and grammar specification;
- compiler or transpiler pipeline;
- type-checking rules and diagnostics;
- runtime and standard-library implementation;
- supported target platforms and actual portability;
- reproducible performance claims;
- test suite, release artifacts, and installation workflow.

The website describes the project as beta. Its claims about Rust-level performance, memory safety, and zero-cost abstractions should be treated as promotional statements until supported by code inspection and reproducible measurements.

### Relevance to ANC / AZERLANG

Azedev AzLang is direct prior art for the broad idea of an Azerbaijani-keyword programming language. Consequently, ANC must not claim novelty merely for introducing Azerbaijani keywords such as `əgər`, `funksiya`, or `çap`.

A possible distinction for AZERLANG would need to be demonstrated through concrete technical properties, such as a formally specified morphology-aware grammar, explicit handling of Azerbaijani inflection and ambiguity, a reproducible compiler pipeline, or a validated natural-language-to-code interface. These are research hypotheses, not established novelty claims.

### Provisional classification

| Dimension | Current evidence | Confidence |
|---|---|---|
| Azerbaijani keywords | Public examples and documentation | High |
| Type system | Product/documentation claim | Medium |
| Object-oriented support | Documentation claim | Medium |
| Pattern matching | Documentation claim | Medium |
| Rust implementation | Product-page claim | Medium |
| Lexer/parser/compiler internals | Not inspected | Unknown |
| Runtime performance | No reproducible benchmark inspected | Unknown |
| Morphology-aware parsing | No evidence found in reviewed public pages | Unknown |

### Sources

- Azedev product page: https://www.azedev.com/
- AzLang public site: https://azlang.pages.dev/
- AzLang documentation: https://azlang.pages.dev/docs
- Linked repository: https://github.com/Prestgg1/AzLang

This review is limited to publicly accessible product and documentation pages as inspected on 2026-12-21. No source-code-level conclusion is made.

## Follow-up Prior-Art Review — WorldLang (Azerbaijani Language Pack)
**Research date:** 2026-12-21

### Project and scope

Repository: https://github.com/ZiadRabea/WorldLang

WorldLang describes itself as a Python tree-walking interpreter with multilingual keyword packs. Its README lists 31 supported languages, including Azerbaijani, and describes a shared Lexer → Parser → AST → Runtime pipeline. The repository contains `data/Azerbaijani_KW.json`, which was inspected directly.

### Azerbaijani keyword pack

The inspected JSON file maps shared interpreter concepts to Azerbaijani strings. Examples include:

| Interpreter concept | WorldLang keyword |
|---|---|
| variable declaration | `dəyişən` |
| and / or / not | `və` / `və_ya` / `deyil` |
| if / else | `əgər` / `yoxsa` |
| function | `funksiya` |
| return | `qaytar` |
| print | `çap_et` |
| break / continue | `qır` / `davam_et` |
| integer / float | `tam` / `nöqtəli` |

The pack also localizes several built-in function names. This is concrete evidence that Azerbaijani is represented by a data-driven keyword mapping, not merely mentioned in the README.

### Source-code architecture inspected

The following repository files were inspected:

- `data/Azerbaijani_KW.json`
- `bin/KWLoader.py`
- `bin/Lexer.py`
- `bin/Parser.py`
- `bin/Tokens.py`
- `bin/setlang.py`
- `bin/Translator.py`

The inspected implementation supports these conclusions:

1. `KWLoader.py` loads a language-specific JSON dictionary and builds the keyword list from its values.
2. `Lexer.py` obtains the selected language pack, tokenizes source text, and classifies an identifier as a keyword when its complete string exactly matches an entry in the selected keyword list.
3. `Parser.py` receives the same language dictionary and compares keyword tokens against dictionary values. Its grammar productions and AST node classes are shared; the parser does not show a separate Azerbaijani grammar.
4. `Tokens.py` defines generic token categories such as identifier, keyword, integer, string, operators, and newline.
5. `Translator.py` reverses the source keyword dictionary and maps recognized keyword tokens to target-language equivalents. Its identifier handling also attempts to translate identifiers when they resolve to known built-in names followed by a call parenthesis.
6. `setlang.py` selects a language through the `wlanguage` environment variable.

The source therefore supports a characterization of WorldLang as a shared interpreter grammar with language-specific lexical keyword dictionaries and token-based translation. This is a useful multilingual architecture, but it is not evidence of morphology-aware Azerbaijani parsing.

### What the inspected implementation does not establish

No inspected file demonstrated:

- Azerbaijani inflectional morphology or suffix segmentation;
- vowel harmony or morphophonological alternation rules;
- case, possession, person, or number features in the parser;
- productive parsing of multiple inflected forms for one grammatical function;
- Azerbaijani-specific syntactic productions;
- a formal Azerbaijani grammar or morphology-aware AST;
- a dedicated Azerbaijani compiler or type system.

The lexer accepts non-delimiter characters as part of identifiers and uses exact keyword-string matching. Thus, a suffixed form of a keyword would not automatically be recognized as that keyword unless that exact form were separately listed in the keyword table. This observation follows from the inspected lexer logic; it is not a claim that every possible Azerbaijani program fails.

The repository README documents Arabic and English factorial examples. An Azerbaijani factorial example at the previously checked path `bin/examples/factorial_Azerbaijani.world` was not found, so no executable Azerbaijani example was validated in this review. The existence of the Azerbaijani keyword pack is verified; complete language-pack execution coverage remains unverified.

### Relevance to ANC / AZERLANG

WorldLang is direct prior art for multilingual programming through localized keywords, shared token types, a common parser, and cross-language token translation. ANC must not claim novelty for the general idea of supporting Azerbaijani keywords in a programming interpreter.

A potentially meaningful AZERLANG distinction would need to be implemented and evaluated rather than asserted. Candidate differentiators include:

- a formally specified Azerbaijani grammar rather than only keyword substitution;
- morphology-aware lexical and syntactic analysis;
- explicit representation of suffixes, allomorphy, case, possession, agreement, and ambiguity where relevant;
- stable compiler semantics and source-aware diagnostics;
- tests measuring accepted/rejected inflected forms and ambiguity handling;
- a reproducible comparison against keyword-mapping baselines.

These are proposed research directions, not yet demonstrated novel contributions. A native-speaker linguistic review of the WorldLang Azerbaijani vocabulary is also needed before making detailed claims about translation quality.

### Provisional evidence assessment

| Dimension | Finding | Confidence |
|---|---|---|
| Azerbaijani keyword pack exists | JSON file inspected | High |
| Shared multilingual keyword loader | Source inspected | High |
| Exact-match keyword classification | Lexer source inspected | High |
| Shared parser and AST node model | Parser source inspected | High |
| Cross-language keyword translation | Translator source inspected | High |
| Morphology-aware Azerbaijani parsing | No evidence in inspected files | Medium |
| Azerbaijani-specific grammar | No evidence in inspected parser | Medium |
| End-to-end Azerbaijani example execution | Not validated | Unknown |

### Sources

- Repository: https://github.com/ZiadRabea/WorldLang
- Azerbaijani keyword pack: https://github.com/ZiadRabea/WorldLang/blob/main/data/Azerbaijani_KW.json
- Keyword loader: https://github.com/ZiadRabea/WorldLang/blob/main/bin/KWLoader.py
- Lexer: https://github.com/ZiadRabea/WorldLang/blob/main/bin/Lexer.py
- Parser: https://github.com/ZiadRabea/WorldLang/blob/main/bin/Parser.py
- Translator: https://github.com/ZiadRabea/WorldLang/blob/main/bin/Translator.py
- WorldLang README and architecture description: https://github.com/ZiadRabea/WorldLang

This is a source-level review of selected files on 2026-12-21, not a full audit or independent runtime test.

## Comparative Prior-Art Matrix — AZERLANG
**Research date:** 2026-12-21  
**Scope:** Three identified projects relevant to Azerbaijani or multilingual programming syntax. This matrix compares only evidence recorded in the preceding reviews; it is not an exhaustive market or literature survey.

### Project identity and evidence matrix

| Criterion | AzLangProgramingLanguage/AzLang | Azedev / Prestgg1/AzLang | ZiadRabea/WorldLang |
|---|---|---|---|
| Project type | Azerbaijani-related programming-language project; docs reviewed | Azerbaijani-language programming-language beta | Multilingual Python interpreter |
| Azerbaijani syntax evidence | Earlier documentation review found predominantly English-language keywords; full implementation audit pending | Azerbaijani keywords and examples publicly documented | Azerbaijani keyword JSON pack inspected |
| Multilingual architecture | Not established in reviewed evidence | Not established in reviewed evidence | Language-specific JSON dictionaries and shared interpreter |
| Lexer evidence | Not independently audited in this comparison | Source unavailable in reviewed session | Lexer source inspected |
| Parser / grammar evidence | Documentation reports AST/transpiler/validator; grammar details need source verification | Not independently verified | Shared parser and AST node classes inspected |
| Morphology-aware parsing | Not established | Not established | Not found in inspected files |
| Type-system evidence | Not sufficiently verified | Documentation claims a strong type system | Generic runtime/parser features; no Azerbaijani-specific type system established |
| Compiler / execution evidence | Documentation claims components; implementation details pending | Rust implementation claimed on project site; source not audited | Python interpreter architecture described; selected source inspected |
| Runtime / benchmark evidence | No reproducible benchmark reviewed | No reproducible benchmark reviewed | No comparative benchmark run |
| Evidence strength in this review | Low–medium; documentation-level | Medium for public syntax claims, low for internals | High for inspected keyword-loader/lexer/parser mechanisms |
| Main relevance to ANC | Existing language project; verify syntax and actual implementation | Direct prior art for Azerbaijani-language syntax | Direct prior art for localized keywords in a shared multilingual interpreter |

### Evidence interpretation

The projects are not interchangeable and should not be merged into one generic “existing AzLang” entry:

- `AzLangProgramingLanguage/AzLang` and `Prestgg1/AzLang` are distinct repositories.
- The Azedev-linked project publicly demonstrates Azerbaijani syntax, but its internal implementation was not verified in this review.
- WorldLang has the strongest source-level evidence among these three for a multilingual keyword-mapping design. Its inspected parser uses shared grammar structures and its lexer performs exact keyword matching.
- None of the reviewed evidence establishes that these projects implement Azerbaijani suffix morphology as a productive part of parsing. This is an evidence gap, not proof that no such implementation exists elsewhere.

### Preliminary implications for AZERLANG design

The following should be treated as engineering requirements to investigate, not novelty claims:

1. **Formal grammar:** publish a grammar specification with explicit lexical, syntactic, and semantic layers.
2. **Morphological layer:** define which Azerbaijani inflections are legal in identifiers, declarations, commands, and other syntactic positions. Do not assume every natural-language inflection should be accepted as syntax.
3. **Normalization policy:** specify Unicode normalization, Azerbaijani-specific letters, case handling, and identifier equality.
4. **Ambiguity policy:** define how a token that could be an identifier, keyword, or inflected form is resolved, and how ambiguity is reported.
5. **Compiler semantics:** define AST invariants, type rules, scope, evaluation order, and runtime behavior independently of surface-language wording.
6. **Compatibility baseline:** implement a small controlled benchmark in which the same programs are represented using (a) fixed Azerbaijani keywords, (b) WorldLang-style exact keyword mapping, and (c) the proposed AZERLANG morphology-aware design.
7. **Evaluation:** measure parse acceptance, false acceptance, false rejection, ambiguity resolution, diagnostics, and semantic equivalence. Include expert-reviewed gold examples and publish all test cases.

### Current research position

Based on the evidence currently documented, Azerbaijani-language keywords and multilingual keyword localization are established prior art. A claim that AZERLANG is the first Azerbaijani programming language, or that morphology-aware parsing is unprecedented, is not justified.

The defensible next step is to specify a falsifiable technical hypothesis: whether a carefully bounded Azerbaijani morphology-aware syntax layer can improve expressive coverage or usability without increasing ambiguity or damaging deterministic parsing. That hypothesis must be tested against fixed-keyword baselines and reviewed by Azerbaijani linguists and compiler engineers.

### Open verification tasks

- Inspect the full source and release history of `AzLangProgramingLanguage/AzLang`.
- Revisit the source repository linked by Azedev when its contents are accessible; verify compiler pipeline, grammar, and executable examples.
- Run WorldLang's Azerbaijani keyword pack with minimal programs and record actual outputs/errors; inspect the repository's current example inventory.
- Search academic databases and patent repositories for natural-language programming, agglutinative-language parsing, and morphology-aware programming-language front ends.
- Confirm the Azerbaijani keyword translations and terminology with native-speaker review.

