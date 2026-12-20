# AZERLANG Morphology Engine Architecture

**Project:** Azerbaijani Native Computing (ANC)  
**Component:** AZERLANG  
**Document status:** Architecture research proposal; not an implementation specification  
**Date:** 2026-12-20  
**Phase:** Phase 1 — Prior Art, Literature Review & Novelty Assessment  
**Decision status:** Provisional interface recommendation only; engine and syntax choices remain open.

## 1. Purpose

This document evaluates how a morphological analyzer could fit into AZERLANG without making the parser dependent on one analyzer, silently treating every Azerbaijani-looking identifier as natural-language text, or discarding genuine ambiguity.

The current 30-item morphology candidate set (v0.1.2) is provisional research data, not a gold standard. It has not been run through MorAz, reviewed by a native-speaker panel, or independently validated by a linguist. This architecture note therefore defines boundaries and experiments, not a selected production engine.

## 2. Evidence and technical background

### 2.1 Finite-state morphology

Finite-state transducers (FSTs) are an established approach to morphological generation and analysis. A typical two-level design separates lexical/morphotactic structure from surface-form alternations and composes the relevant transducers. In analysis direction, a surface token can map to one or more lexical analyses; ambiguity is represented as multiple outputs rather than hidden by an arbitrary first-match choice.

Foma provides a finite-state compiler and C library, supports morphology-oriented lexc/Xerox-style descriptions, Unicode, Python bindings, and lookup tools. HFST provides a common interface across multiple backends; its documentation describes SFST and foma implementations as unweighted and OpenFst as weighted. These are candidate technologies, not a decision that AZERLANG must use an FST.

MorAz is particularly relevant prior art: Özenç, Ehsani, and Solak (2018) describe an Azerbaijani Turkish analyzer built with a two-level HFST approach and exposed through a web interface/REST service. Its existence means ANC should not frame an Azerbaijani FST analyzer itself as a novel contribution. The paper is available under CC BY through the University of Helsinki research portal, but that does not establish the license of every source-code artifact in the separate MorAz repository. Source-code reuse requires an explicit repository license and dependency review.

### 2.2 Implications for AZERLANG

- An analyzer must be allowed to return zero, one, or multiple analyses.
- Morphological generation and analysis should share a representation where practical, but the compiler must not assume every analyzer supports generation.
- Lexical coverage and grammatical correctness are separate concerns: a well-formed suffix chain may still contain an unknown stem, and a known stem may have multiple valid analyses.
- North Azerbaijani standard forms, dialectal forms, loanwords, proper names, and orthographic normalization need explicit scope. A South Azerbaijani resource must not silently define North Azerbaijani behavior.
- Analyzer output is evidence for parsing, not a semantic verdict.

## 3. Architecture options

### Option A — AZERLANG-owned analyzer

AZERLANG implements its own lexicon, morphotactics, alternation rules, and analyzer/generator.

**Advantages**
- Direct control over language variety, feature labels, diagnostics, and release lifecycle.
- No runtime dependency on a third-party analyzer.
- Can be designed around compiler needs rather than general NLP coverage.

**Risks**
- High linguistic and engineering maintenance burden.
- Requires curated lexicon, validated paradigms, and careful handling of exceptions.
- Recreates substantial existing FST engineering; early coverage would likely be narrow.
- A hand-written suffix matcher would be especially fragile for ambiguity and alternations.

**Assessment:** A valid long-term option if research establishes a clear AZERLANG-specific need. Not justified as the first implementation before a reference corpus and comparison baseline exist.

### Option B — Direct dependency on an external analyzer

The compiler calls MorAz or another external analyzer directly and consumes its native output format.

**Advantages**
- Fastest route to obtaining broad candidate analyses.
- Can reuse existing linguistic work.
- Useful for baseline comparison and error discovery.

**Risks**
- Couples parser behavior and diagnostics to an external schema, version, runtime, and availability.
- Coverage gaps, dialect assumptions, unknown words, and multiple analyses remain compiler concerns.
- MorAz's paper describes a REST interface, but a remote service is unsuitable as a mandatory compiler dependency.
- The separate MorAz source repository's license must be verified before code reuse or redistribution.

