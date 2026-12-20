# AZERLANG Design Options: Conventional, Morphology-Aware, and Hybrid

**Project:** Azerbaijani Native Computing (ANC)  
**Component:** AZERLANG  
**Document status:** Research analysis / proposed evaluation; not a final language specification  
**Date:** 2026-12-20  
**Phase:** Phase 1 — Prior Art, Literature Review & Novelty Assessment

## 1. Purpose

This document compares three candidate language-design directions for AZERLANG. It is intended to support an evidence-based design decision after the initial prior-art investigation. It does not claim that any option is novel, implemented, or experimentally validated.

The options are:

- **A — Conventional Azerbaijani-syntax language:** Azerbaijani keywords and readable syntax, with conventional programming-language semantics. Morphology is handled only where needed for lexical recognition and identifiers.
- **B — Morphology-aware language:** Azerbaijani inflectional morphology participates directly in syntax, argument-role interpretation, typing, or elaboration.
- **C — Hybrid language:** a conventional, explicit core language is the semantic foundation; a constrained set of optional morphology-aware forms may be supported and lowered to the same core representation.

## 2. Prior-art constraints

### 2.1 Kip

Kip is an experimental Turkish-syntax programming language in which grammatical case and mood participate in the type system. It uses case suffixes to associate arguments with parameters, permits flexible argument order when cases distinguish roles, preserves morphological alternatives through parsing, and uses type-directed constraint solving to resolve ambiguity. Its calculus is mechanized in Rocq, with stated results including progress, preservation, and elaboration correctness.

This is direct prior art against any broad claim that AZERLANG is the first language to integrate Turkic morphology, grammatical case, or type-directed morphological disambiguation into programming-language design.

Sources:
- https://kip-dili.github.io/
- https://github.com/kip-dili/kip
- https://joomy.korkutblech.com/papers/kip.pdf
- https://conf.researchr.org/details/splash-issta-2026/hatra-2026-papers/3/Morphosyntactic-Programming-Case-Mood-and-Type-Directed-Disambiguation-for-Turkish

### 2.2 MorAz

MorAz is a published open-source morphological analyzer for Azerbaijani Turkish. The EMNLP 2018 system uses a two-level morphology approach with Helsinki finite-state transducer technology and exposes analysis through a web interface and REST service.

MorAz establishes relevant Azerbaijani morphological-analysis prior art. Its existence does not establish that it is currently maintained, license-compatible with AZERLANG, complete for all target varieties, or suitable for compiler use. Those properties require separate verification.

Source:
- https://aclanthology.org/D18-2005/
- DOI: https://doi.org/10.18653/v1/D18-2005

### 2.3 Consequence for novelty

Neither “Azerbaijani syntax” alone nor “morphology-aware programming” alone is a defensible novelty claim. Any future contribution must be stated more narrowly and supported by a comparison against Kip, MorAz, Azerbaijani language resources, and other programming-language prior art.

A possible research question is whether Azerbaijani-specific morphological analysis and ambiguity handling can be integrated into a practical, statically typed language with measurable benefits and clearly specified semantics. This is a question to investigate, not an established contribution.

## 3. Candidate architectures

### A — Conventional Azerbaijani-syntax language

**Definition:** Azerbaijani keywords and surface syntax are used, but program structure and semantics follow conventional language-design practice. Grammatical suffixes do not determine parameter binding or types.

**Potential strengths**
- Smallest conceptual and implementation scope.
- Straightforward lexer, parser, AST, type checker, and diagnostics.
- Easier onboarding for programmers familiar with conventional languages.
- Easier to test independently of a full morphological analyzer.
- Provides a reliable baseline against which morphology-aware features can be measured.

**Risks and limitations**
- Linguistic depth may be limited to translated keywords and syntax.
- Does not explore the stronger research question raised by Azerbaijani morphology.
- Could be perceived as a localized syntax or transpiler unless the language has a clearly specified independent semantics and useful tooling.

**Research requirements**
- Define syntax and semantics independently of any existing implementation.
- Compare against AzLang, Azedev AzLang, WorldLang, and other natural-language programming systems.
- Specify how Azerbaijani characters, identifiers, keywords, strings, and diagnostics are handled.

### B — Morphology-aware language

**Definition:** Azerbaijani morphology participates directly in the language design. For example, case-marked forms may encode argument roles, while morphological alternatives may be retained and resolved by semantic or type constraints.

**Potential strengths**
- Strongest direct engagement with Azerbaijani linguistic structure.
- Creates testable questions about morphology, parsing, type systems, and ambiguity.
- May support natural word-order variation where morphology identifies semantic roles.
- Offers a more substantial research direction than translated keywords alone.

**Risks and limitations**
- Kip already explores closely related ideas for Turkish; the conceptual contribution cannot be claimed as new without a precise Azerbaijani-specific distinction.
- Morphological ambiguity can multiply parse candidates and complicate diagnostics.
- The analyzer must correctly handle suffix allomorphy, vowel harmony, buffer consonants, possessive forms, derivation, and relevant orthographic variation.
- Type-directed disambiguation can make errors harder to explain and compiler implementation more complex.
- A full morphology-aware design risks making the language difficult to learn or use.

**Research requirements**
- Establish an Azerbaijani morphological feature inventory suitable for programming-language use.
- Verify analyzer coverage and licensing, including whether MorAz can be reused or needs adaptation.
- Define formal rules connecting morphological features to syntax and types.
- Construct ambiguous and unambiguous minimal pairs.
- Specify error behavior when morphology and type constraints do not yield a unique interpretation.
- Compare the resulting semantics against Kip rather than treating Turkish and Azerbaijani as interchangeable.

