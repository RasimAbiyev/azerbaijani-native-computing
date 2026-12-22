# Azerbaijani Morphology Gap Study — AZERLANG vs Kip

**Project:** Azerbaijani Native Computing (ANC)  
**Component:** AZERLANG  
**Date:** 2026-12-22  
**Status:** Preliminary comparative linguistic study; no novelty claim  
**Scope:** Standard Azerbaijani (Azerbaijan) compared with the Turkish-oriented Kip design

## 1. Research question

Does standard Azerbaijani morphology provide a programming-language mechanism that is materially different from Kip's Turkish morphology-aware syntax, rather than merely different suffix spellings?

This note records candidate contrasts from published grammar descriptions and Kip's public documentation/paper. It is not a complete contrastive grammar and has not been reviewed by a professional Azerbaijani linguist.

## 2. Evidence consulted

- *A Grammar of Contemporary Azerbaijani* (Jala Garibova and Sabina Aliyeva, 2024), publicly surfaced text with an appendix describing nominal inflectional suffixes: https://www.academia.edu/129901902/JALA_GARIBOVA_and_SABINA_ALIYEVA_2024_A_GRAMMAR_OF_CONTEMPORARY_AZERBAIJANI
- *Azerbaijani*, descriptive grammar preview, nominal case endings and possessive/predicative suffixes: https://api.pageplace.de/preview/DT0400.9781136258466_A23817185/preview-9781136258466_A23817185.pdf
- Peace Corps, *Intro to the Azerbaijan Language*, possessive suffixes and genitive/possessive constructions: https://files.peacecorps.gov/multimedia/audio/languagelessons/republicofazerbaijan/AZ_Azerbaijan_Language_Lessons.pdf
- Kip public repository and feature description: https://github.com/kip-dili/kip
- Kip tutorial: https://github.com/kip-dili/kip/wiki/Tutorial
- Korkut, Keles, Akdemir (2026), *Morphosyntactic Programming: Case, Mood, and Type-Directed Disambiguation for Turkish-Like Syntax*: https://joomy.korkutblech.com/papers/kip.pdf
- *Natural Language Processing Across Turkic Languages: Methods and Applications* (2026), nominal suffix ordering and comparative Turkic morphology: https://turkic-nlp.github.io/textbook/chapters/02-computational-phenotype.html and https://turkic-nlp.github.io/textbook/hakimov-2026-nlp-across-turkic-languages.pdf

## 3. Candidate contrast inventory

| Azerbaijani feature | Standard Azerbaijani evidence | Kip counterpart | Preliminary result |
|---|---|---|---|
| Genitive | -(n)ın/-(n)in/-(n)un/-(n)ün, with vowel-conditioned variants | Turkish genitive forms -ın/-in/-un/-ün and buffer/possessive-conditioned forms | Same grammatical category and closely related allomorphy; not a novelty basis |
| Dative | -(y)a/-(y)ə | Turkish dative -a/-e, with buffer y where required | Surface differences only; not a novelty basis |
| Accusative | -(n)ı/-(n)i/-(n)u/-(n)ü; special surface behavior is described for forms such as suyu/nəyi | Turkish accusative -ı/-i/-u/-ü and buffer consonants | Close functional counterpart; individual lexical alternations require a controlled comparison |
| Locative | -da/-də | Turkish -da/-de/-ta/-te | Related case marking; allomorph inventory differs but semantic function is not new |
| Ablative | -dan/-dən | Turkish -dan/-den/-tan/-ten | Related case marking; voicing/allomorph differences alone are not a language-design contribution |
| Possessive suffixes | Person/number paradigms; e.g. kitabım, kitabın, kitabı, kitabımız | Kip includes possessive morphology in its case/morphology model | Direct overlap at the grammatical level |
| Number–possessive–case ordering | Possessive marking can be followed by case marking, e.g. məktəbində, mənzilinizin | Turkic nominal morphology generally uses number–possessive–case; Kip's analyzer handles Turkish forms | Shared Turkic pattern; not a novelty basis |
| Conditional morphology | Azerbaijani verbal conditional forms require a separate detailed inventory and construction analysis | Kip uses Turkish -sa/-se for pattern-matching conditions | Potential area for deeper study, but no distinction established |
| Converbs / sequential clauses | Azerbaijani converb inventory and syntax need a dedicated source-based study | Kip uses Turkish -ip/-ıp/-up/-üp in effect sequencing | High-level construction overlap likely; no claim until detailed comparison |
| Stem alternations and buffer consonants | Azerbaijani has language-specific orthographic/phonological alternations and exceptional forms | Turkish has its own stem alternations, buffer consonants and harmony patterns; Kip uses TRmorph | Candidate implementation differences, not yet semantic differentiation |

