# Azerbaijani Nominal Ambiguity Reference

**Status:** analytical reference draft; examples are schematic, not new corpus attestations.
**Version:** 0.1-draft
**Date:** 2026-12-21

## 1. Purpose

This document records plausible competing analyses for homographic nominal forms. It is not a gold annotation and does not assert that every reading is licensed in every dialect, register, or syntactic environment. A source example and its sentence context must be reviewed before any candidate is promoted into the seed corpus.

An ambiguity group represents competing analyses of one surface token in a context-free or insufficiently contextualized setting. Once syntactic context disambiguates a token, retain the relevant analysis and record the context rather than forcing all candidates into every sentence.

## 2. kitabları

Surface: kitabları; lemma: kitab.

| Candidate | Segmentation | Head number | Possessive person | Possessor number | Case | Schematic interpretation |
|---|---|---|---|---|---|---|
| KITA-1 | kitab + -lar + -ı | PL | 3 | SG | NOM | his/her books |
| KITA-2 | kitab + -lar + -ı | PL | NONE | UNKNOWN | ACC | the books (definite object) |
| KITA-3 | kitab + -ları | UNKNOWN | 3 | PL | NOM | their book(s), depending on construction and context |

KITA-1 and KITA-2 have the same segmental sequence but differ in whether final -ı is possessive or accusative. KITA-3 treats -ları as the third-person plural possessive exponent. Its head-number interpretation remains UNKNOWN unless grammar and context resolve it.

## 3. dəftərləri

Surface: dəftərləri; lemma: dəftər.

| Candidate | Segmentation | Head number | Possessive person | Possessor number | Case | Schematic interpretation |
|---|---|---|---|---|---|---|
| DƏFT-1 | dəftər + -lər + -i | PL | 3 | SG | NOM | his/her notebooks |
| DƏFT-2 | dəftər + -lər + -i | PL | NONE | UNKNOWN | ACC | the notebooks (definite object) |
| DƏFT-3 | dəftər + -ləri | UNKNOWN | 3 | PL | NOM | their notebook(s), depending on construction and context |

The current seed record AZNOM-0020 uses a 3PL possessive label and split segmentation, but its notes flag that the plural alternative needs separate review. Do not treat that record as resolving the ambiguity.

## 4. evləri

Surface: evləri; lemma: ev.

| Candidate | Segmentation | Head number | Possessive person | Possessor number | Case | Schematic interpretation |
|---|---|---|---|---|---|---|
| EV-1 | ev + -lər + -i | PL | 3 | SG | NOM | his/her houses |
| EV-2 | ev + -lər + -i | PL | NONE | UNKNOWN | ACC | the houses (definite object) |
| EV-3 | ev + -ləri | UNKNOWN | 3 | PL | NOM | their house(s), depending on construction and context |

These candidates are working hypotheses for annotation design. They must be checked against authoritative Standard Azerbaijani descriptions and contextual examples before being treated as exhaustive.

## 5. Feature-record illustration

A schematic ambiguity group for kitabları has three members:

```json
[
  {"schema_version":"2.0-draft","possessed_number":"PL","possessive_person":"3","possessor_number":"SG","possessive_exponent":"-ı","case":"NOM","construction_type":"POSSESSIVE","analysis_status":"AMBIGUOUS","analysis_group_id":"kitablari-context-free-01"},
  {"schema_version":"2.0-draft","possessed_number":"PL","possessive_person":"NONE","possessor_number":"UNKNOWN","possessive_exponent":null,"case":"ACC","construction_type":"BARE","analysis_status":"AMBIGUOUS","analysis_group_id":"kitablari-context-free-01"},
  {"schema_version":"2.0-draft","possessed_number":"UNKNOWN","possessive_person":"3","possessor_number":"PL","possessive_exponent":"-ları","case":"NOM","construction_type":"POSSESSIVE","analysis_status":"AMBIGUOUS","analysis_group_id":"kitablari-context-free-01"}
]
```

This is a schema illustration, not a seed-corpus record. The current schema permits possessed_number UNKNOWN for the third candidate so that the annotation does not invent a value.

## 6. Context and implementation

- A genitive possessor phrase such as onun or onların constrains possessor person and number.
- Verb argument structure and sentence syntax may support an accusative object reading.
- Agreement, determiners, modifiers, and discourse may constrain head number and reference.
- Record the actual sentence and source locator; do not assume one clue always resolves the form.

Annotation rules:

1. Do not add schematic rows to nominal_corpus_seed.jsonl as attested examples.
2. For a real ambiguous token, create one record per supported analysis, sharing a unique analysis_group_id.
3. Keep surface and source locator constant across members; encode differing features separately.
4. If multiple competing analyses are represented, use AMBIGUOUS and a group. Use UNDERDETERMINED for a single unresolved analysis.
5. Do not count unresolved or constructed candidates as gold evaluation examples.
6. The analyser should return all supported candidates; a later contextual stage may rank or eliminate candidates with an explicit reason.
7. Never use candidate list order as a tie-breaker.

## 7. Open questions

- Verify whether third-person plural possessive -ları/-ləri should be represented as one exponent or decomposed for particular theoretical analyses.
- Verify the distribution of singular versus plural possessed-head readings with third-person plural possessors.
- Confirm the interaction between plural marking, third-person possessive marking, and accusative case in authoritative Standard Azerbaijani sources.
- Review the exact Peace Corps source paradigm behind AZNOM-0019 and AZNOM-0020; the current glosses are not sufficient to settle the ambiguity.
- Add sentence-level context fields to the corpus before promoting context-sensitive candidates to reviewed status.