**Assessment:** Useful as a research adapter or optional development tool, but not a stable compiler boundary.

### Option C — Pluggable morphology provider boundary

AZERLANG defines its own analyzer-neutral data contract. One or more providers can implement it: a small native prototype, a MorAz adapter, an FST-backed provider, or a future independent analyzer.

**Advantages**
- Separates compiler semantics from analyzer implementation.
- Supports controlled comparison and replacement of engines.
- Allows offline compilation and a deterministic fallback policy.
- Makes ambiguity, unknown words, provenance, and diagnostics explicit.
- Avoids committing prematurely to FST, hand-written rules, or one external service.

**Risks**
- Requires a carefully designed normalized schema and conformance tests.
- Provider differences may not map perfectly into a common feature inventory.
- The abstraction must remain small; a lowest-common-denominator interface could discard useful analyzer-specific data.

**Assessment:** Best provisional architecture boundary. It does not decide which provider will be used in a future release.

## 4. Proposed normalized analysis record

The compiler-facing record should preserve both the original surface token and the analyzer's interpretation. A conceptual record may contain:

| Field | Meaning |
|---|---|
| surface | Exact source spelling, including original Unicode characters |
| normalized_surface | Optional normalized lookup form; never replaces source text |
| lemma | Candidate lemma/stem, if known |
| part_of_speech | Normalized POS label plus optional provider-specific label |
| morphemes | Ordered morpheme sequence with boundaries and grammatical labels |
| features | Structured feature map, e.g. number, case, person, tense, mood, possession |
| span | Start/end offsets in the original source |
| provider_id | Analyzer/provider identity |
| provider_version | Provider and lexicon version |
| cost | Optional provider score/weight; not automatically a probability |
| diagnostics | Unknown stem, unsupported form, normalization, or provider warning |
| raw_analysis | Original provider output for debugging and auditability |

An analysis result is a collection of zero or more records plus a status such as analyzed, ambiguous, unknown, or unsupported. The interface must not force one analysis to be selected. Provider-specific metadata may be retained in an extension field so normalization does not erase useful distinctions.

The normalized feature vocabulary must be versioned. A provider's tag such as N+Gen should map to a stable AZERLANG concept such as part_of_speech=noun and case=genitive, while preserving the raw tag.

## 5. Where morphology should interact with parsing

### Strategy 1 — Analyze before parsing

The lexer produces source tokens; the morphology provider returns a candidate-analysis set for eligible tokens. The parser consumes a token/analysis lattice.

- **Strength:** parser receives morphology early and can use case/person/tense features during grammar-rule matching.
- **Risk:** can multiply parse branches and may analyze identifiers that should remain opaque.
- **Constraint:** only explicitly eligible token classes or syntax regions should be sent to morphology.

### Strategy 2 — Query morphology during parsing

The parser requests analyses only when a grammar production needs morphological information.

- **Strength:** avoids unnecessary analysis and can keep ordinary identifiers untouched.
- **Risk:** parser and provider become more tightly coupled; caching, reproducibility, and parser complexity need attention.

### Strategy 3 — Morphological elaboration after parsing

The parser first constructs a conventional AST. A later pass enriches eligible nodes with morphological information.

- **Strength:** simple deterministic baseline and a clean conventional core.
- **Risk:** cannot use morphology to resolve syntax that was already ambiguous or rejected.

### Provisional recommendation

Use a staged design: lexical classification first; morphology analysis as an optional candidate source for explicitly morphology-aware grammar positions; parser/type constraints may filter candidates; a later elaboration pass records the selected interpretation. The parser must retain unresolved alternatives until a defined constraint resolves them. If no unique interpretation remains, report ambiguity rather than choosing the first provider result.

This preserves a conventional parser baseline while allowing controlled morphology-aware syntax experiments. It does not yet establish that morphology should be part of AZERLANG's default syntax.

## 6. Identifiers, keywords, and lexical namespaces

A programming language must not infer that every word-shaped Azerbaijani token is a natural-language inflected form.

