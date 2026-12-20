# AZERLANG Morphology Candidate Set — Preliminary Reference Review

**Project:** Azerbaijani Native Computing (ANC)  
**Component:** AZERLANG  
**Phase:** Phase 1 — Prior Art, Literature Review & Novelty Assessment  
**Date:** 2026-12-20  
**Status:** Preliminary desk review; not expert-validated; not a gold standard

## 1. Purpose

This note records a preliminary review of the 30 candidate examples in `benchmarks/azerlang/morphology_candidate_cases.json`. The goal is to identify annotation risks before using the examples in compiler experiments or evaluating a morphological analyzer.

The review is based primarily on the Azerbaijani entry in Campbell and King (2013), pp. 153–156, and uses Ghaffarvand Mokari and Werner (2017) for phonological and vowel-harmony context. It is not a substitute for a dedicated modern grammar, native-speaker annotation, or independent linguistic review.

## 2. Reference-backed inventory

Campbell and King describe the following Azerbaijani nominal case forms:

- Genitive: `-ın⁴` and `-nın⁴` (four-way vowel variants).
- Dative: `-(y)a²`.
- Accusative: `-(n)ı⁴`.
- Locative: `-da²`.
- Ablative: `-dan²`.
- Plural: `-lar/-lər`.
- Possessive suffixes include first-person singular `-m/-ım⁴`, second-person singular `-n/-ın⁴`, and third-person singular `-ı/-sı⁴`; possessive marking precedes case marking.

The same reference describes present, future, definite past, perfect, negation, and several non-finite forms. Its examples include `alıram`, `alırsan`, `alır`, `alacağam`, `aldım`, and `almadım`.

The Cambridge IPA description reports front/back vowel harmony and limited rounding harmony, while explicitly noting loanword exceptions. Its phonetic illustration is based on Tabriz/South Azerbaijani; it should not be silently treated as a full description of the North Azerbaijani standard.

Sources:
- Campbell, George L. & Gareth King (2013), *Compendium of the World's Languages*, 3rd ed., Azerbaijani entry, pp. 153–156: https://api.pageplace.de/preview/DT0400.9781136258466_A23817185/preview-9781136258466_A23817185.pdf#page=189
- Ghaffarvand Mokari, Payam & Werner, Stefan (2017), “Azerbaijani,” *Journal of the International Phonetic Association*: https://www.cambridge.org/core/journals/journal-of-the-international-phonetic-association/article/azerbaijani/EC9EF0910D4B8B6C24937E5C49F59A82

## 3. Dataset corrections made

The candidate JSON was updated to version 0.1.2.

### AZM-002 — `kitabın`

Changed from `unambiguous_candidate` to `ambiguous_candidate`.

Reason: the form can potentially represent genitive marking (“of the book”) or second-person singular possessive (“your book”). The reference lists overlapping four-way forms for genitive and second-person singular possession. The exact distribution and interpretation must be checked in context.

### AZM-027 — `qapıya`

The segmentation was changed from `qapı + -y + -a` to `qapı + -(y)a`.

Reason: the cited reference describes the dative as a single suffix with a glide variant. The glide should not automatically be treated as an independent grammatical morpheme. A lower-level morphophonological representation may still record the surface glide separately, but that is a different annotation layer.

### AZM-015 — `evinin`

Retained as `ambiguous_candidate` with two working analyses:
- `ev-in-in`: second-person singular possessive + genitive (“of your house”).
- `ev-i-nin`: third-person singular possessive + genitive (“of his/her house”).

The candidate set now includes contrasting possessor contexts using `sənin` and `onun`. These analyses still require native-speaker and grammar review.

### AZM-023 — `gələcək`

Retained as `context_sensitive_candidate`.

A future finite third-person singular reading is possible, but `-acaq/-əcək` also occurs in future verbal-noun/participle formations. Clause context is required.

### AZM-004 and AZM-028

