# AZERLANG morphology/type-checking prototype (0.3.5)

This directory contains an experimental Azerbaijani morphology candidate
analyser and semantic argument resolver. It is not a complete compiler.

## Added in 0.3.5 — third-person possessive composition

- Adds consonant-final 3SG possessive `-I` forms.
- Preserves the ambiguity of `evi` as ACC/NONE versus NOM/3SG.
- Composes 3SG possessive forms with provisional dative and ablative suffixes,
  including `evinə` and `evindən`; both forms preserve 2SG/3SG homonymy.

## Added in 0.3.4 — possessive + case composition

- Adds a deliberately narrow consonant-final noun subset for 1SG `-Im` and
  2SG `-In` possessive suffixes.
- Preserves the possessive feature while analysing a following case suffix.
- Regression examples include `evim`, `evimdən`, `evimə`, and `evindən`.
- Rule IDs identify both the possessive person and the following case.

## Added in 0.3.3 — semantic resolution

- `ArgumentReference` can carry the exact `binding_id` resolved by a
  preceding lexical name-resolution stage.
- `resolve_call()` filters candidates by that identity before applying
  parameter constraints.
- `FunctionParameter` supports optional exact `case` and `possessive`
  constraints in addition to role and static type.
- The special `VALUE` role accepts nominative candidates, allowing a
  possessive reading such as `evin` (NOM/2SG) to be checked explicitly.
- Multiple surviving complete analyses raise `AZMORPH_AMBIGUOUS`.
- No compatible analysis raises `AZMORPH_TYPE_MISMATCH`.
- Diagnostic details include the surviving candidate/assignment features.

## Previous increments

### 0.3.2

- `Binding` supports explicit stable `binding_id` values.
- `filter_candidates_by_binding()` selects candidates by exact identity.
- Tests cover distinct `ev` and `evin` declarations.

### 0.3.1

- Analysis candidates carry possessive features, rule IDs, and normalized
  surface forms.
- For consonant-final `ev`, `evin` preserves `GEN/NONE` and `NOM/2SG`.

### 0.2

- NFC normalization and provisional vowel harmony.
- Buffer `y` for dative and `n` for genitive/accusative after vowel-final
  stems.
- Explicitly registered stem variants, such as `qovluq` / `qovluğ`.

## Run

Requires Python 3.10+ and only the standard library:

```bash
python -m unittest -v
python morph_typecheck.py
```

## Scope and limitations

- This is a prototype and does not parse AZERLANG source code.
- The caller must supply a binding ID when exact lexical identity is already
  known; this module does not implement a complete lexical scope resolver.
- The suffix inventory and harmony rules are provisional and require
  Azerbaijani linguistic review.
- Possessive composition currently covers only consonant-final stems and
  1SG/2SG forms; vowel-final stems, 3SG/plural forms, and broader paradigms
  remain unimplemented.
- Productive `d/t`, automatic `q/ğ` or `k/y` alternation, derivation,
  clitics, and syntactic disambiguation are absent.
- The `VALUE` role and current case/possessive constraints are experimental
  semantic interfaces, not a finalized AZERLANG language specification.
- No production-readiness or complete Azerbaijani morphology claim is made.