## 4. What the evidence currently rules out

The following are not credible novelty claims by themselves:

1. Using Azerbaijani case suffixes to identify argument roles.
2. Permitting argument order variation based on case marking.
3. Using possessive suffixes or case suffixes as type/role annotations.
4. Preserving multiple morphological analyses and resolving them later with type constraints.
5. Using vowel harmony or suffix allomorphy in a programming language.
6. Using a converb-like form to sequence effectful operations.
7. Implementing a finite-state morphological analyzer for Azerbaijani.

Kip already documents case-based argument matching, flexible argument order, morphological ambiguity resolved during type checking, conditional morphology, and converb-based effect sequencing. Azerbaijani grammar sources document closely related case, possessive, and suffix-order systems. The mere fact that Azerbaijani spellings differ from Turkish spellings is insufficient.

## 5. Possible research gaps — hypotheses only

These are investigation targets, not established contributions:

### H1. Azerbaijani-specific analyzer coverage and orthographic behavior

Construct a validated Azerbaijani test suite covering:
- vowel harmony and suffix allomorphy;
- buffer consonants;
- possessive + case suffix chains;
- lexical exceptions and stem alternations;
- loanwords, proper names, and productive derivation;
- ambiguous surface forms;
- standard orthography and normalization.

Compare MorAz, any other available Azerbaijani analyzer, and a documented baseline. Measure coverage, ambiguity, false analyses, and diagnostic quality. Do not conflate analyzer accuracy with programming-language novelty.

### H2. Azerbaijani verbal morphology and effect semantics

Create a linguist-reviewed inventory of Azerbaijani infinitives, converbs, participles, conditional forms, person/number agreement, and auxiliary constructions. Compare the actual constructional semantics with Kip's infinitive/imperative/converb discipline. A suffix-shape difference is not enough; a candidate must express a distinct semantic distinction and lower to a precise core effect rule.

### H3. Compiler diagnostics for ambiguous morphology

Evaluate whether Azerbaijani forms produce ambiguity patterns not adequately represented by Kip/TRmorph. For each case, record all valid analyses, contextual constraints, expected disambiguation, and user-facing diagnostic. The result must be compared against Kip's defer-then-prune approach rather than presented as a new ambiguity-resolution concept.

## 6. Required evidence before selecting a morphology feature

For every candidate feature, require:
1. A cited Azerbaijani grammar source and exact page/section.
2. At least two independent linguistic reviews or one authoritative grammar plus a qualified reviewer.
3. A minimal contrast set with positive, negative, and ambiguous examples.
4. A direct comparison against Kip's corresponding construction and analyzer behavior.
5. A formal grammar rule and typed core-AST elaboration.
6. A reproducible test corpus and baseline.
7. A measurable outcome such as fewer explicit markers, better readability in a controlled user study, better diagnostics, or demonstrably improved coverage.

If a candidate cannot pass these criteria, retain the conventional AZERLANG form.

## 7. Current decision

**No Azerbaijani-specific morphology feature is approved for AZERLANG syntax at this time.**

The conventional grammar remains the language baseline. Morphology remains an optional research subsystem behind the provider-neutral interface. No new grammar productions, type rules, or lexer behavior should be introduced from this preliminary comparison.

The strongest immediate research task is to build a small, source-cited Azerbaijani morphology contrast corpus and compare it against Kip's documented Turkish constructions and available analyzer behavior. Only after that comparison should AZERLANG decide whether morphology belongs in the language's semantics at all.

## 8. Limitations

- This is a preliminary desk study, not a systematic linguistic review.
- The 2024 grammar text was consulted through a publicly surfaced preview; page-level bibliographic verification remains necessary before formal publication.
- Kip's paper and public documentation describe different repository snapshots; source and paper claims must be version-attributed.
- No MorAz or Kip executable was run for this note.
- No Azerbaijani native-speaker or linguist validation was conducted.
- No language-level novelty or superiority claim is established.


## 9. MorAz evidence update and initial corpus

The MorAz paper provides more concrete evidence than a generic statement that Azerbaijani is agglutinative:

- It models nominal and verbal inflection, nominal predicates, and derivation as separate FST components.
- Its two-level design separates morphotactics from phonological realization.
- Its abstract archiphonemes encode front/back and rounding harmony, consonant alternations, and an ablative allomorph.
- It explicitly models epenthetic y, n, ş, and s in morphological context.
- It reports 23.92% unanalyzed tokens in a 10,890-distinct-word BBC Azerbaijani test set after excluding capitalized tokens and punctuation; analyzed words had an average of 1.96 analyses.
- Its paper describes a manually curated lexicon and notes that coverage/configuration remained ongoing.