Both `qələmi` and `kitabı` remain potential accusative vs third-person singular possessive forms. These are useful ambiguity candidates but are not yet validated as minimal pairs in actual usage contexts.

## 4. Contextual disambiguation examples added

Version 0.1.2 adds alternative analyses and sentence contexts for seven forms: `kitabın`, `qələmi`, `evinin`, `gələcək`, `kitabı`, `evin`, and `yaz`. The examples contrast readings through syntactic context, possessor pronouns, or clause role. They are candidate judgments, not expert-validated gold data.

## 5. MorAz: what its published evaluation does and does not show

Özenç, Ehsani, and Solak (EMNLP 2018) evaluated MorAz on 10,890 distinct Azerbaijani words collected from BBC Azerbaijanca, after excluding tokens beginning with capital letters and removing punctuation. The paper reports that MorAz returned no analysis for 23.92% of those tokens; for tokens it did analyze, it returned an average of 1.96 analyses per word.

These are results for that paper's specific dataset and setup. They are not a universal coverage estimate for modern Azerbaijani, and they do not establish performance on AZERLANG identifiers, code-like strings, or the 30 candidate forms. We have not run MorAz against this dataset.

Source:
- Özenç, Berke; Ehsani, Razieh; Solak, Ercan (2018), “MorAz: an Open-source Morphological Analyzer for Azerbaijani Turkish,” EMNLP System Demonstrations, pp. 25–29: https://aclanthology.org/D18-2005/

## 6. Dataset composition and limitations

The current 30 candidate cases are grouped as follows:

| Group | Count |
|---|---:|
| Basic nominal cases | 6 |
| Plural + case | 6 |
| Possessive + case | 6 |
| Verb inflection | 6 |
| Harmony / allomorphy | 3 |
| Ambiguity candidates | 3 |
| **Total** | **30** |

This is a small, deliberately constructed candidate set. It is not representative of Azerbaijani morphology as a whole. It currently underrepresents:
- Loanword-specific harmony and consonant alternations.
- Unknown words and user-defined identifiers.
- Proper names.
- Dialectal variation and alternative scripts.
- Derivational morphology.
- Full verb paradigms, mood, voice, participles, and converbs.
- Negative and positive minimal pairs.
- Cases where a suffix sequence has multiple plausible segmentations.

## 7. Consequences for AZERLANG design

The candidate set reinforces several compiler-design requirements:

1. **Keep lexical identity separate from morphology.** An identifier that resembles an Azerbaijani word must not automatically be treated as a natural-language inflection.
2. **Preserve ambiguity rather than guessing.** If the same surface form supports multiple analyses, the compiler must use explicit syntax or semantic constraints, or report ambiguity.
3. **Separate grammatical morphemes from morphophonological material.** For example, `-(y)a` is a dative suffix with a glide variant; the surface glide is not necessarily an independent grammatical suffix.
4. **Treat analyzer output as hypotheses, not gold truth.** MorAz's reported multiple analyses and unknown-word rate make this especially important.
5. **Do not infer function-argument semantics directly from case labels.** A dative form may suggest a recipient/goal relation in natural language, but a programming-language mapping requires its own formal semantics and clear constraints.

## 8. Validation still required

Before this dataset is used for quantitative claims:

- [ ] Native-speaker review of every surface form and intended reading.
- [ ] Independent linguist review of morpheme segmentation and feature labels.
- [ ] Add full sentence contexts for ambiguous items.
- [ ] Distinguish lexical ambiguity from morphological ambiguity.
- [ ] Verify each item against a modern grammar of Standard North Azerbaijani.
- [ ] Run a reproducible analyzer and store its output separately from human annotations.
- [ ] Add negative and out-of-vocabulary cases.
- [ ] Define annotation agreement and evaluation metrics before reporting accuracy.

**Conclusion:** The candidate set has received a preliminary source-based desk review, explicit annotation corrections, and illustrative contextual disambiguation examples. It remains provisional. No validated benchmark, analyzer performance result, AZERLANG compiler implementation, or final language-design decision is claimed.
