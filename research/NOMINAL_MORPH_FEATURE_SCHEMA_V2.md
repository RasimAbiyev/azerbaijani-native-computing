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