These results matter for AZERLANG in two ways. First, an Azerbaijani morphological analyzer already exists, so building an FST analyzer is not itself novel. Second, a compiler cannot treat analyzer output as complete or unambiguous: the published evaluation reports both unknown words and multiple readings. See Özenc et al. (2018), especially Sections 3–5: https://aclanthology.org/D18-2005/

A source-cited seed dataset has now been added at:
`benchmarks/azerlang/morphology_gap_seed_v0.1.json`

It contains 20 manually annotated forms/constructions covering plural, possessive, case, suffix chains, derivation, special forms such as `suyu` and `nəyi`, genitive-possessive phrases, and a nominal predicate example. It is explicitly labelled a research seed, not a gold standard. No analyzer was run to generate these annotations. Several cases are deliberately marked as requiring contextual or analyzer validation.

### Updated immediate experiment

1. Verify every seed annotation against the cited source and exact page/section.
2. Obtain a reproducible local MorAz checkout and inspect its license/dependencies before using it.
3. Run the 20 forms through MorAz locally, recording all outputs, version/commit, and environment; do not use an unpinned remote service as a benchmark dependency.
4. Have a qualified Azerbaijani reviewer check the segmentation and grammatical labels.
5. Add contrastive ambiguous contexts only after the single-word analyses are validated.
6. Compare MorAz output with the normalized AZERLANG feature schema; report unsupported tags rather than coercing them.

The seed corpus is a starting artifact, not evidence of analyzer accuracy or a novel AZERLANG feature.


## 10. MorAz repository source audit (static; no analyzer execution)

Repository inspected: https://github.com/berkeozenc/MorAz  
Default branch: `master`; last pushed 2018-04-24 (repository metadata checked during this audit). The repository currently exposes 15 source/build files in its root. `README.md` contains only a heading, and no LICENSE file is present in the inspected repository tree. The repository metadata also reports no declared license. Therefore, source reuse or redistribution must not be assumed permissible; obtain an explicit license clarification before copying code.

### Build pipeline

The Makefile invokes the HFST command-line toolchain:

- `hfst-lexc` compiles `words.lexc`, `ninfl.lexc`, `vinfl.lexc`, `nounPred.lexc`, `num.lexc`, and `deriv.lexc`.
- `hfst-twolc` compiles phonological rules.
- `hfst-compose-intersect` composes the lexical and phonological transducers.
- `hfst-invert` creates the analysis direction from the generation transducer.
- `hfst-fst2fst` exports optimized-lookup files.

The source repository is a morphology/FST build, not the Django REST wrapper described in the paper. The repository snapshot does not include the web application or a ready-to-run Python API. A local run therefore requires an HFST installation and a compatible command-line environment. No build was run as part of this audit.

### Static observations relevant to the seed corpus

The lexicon `words.lexc` contains entries for `su`, `xəstə`, `kitab`, `ev`, `küçə`, `qapı`, `dost`, and `yük`. A direct search of this lexicon did not find a standalone `nə` entry. This is a lexicon observation only; it does not prove that every possible route through the complete transducer fails for that form.

In `ninfl.lexc`, the general dative path contains optional `y` before the vowel-harmony archiphoneme, while the general accusative and genitive paths use optional `n`. The special examples `suyu` and `suyun` therefore need explicit analyzer testing: the inspected generic paths do not visibly encode the expected buffer-`y` alternation for the lemma `su`. Do not label these as confirmed MorAz failures until the compiled transducer is run.

The same file models plural, possessive, case, instrumental, nominal predicate, and family-name morphology. `vinfl.lexc` contains extensive verbal inflection paths, including causative/passive classes, tense, person, polarity, ability, and converb/derivational transitions. The presence of these rules is not a quality or coverage evaluation.

### H1 experiment readiness decision

The source audit establishes that MorAz is technically reproducible in principle through HFST, but it does not yet establish that it can be built in the current Windows/WSL environment. Before running the seed corpus:

1. Confirm HFST availability and version in the intended WSL environment.
2. Clone the upstream repository without modifying it.
3. Check whether the Makefile completes and record the first failure if not.
4. If compilation succeeds, run a pinned batch of lexical-generation and surface-analysis queries for the seed forms.
5. Preserve all alternative analyses and raw output; do not normalize away distinctions.
6. Keep `suyu`, `suyun`, and `nəyi` in the targeted edge-case subset.

This audit is static. No MorAz output, build success, or runtime behavior is claimed.
