# AZERLANG Morphological Analyser: Gap Analysis

**Date:** 2026-12-21  
**Status:** Read-only engineering review; no runtime changes.

## Current behaviour

The analyser has a six-case inventory and supports `NONE`, `1SG`, `2SG`, and `3SG` possessive labels. Its plural candidate generator currently builds only the three possessive candidates `1SG`, `2SG`, and `3SG`. It supports some plural noun + possessive + case combinations, but not the full person/number paradigm.

## Verified gap

The grammar references document 1PL and 2PL possessive endings, and examples in teaching materials show case marking after possessive marking. The implementation therefore lacks support for at least these combinations:

| Example | Intended analysis | Current expected status |
|---|---|---|
| `evlərimizdə` | PL + 1PL + LOC | unsupported |
| `kitablarımızın` | PL + 1PL + GEN | unsupported |
| `kitablarınızda` | PL + 2PL + LOC | unsupported |
| `universitetlərimizdən` | PL + 1PL + ABL | unsupported |

These are candidate regression cases; retain their corpus review status until exact source locators and segmentation are verified.

## Feature-model issue

A single `possessive` label is not enough to encode all third-person cases safely. Distinguish:
- `possessed_number`: number of the possessed noun;
- `possessor_number`: number of the possessor;
- `possessive_person`: 1, 2, or 3;
- `possessive_exponent`: actual suffix sequence.

This avoids collapsing `onların evi` and `onların evləri`, or confusing them with `onun evləri`.

## Recommended implementation sequence

1. Add a versioned feature schema without removing legacy `number` / `possessive` fields.
2. Add tests for the 1PL/2PL plural-possessive-case examples, including negative near-matches.
3. Implement 1PL and 2PL suffix candidates in the plural branch.
4. Add 3PL possessor analysis only after explicit context-sensitive examples and ambiguity policy are agreed.
5. Keep third-person linking `n` as a boundary rule conditioned on the relevant possessive construction and case allomorph, not a global string rewrite.
6. Run the full test suite and record the observed count; do not infer success from targeted tests alone.

## Non-goals of this review

- No claim that the current analyser is a complete Azerbaijani morphological analyser.
- No automatic normalization of source transcription.
- No addition of COM/INS to the six-case core.
- No runtime code or test modifications in this commit.
