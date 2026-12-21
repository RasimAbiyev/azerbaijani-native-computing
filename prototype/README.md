# AZERLANG morphology/type-checking prototype (0.1)

This directory contains an experimental deterministic candidate analyser and
argument-role resolver for the research proposal in
`research/phase_2/AZERLANG_MORPHOLOGY_TYPE_SYSTEM_DESIGN.md`.

## Run

Requires Python 3.10+ and only the standard library:

```bash
python -m unittest -v
python morph_typecheck.py
```

## Scope and limitations

- The lexicon is an explicit registry of canonical identifiers.
- The suffix inventory is a manually specified candidate list.
- The prototype tests GEN, ACC, DAT, LOC, and ABL suffix classes.
- It does not implement productive vowel harmony, consonant alternation,
  possessive paradigms, derivation, apostrophe rules, or full morphological
  disambiguation.
- It does not parse AZERLANG source code.
- `casefold()` is used only as a temporary matching convenience. This is not
  an adopted AZERLANG identifier/case policy.
- It is not suitable for production or for claims of Azerbaijani morphology
  coverage.

The resolver accepts a call only when exactly one complete argument-to-
parameter assignment satisfies both case-role and static-type constraints.
