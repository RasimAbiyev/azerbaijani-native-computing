# AZERLANG morphology/type-checking prototype (0.3.2)

This directory contains an experimental candidate analyser and argument-role
resolver for the research proposal in
`research/phase_2/AZERLANG_MORPHOLOGY_TYPE_SYSTEM_DESIGN.md`.

## Current increment

The candidate-preserving ambiguity model is documented in
[MORPHOLOGICAL_AMBIGUITY.md](./MORPHOLOGICAL_AMBIGUITY.md).

### Added in 0.3.2

- `Binding` supports an explicit stable `binding_id`.
- If no ID is supplied, the canonical registry key is used as a provisional
  identity for backward compatibility.
- `filter_candidates_by_binding()` restricts analyses to one exact
  declaration identity. It does not fall back to a similar stem.
- Regression tests cover separate `ev` and `evin` declarations and preserve
  all three analyses of the shared surface form `evin`.

### Added in 0.3.1

- Analysis candidates carry possessive features, rule IDs, normalized surface
  forms, and a binding identity.
- For the registered consonant-final stem `ev`, `evin` preserves both
  `GEN/NONE` and `NOM/2SG` analyses.

### Added in 0.2

- NFC normalization through Python's Unicode database.
- Provisional back/front and rounded/unrounded vowel-harmony selection.
- Buffer `y` for dative forms after vowel-final stems.
- Buffer `n` for genitive/accusative forms after vowel-final stems.
- Explicit lexical stem variants for selected alternations, such as canonical
  `qovluq` with an explicitly registered `qovluğ` stem variant.

## Run

Requires Python 3.10+ and only the standard library:

```bash
python -m unittest -v
python morph_typecheck.py
```

## Scope and limitations

- The lexicon is an explicit registry of canonical identifiers.
- Harmony rules are a small provisional subset, not a complete grammar.
- LOC/ABL currently use the provisional `d` allomorph; productive d/t
  alternation is not implemented.
- Stem alternations are accepted only when explicitly registered.
- Possessive morphology is limited to one consonant-final 2SG ambiguity rule;
  it is not a complete possessive paradigm.
- Derivation, apostrophe rules, clitics, proper-name orthography, and full
  morphological disambiguation remain unimplemented.
- The resolver is an experiment, not a complete compiler name-resolution or
  overload-resolution implementation.
- The prototype does not parse AZERLANG source code.
- `casefold()` is a temporary matching policy, not an adopted language rule.
- The suffix inventory and morphophonological rules require Azerbaijani
  linguistic review before they can be treated as authoritative.
- It is not suitable for production or claims of complete Azerbaijani
  morphology coverage.