### C — Hybrid language

**Definition:** AZERLANG has one conventional, explicit semantic core. A restricted set of optional morphology-aware surface forms may be introduced for selected constructs, such as function arguments. Both forms must lower to the same typed AST or intermediate representation.

**Potential strengths**
- Preserves a predictable baseline while allowing morphology-aware research.
- Supports controlled experiments comparing explicit syntax with morphology-aware syntax.
- Allows morphology support to be introduced incrementally.
- Makes it possible to disable or omit the experimental syntax without changing core semantics.
- Can separate language usability questions from morphological-analysis questions.

**Risks and limitations**
- “Hybrid” can become an incoherent mixture unless the boundary is specified precisely.
- Two surface forms can increase documentation, parser, and testing costs.
- If the morphology-aware form merely duplicates Kip, the hybrid wrapper itself is not a novelty contribution.
- The design must avoid two different meanings for the same AST construct.

**Research requirements**
- Define a minimal conventional core grammar.
- Select exactly one candidate morphology-aware feature for a prototype study.
- Define a single lowering rule from both surface forms to the same core representation.
- Measure ambiguity rate, parse success, diagnostics quality, code length/readability, and implementation cost.
- Compare the morphology-aware form against an explicit baseline using the same programs and semantics.

## 4. Comparative evaluation

Scores below are provisional engineering judgments, not measured experimental results. Scale: 1 = weak/unfavorable, 5 = strong/favorable. For implementation risk and complexity, a higher score means lower risk/easier implementation.

| Criterion | Weight | A: Conventional | B: Morphology-aware | C: Hybrid |
|---|---:|---:|---:|---:|
| Research potential after prior-art constraints | 25% | 2 | 4 | 4 |
| Implementation feasibility | 20% | 5 | 2 | 3 |
| Testability and measurable comparison | 20% | 5 | 3 | 5 |
| Language usability and predictability | 15% | 4 | 2 | 4 |
| Incremental development and fallback | 20% | 5 | 2 | 4 |
| **Weighted score (provisional)** | **100%** | **4.10/5** | **2.75/5** | **4.00/5** |

### Interpretation

- **A** is the safest engineering baseline and should remain available as the fallback.
- **B** has the highest theoretical research intensity but also the highest implementation and usability risk. It should not be selected without a formal semantics proposal and a demonstrated Azerbaijani morphology resource.
- **C** is a promising experimental strategy because it can preserve a conventional core and test one morphology-aware feature in a controlled way. Its score is close to A, not decisively higher; the recommendation depends on whether the selected feature produces measurable value.

The scores should be revised after a small morphology inventory, analyzer feasibility check, and concrete syntax prototypes. They must not be presented as empirical evidence.

## 5. Provisional recommendation

**Recommendation for the next research stage: investigate C as an experimental architecture, while retaining A as the baseline. Do not yet freeze the final AZERLANG design.**

The recommended research sequence is:

1. Specify a small conventional core grammar and typed AST.
2. Select one candidate morphology-aware construct, initially function-argument role marking.
3. Define how Azerbaijani case forms map to parameter roles, including ambiguity and failure cases.
4. Determine whether MorAz or another analyzer can provide reliable analyses for the target forms.
5. Implement a parser/elaboration prototype only after the mapping rules are explicit.
6. Compare both surface forms against identical typed ASTs and program behavior.
7. Decide whether the morphology-aware feature provides measurable usability, expressiveness, or semantic benefits.

This recommendation is a research direction, not a final architecture decision and not a novelty claim.

## 6. Research questions to resolve

- **RQ1 — Morphological coverage:** Which Azerbaijani nominal and verbal inflections are relevant to a programming-language surface syntax?
- **RQ2 — Role mapping:** Can selected Azerbaijani case markers encode argument roles without unacceptable ambiguity?
- **RQ3 — Ambiguity:** Which forms have multiple plausible morphological analyses, and what constraints can safely resolve them?
- **RQ4 — Architecture:** Should morphological analysis occur before parsing, during parsing, or during elaboration? What are the trade-offs?
- **RQ5 — Semantics:** Can both conventional and morphology-aware syntax lower to one unambiguous typed core?
- **RQ6 — Evaluation:** What measurable improvement would justify the added complexity?
- **RQ7 — Resource feasibility:** Is MorAz technically and legally suitable as a dependency, or is an adapter/new analyzer required?

## 7. Decision gates

Do not approve a morphology-aware feature for implementation until all gates below are met:

- [ ] Target morphology subset is documented with reliable linguistic sources.
- [ ] MorAz license, source availability, maintenance state, and coverage are checked.
- [ ] At least 20 carefully designed minimal test cases cover regular, irregular, ambiguous, and invalid forms.
- [ ] A deterministic mapping from morphology to semantic roles is specified.
- [ ] Ambiguity and unresolved-analysis behavior are specified.
- [ ] The same examples have an explicit-syntax baseline.
- [ ] The candidate feature can lower to the same typed core representation.
- [ ] Evaluation metrics and acceptance thresholds are defined.
- [ ] Prior-art comparison with Kip is updated and precise.

## 8. Current status

- [x] Three candidate design directions defined.
- [x] Initial comparison and provisional scoring documented.
- [x] Kip identified as direct conceptual prior art.
- [x] MorAz identified as Azerbaijani morphological-analysis prior art.
- [ ] Azerbaijani morphology subset documented in sufficient detail.
- [ ] MorAz code, license, and coverage verified.
- [ ] Concrete syntax prototypes compared.
- [ ] Final AZERLANG design decision approved.
- [ ] Compiler implementation started.

**Status:** Research analysis produced; final design decision pending.