Proposed safeguards for future syntax experiments:

1. Reserved keywords and built-in type names are recognized by the lexer before morphological analysis.
2. User-defined identifiers are opaque lexical symbols by default. Their spelling is not decomposed into Azerbaijani morphemes.
3. Quoted or escaped identifiers provide an unambiguous way to use words that collide with keywords or morphology-aware forms.
4. Morphological interpretation is enabled only in grammar positions explicitly designated by the language specification.
5. The original spelling and source span are preserved for diagnostics and formatting.
6. Case-folding or Unicode normalization must not silently change identifier identity. Any normalization policy must be specified and tested.

The exact surface syntax for these safeguards remains open.

## 7. Provider interface — conceptual contract

The initial interface should be deliberately small:

- analyze(surface, context) -> AnalysisResult
- generate(lemma, features, context) -> GenerationResult (optional capability)
- capabilities() -> ProviderCapabilities
- metadata() -> ProviderMetadata

context may specify the language variety, script, lexical namespace, and allowed analysis scope. It must not contain hidden semantic assumptions. A provider that does not support generation must declare that capability rather than returning fabricated forms.

The compiler owns caching, source-span mapping, parser constraints, and user-facing diagnostics. Providers own lexical/morphological analysis within their declared scope. Remote services must be optional and must never be required for a reproducible offline build.

## 8. Evaluation plan before implementation selection

The 30-item candidate set can support an initial smoke test only after its labels are reviewed. It is too small and insufficiently validated for a coverage or accuracy claim.

Required next experiments:

1. Obtain native-speaker and independent linguist review of the candidate analyses and context pairs.
2. Verify the MorAz source repository license and inspect its current interface, supported variety, build requirements, and reproducibility.
3. Run MorAz, if operational and legally usable, against the candidate set; record all outputs, including no-analysis and multiple-analysis cases.
4. Compare provider outputs with reviewed annotations; report exact denominators and distinguish coverage from accuracy.
5. Add negative controls: Azerbaijani-looking identifiers, reserved words, proper names, loanwords, malformed suffix sequences, and unknown stems.
6. Prototype parser behavior with deliberately ambiguous forms such as kitabın, qələmi, evin, and yaz; test whether grammar/type constraints resolve ambiguity without arbitrary ranking.
7. Measure branch growth, parse time, deterministic repeatability, and diagnostic quality on a larger, reviewed corpus.
8. Only then decide whether to adopt an external FST backend, build an AZERLANG-owned analyzer, or maintain multiple providers.

## 9. Current decision record

- **Provisional:** define an analyzer-neutral morphology provider boundary.
- **Not decided:** FST versus rule-based implementation; MorAz versus another provider; whether morphology-aware syntax belongs in the core language or an optional layer.
- **Not implemented:** provider API, analyzer, parser integration, or compiler.
- **Not validated:** candidate dataset labels, analyzer accuracy, parser ambiguity resolution, performance, or language usability.
- **Novelty:** an Azerbaijani morphology analyzer or Turkic morphology-aware programming language cannot be claimed as novel on the basis of this work; MorAz and Kip are relevant prior art.

## 10. References

1. Özenç, Berke, Razieh Ehsani, and Ercan Solak. 2018. “MorAz: an Open-source Morphological Analyzer for Azerbaijani Turkish.” Proceedings of EMNLP 2018: System Demonstrations, 25–29. https://aclanthology.org/D18-2005/
2. Hulden, Mans. 2011. “Foma: a finite-state compiler and library.” EACL 2009, 29–32. https://fomafst.github.io/
3. Foma morphological analysis tutorial. https://fomafst.github.io/morphtut.html
4. HFST Python/API documentation, including backend notes. https://github.com/hfst/hfst
5. Helsinki University research portal, MorAz publication record and paper license information. https://researchportal.helsinki.fi/en/publications/moraz-an-open-source-morphological-analyzer-for-azerbaijani-turki/
6. Kip project and paper, relevant prior art for Turkic morphology-aware programming-language design. https://github.com/kip-dili/kip
