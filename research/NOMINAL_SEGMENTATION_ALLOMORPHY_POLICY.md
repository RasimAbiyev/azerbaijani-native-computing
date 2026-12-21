# Nominal Segmentation and Allomorphy Policy

**Status:** research policy draft  
**Version:** 0.1-draft  
**Date:** 2026-12-21  
**Scope:** nominal and pronominal examples in the seed corpus; this policy does not define the complete phonology of Azerbaijani.

## 1. Purpose

The corpus stores three different things that must not be conflated:
1. **Surface form** — the attested spelling exactly as represented by the cited source, unless a separately documented normalization is applied.
2. **Segmentation** — the proposed sequence of lexical stem and morphological exponents.
3. **Morphophonological account** — the explanation of any alternation, linker, or allomorph at a morpheme boundary.

A segmentation is an analysis, not a claim that concatenating the strings in the segmentation list must reproduce the surface form character-for-character.

## 2. Annotation principles

- Preserve the source's original spelling/transcription in the source record or a clearly identified source-form field. Do not silently normalize Iranian Azerbaijani transcription into Standard Azerbaijani.
- Use hyphens in human-readable source locators only when the source itself uses them; the JSON segmentation array stores morpheme units without requiring literal surface concatenation.
- Record an observed linker consonant as its own segment only when the analysis and source support that boundary. Do not infer a linker from spelling alone.
- Distinguish a suffix's abstract morphological identity from its surface allomorph. For example, -DA is a case exponent whose surface realization may be -də or -da.
- Distinguish stem alternation from suffix allomorphy. An alternation such as q ~ ğ is a stem alternation; -lar ~ -lər is suffix allomorphy.
- If the source does not establish a boundary or alternation, mark the analysis as provisional in notes; do not create a deterministic compiler rule from that record.

## 3. Boundary phenomena represented in the current seed

| Surface | Proposed segmentation | Observation | Corpus treatment |
|---|---|---|---|
| evinizə | ev + -iniz + -ə | 2PL possessive followed by dative | Candidate; source example |
| evinizdə | ev + -iniz + -də | 2PL possessive followed by locative | Candidate; source example |
| evinizdən | ev + -iniz + -dən | 2PL possessive followed by ablative | Candidate; source example |
| məktəbində | məktəb + -i + -n + -də | 3SG possessive plus linking n before locative | Candidate; verify source context |
| evlərimizdə | ev + -lər + -imiz + -də | plural → 1PL possessive → locative | Candidate; source metadata remains provisional |
| kitablarınızda | kitab + -lar + -ınız + -da | plural → 2PL possessive → locative | Candidate; source metadata remains provisional |
| uşaqlarıma | uşaq + -lar + -ım + -a | plural → 1SG possessive → dative; source writes the stem before plural | Candidate; retain the source's segmentation and spelling |
| universitetlərimizdən | universitet + -lər + -imiz + -dən | plural → 1PL possessive → ablative | Candidate; source metadata remains provisional |
| kitablarımızın | kitab + -lar + -ımız + -ın | intended plural → 1PL possessive → genitive | Derived analogical record; not direct attestation |

## 4. Do not overgeneralize

### 4.1 Vowel harmony

The plural forms -lar/-lər, possessive forms such as -ımız/-imiz, and case forms such as -da/-də exhibit vowel-conditioned surface variation. This table is descriptive of examples, not a complete harmony engine specification. Loanword exceptions, lexicalized forms, and variation require separate evidence.

### 4.2 Third-person linking consonant

The seed includes məktəbində, analysed as məktəb + -i + -n + -də. This supports recording a linker in that construction. It does not license a global rule that inserts n after every possessive exponent or before every case suffix. Each case environment and vowel/consonant boundary needs evidence and regression tests.

### 4.3 Stem alternations

The current nominal seed does not provide sufficient in-scope evidence to define a general q → ğ or k → y rule. Keep such alternations in the separate morphology-rule research track. Do not use the presence of a stem-final consonant alone to predict alternation.

### 4.4 Surface identity and concatenation

A validator must not reject a record merely because joining the segmentation array differs from surface. That comparison would confuse abstract suffix labels, orthographic conventions, linking segments, and stem alternations. A future validator may perform a diagnostic-only comparison after a formalized realization layer exists; it must not silently rewrite the corpus.

## 5. Required review metadata in notes

For a disputed segmentation, notes should identify the exact source form and locator; the proposed boundary; whether the segmentation is copied from the source or independently analysed; and the specific unresolved question (e.g. linker status, suffix allomorph, stem alternation, or ambiguity).

Do not use a generic statement such as 'phonological change' when the type of change is not established.

## 6. Implementation gate

No runtime morphology rule may be added solely because a segmentation appears in this seed. Before implementation, require:
1. a verified in-scope source locator;
2. an explicit description of the boundary or alternation;
3. at least one positive regression test;
4. a negative test preventing overgeneralization;
5. an ambiguity test where the same surface form has multiple analyses.

The seed corpus remains candidate research data. Structural validation is not linguistic certification.
