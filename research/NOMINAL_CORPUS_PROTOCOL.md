# Azerbaijani Nominal Morphology Corpus Protocol

**Status:** Protocol draft; no corpus examples are accepted by this document alone.  
**Date:** 2026-12-21  
**Scope:** Standard written Azerbaijani nominal morphology for validating the ANC/AZERLANG prototype.

## 1. Purpose

Create a small, manually reviewed, source-traceable evaluation set for noun number, possessive marking, and case. The corpus is intended to test descriptive coverage and expose errors; it is not a complete Azerbaijani lexicon or a claim of comprehensive grammatical coverage.

The initial corpus must be kept separate from implementation fixtures. Rules must not be changed merely to make the implementation pass the corpus.

## 2. Evidence policy

Each accepted item must have:
- a stable item ID;
- lemma and observed surface form;
- a gloss or concise English explanation;
- a source identifier and exact page/section/example location;
- source type (grammar, dictionary, corpus, academic study, educational material);
- register/variety label where known;
- human-reviewed segmentation and feature labels;
- an uncertainty note when the source does not determine a unique analysis.

Evidence priority:
1. Contemporary descriptive grammars and peer-reviewed linguistic descriptions of Standard Azerbaijani.
2. Published Azerbaijani dictionaries and edited text corpora with traceable examples.
3. Academic papers that explicitly identify their variety, method, and data.
4. Teaching materials for supplementary examples only.
5. Unattributed web examples are discovery leads, never sole evidence for a rule.

Do not silently combine Standard Azerbaijani, South Azerbaijani, dialectal speech, historical forms, and informal online writing.

## 3. Initial annotation schema

One JSONL record per attested surface form and intended analysis:

```json
{
  "id": "AZNOM-0001",
  "lemma": "ev",
  "surface": "evlərimdə",
  "segmentation": ["ev", "-lər", "-im", "-də"],
  "features": {
    "pos": "NOUN",
    "number": "PL",
    "possessive": "1SG",
    "case": "LOC"
  },
  "gloss": "in my houses",
  "variety": "Standard Azerbaijani",
  "register": "neutral",
  "source_id": "SRC-001",
  "source_locator": "chapter/page/example",
  "attestation_type": "explicit_example",
  "analysis_status": "reviewed",
  "notes": ""
}
```

Allowed initial feature values:
- number: `SG`, `PL`
- possessive: `NONE`, `1SG`, `2SG`, `3SG`, `1PL`, `2PL`, `3PL`, `UNCERTAIN`
- case: `NOM`, `GEN`, `DAT`, `ACC`, `LOC`, `ABL`, `UNCERTAIN`

The corpus schema deliberately includes possessive values not yet implemented by the prototype. The evaluation data must describe the language, not be constrained by current code coverage.

For ambiguous surface forms, create one record per supported analysis and give them the same surface-form group ID in a future schema revision. Never delete a linguistically plausible analysis just because the prototype cannot represent it.

## 4. Sampling plan

Build the first manually reviewed set in controlled batches:

- 30 singular noun forms across the six cases;
- 30 plural noun forms across the six cases;
- 30 possessive forms, balanced across available persons and vowel-final/consonant-final stems;
- 20 mixed-vowel and loanword stems;
- 20 potentially ambiguous surface forms;
- 10 negative or out-of-scope examples (e.g. unsupported variety, malformed form, or non-nominal item).

These are target counts, not claims about current dataset size. Do not fill quotas with invented forms. If an adequately sourced example cannot be found, leave the slot empty and record the gap.

## 5. Separation of linguistic layers

Keep the following distinct:
- orthographic form;
- phonetic realization;
- morphological segmentation;
- morphosyntactic features;
- syntactic function;
- dialect/register metadata.

In particular, do not encode dialectal consonant alternations as standard spelling rules without independent Standard Azerbaijani evidence. Do not assume that a suffix selector alone establishes a complete inflection paradigm.

## 6. Quality control

Every accepted item requires:
1. a traceable source locator;
2. a checked lemma and exact surface spelling;
3. a reviewed segmentation;
4. reviewed feature labels;
5. an explicit variety/register label or `unknown`;
6. a note for homonymy or unresolved ambiguity.

A second review should be performed for all ambiguous forms and for any item used to justify a new implementation rule.

## 7. Evaluation design

Keep the data in three logical partitions:
- development: examples used while designing or debugging rules;
- validation: examples used to compare alternative rule analyses;
- held-out test: examples not used to change the implementation.

Do not report accuracy until the dataset has sufficient reviewed items and the scoring policy for ambiguous analyses is defined. Report exact-match and ambiguity-aware scores separately. Record false positives as well as false negatives.

## 8. Known prototype gaps

The current prototype's supported possessive inventory is limited to `NONE`, `1SG`, `2SG`, and `3SG`. Its nominal case inventory is six cases. It does not yet provide a complete lexicon, comprehensive noun-class exceptions, or full standard/dialect phonological modelling. These gaps must remain visible in reports.

## 9. Source register (initial candidates)

- `SRC-001`: George L. Campbell and Gareth King, *Compendium of the World's Languages*, 3rd ed. (Routledge, 2013), Azerbaijani entry. The available preview describes the plural marker `lar/lər`, gives `evlər`, and lists noun case and possessive forms. Use as a secondary reference; verify bibliographic/page details against an accessible edition before quoting exact paradigms.
- `SRC-002`: *A Brief Introduction to the Azerbaijani Language*, Peace Corps/Azerbaijan. The available PDF includes possessive paradigms and example forms. Treat as pedagogical support, not the sole authority for a grammatical generalization.
- `SRC-003`: Jala Garibova and Sabina Aliyeva, *A Grammar of Contemporary Azerbaijani*. Search results expose discussion of noun number and six cases, but the full edition and exact page references must be checked before corpus annotation.
- `SRC-004`: Universal Dependencies, Azerbaijani language documentation and Azerbaijani-TueCL treebank. Useful for corpus/annotation conventions and a seven-case inventory that includes COM/INS; this differs from the six-case inventory used by the current prototype and requires investigation rather than silent normalization.
- `SRC-005`: George L. Campbell and Gareth King, *Compendium of the World's Languages*, 3rd ed. (Routledge, 2013), Azerbaijani entry, for the current documented plural baseline. This duplicates SRC-001's bibliographic work and should be consolidated after source verification.

## 10. Immediate next actions

1. Verify full bibliographic metadata and page locators for SRC-001 through SRC-004.
2. Resolve the six-versus-seven case inventory discrepancy, especially the status and treatment of comitative/instrumental.
3. Obtain a legally usable source of attested Azerbaijani noun forms.
4. Add only source-located items to a versioned JSONL corpus.
5. Generate implementation tests from the reviewed corpus without treating generated tests as independent linguistic evidence.
