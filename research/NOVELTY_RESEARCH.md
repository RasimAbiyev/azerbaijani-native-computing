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

