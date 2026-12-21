# AZERLANG Nominal Morphology Feature Schema

**Schema version:** 2.0-draft  
**Date:** 2026-12-21  
**Status:** Proposal only; not yet adopted by runtime code.

## 1. Design objective

Represent the grammatical number of the possessed noun independently from the person and number of its possessor. Preserve ambiguity rather than forcing a single analysis when the surface form does not uniquely encode the distinction.

## 2. Fields

| Field | Type | Allowed values / meaning |
|---|---|---|
| `schema_version` | string | `2.0-draft` |
| `possessed_number` | enum | `SG`, `PL`, or `UNKNOWN`; number of the head noun |
| `possessive_person` | enum | `1`, `2`, `3`, or `NONE` |
| `possessor_number` | enum | `SG`, `PL`, or `UNKNOWN`; number of the possessor |
| `possessive_exponent` | string or null | Observed suffix exponent, with hyphen boundary convention |
| `case` | enum | `NOM`, `GEN`, `ACC`, `DAT`, `LOC`, `ABL` |
| `construction_type` | enum | `BARE`, `POSSESSIVE`, `POSSESSIVE_CASE`, `UNRESOLVED` |
| `analysis_status` | enum | `SINGLE`, `AMBIGUOUS`, `UNDERDETERMINED` |

## 3. Invariants

1. If `possessive_person == NONE`, then `possessor_number == UNKNOWN` and `possessive_exponent == null`.
2. `possessed_number` never encodes the possessor's number.
3. `possessor_number` never encodes the head noun's number.
4. `UNKNOWN` is valid where the surface form or source context does not resolve a feature.
5. Ambiguous analyses are multiple candidate records sharing an `analysis_group_id`; never choose one because it appears first.
6. `possessive_exponent` records the observed exponent, not a speculative underlying morpheme.
7. The six-case inventory remains unchanged in this draft.

## 4. Illustrative analyses

The following are schematic feature illustrations, not new corpus attestations.

### onların evi

Head noun `ev` is singular; possessor is third-person plural:

```json
{
  "schema_version": "2.0-draft",
  "possessed_number": "SG",
  "possessive_person": "3",
  "possessor_number": "PL",
  "possessive_exponent": "-i",
  "case": "NOM",
  "construction_type": "POSSESSIVE",
  "analysis_status": "SINGLE"
}
```

### onların evləri

Head noun is plural and possessor is third-person plural. The surface form alone does not prove this reading; the genitive possessor phrase supplies context.

### onun evləri

Head noun is plural and possessor is third-person singular. This reading likewise depends on context.

The three readings are distinguished by syntactic context, not by treating the surface string `evləri` as inherently unique.

## 5. Backward compatibility proposal

Do not remove the current prototype fields in the first migration:
- legacy `number` maps to `possessed_number`;
- legacy `possessive` remains a coarse compatibility label;
- new fields are additive and authoritative when present.

A migration must fail closed if a legacy value cannot be mapped without guessing. In particular, do not infer `possessor_number` from legacy `3SG` or from the string ending alone.

## 6. Required validation cases before adoption

- singular head + singular possessor, 1st/2nd/3rd person;
- singular head + plural possessor, 1st/2nd/3rd person;
- plural head + singular possessor, 1st/2nd/3rd person;
- plural head + plural possessor, 1st/2nd/3rd person;
- all six cases after possessive marking where licensed;
- vowel-final and consonant-final stems;
- third-person linker environments;
- homonymous forms with multiple candidate analyses;
- missing context and unresolved possessor number.

## 7. Adoption gate

This draft must not be imported into production analyser code until corpus examples have verified source locators and variety labels, ambiguous forms have explicit candidate groups, validators and migration tests exist, and the full test suite passes with its observed result recorded.
## 8. JSON Schema validation contract (draft)

The following JSON Schema is the machine-readable validation contract for one feature analysis. Candidate ambiguity groups are represented by individually valid analyses that share the same `analysis_group_id`; group-level validation is separate.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "AZERLANG Nominal Morphological Analysis v2.0-draft",
  "type": "object",
  "additionalProperties": false,
  "required": ["schema_version", "possessed_number", "possessive_person", "possessor_number", "possessive_exponent", "case", "construction_type", "analysis_status"],
  "properties": {
    "schema_version": {"const": "2.0-draft"},
    "possessed_number": {"enum": ["SG", "PL", "UNKNOWN"]},
    "possessive_person": {"enum": ["1", "2", "3", "NONE"]},
    "possessor_number": {"enum": ["SG", "PL", "UNKNOWN"]},
    "possessive_exponent": {"type": ["string", "null"]},
    "case": {"enum": ["NOM", "GEN", "ACC", "DAT", "LOC", "ABL"]},
    "construction_type": {"enum": ["BARE", "POSSESSIVE", "POSSESSIVE_CASE", "UNRESOLVED"]},
    "analysis_status": {"enum": ["SINGLE", "AMBIGUOUS", "UNDERDETERMINED"]},
    "analysis_group_id": {"type": "string", "minLength": 1}
  },
  "allOf": [{
    "if": {"properties": {"possessive_person": {"const": "NONE"}}},
    "then": {"properties": {"possessor_number": {"const": "UNKNOWN"}, "possessive_exponent": {"type": "null"}, "construction_type": {"const": "BARE"}}},
    "else": {"properties": {"possessor_number": {"enum": ["SG", "PL", "UNKNOWN"]}, "possessive_exponent": {"type": "string", "minLength": 1}, "construction_type": {"enum": ["POSSESSIVE", "POSSESSIVE_CASE"]}}}
  }]
}
```

## 9. Validation semantics and limitations

- This validates record shape and basic cross-field invariants, not linguistic correctness.
- An ambiguity group must contain at least two records with the same non-empty `analysis_group_id` and `analysis_status: AMBIGUOUS`.
- A unique analysis uses `SINGLE`; insufficient evidence uses `UNDERDETERMINED`.
- Preserve the observed possessive exponent and segmentation; do not assume one universal third-person surface exponent.
- A future validator must check ambiguity-group cardinality and consistency as well as individual records.

## 10. Migration mapping (legacy prototype → v2 draft)

| Legacy value | v2 field | Mapping |
|---|---|---|
| `Analysis.number` | `possessed_number` | `SG` → `SG`; `PL` → `PL` |
| `Analysis.case` | `case` | Direct mapping for six supported cases |
| `Analysis.possessive == NONE` | `possessive_person` | `NONE` |
| `Analysis.possessive == 1SG` | `possessive_person` | `1` |
| `Analysis.possessive == 2SG` | `possessive_person` | `2` |
| `Analysis.possessive == 3SG` | `possessive_person` | `3` |

Legacy labels do not reliably encode the possessor's syntactic number in every construction. Therefore, `possessor_number` must migrate as `UNKNOWN` unless independently supplied by source context or reviewed corpus annotation. Never silently infer it.

## 11. Open design issue

The possessive exponent is currently one string. A later version may need an array of morpheme segments or a structured exponent object to represent allomorphy, linker consonants, and the boundary between possessive suffix and case suffix without losing original segmentation.

## 12. Ambiguity reference

Context-free candidate analyses for kitabları, dəftərləri, and evləri are documented in `research/NOMINAL_AMBIGUITY_REFERENCE.md`. These are analytical hypotheses, not new attestations or gold labels. The reference separates plural-head + 3SG possessive, plural-head + accusative, and 3PL possessive readings where supported. Verify each candidate against source paradigms and sentence context before corpus promotion.
