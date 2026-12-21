# AZERLANG morphology/type-checking prototype (0.2)

This directory contains an experimental deterministic candidate analyser and
argument-role resolver for the research proposal in
\`research/phase_2/AZERLANG_MORPHOLOGY_TYPE_SYSTEM_DESIGN.md\`.

## Next design stage

The candidate-preserving ambiguity model and the planned 0.3 scope are documented in [MORPHOLOGICAL_AMBIGUITY.md](./MORPHOLOGICAL_AMBIGUITY.md). This is a design specification; possessive ambiguity is not implemented yet.

## Run

Requires Python 3.10+ and only the standard library:

\`\`\`bash
python -m unittest -v
python morph_typecheck.py
\`\`\`

## Added in 0.2

- NFC normalization through Python's Unicode database.
- Provisional back/front and rounded/unrounded vowel-harmony selection.
- Buffer \`y\` for dative forms after vowel-final stems.
- Buffer \`n\` for genitive/accusative forms after vowel-final stems.
- Explicit lexical stem variants for selected alternations (for example,
  canonical \`qovluq\` with an explicitly registered \`qovluğ\` stem variant).

## Scope and limitations

- The lexicon is an explicit registry of canonical identifiers.
- Harmony rules are a small provisional subset, not a complete grammar.
- LOC/ABL currently use the provisional \`d\` allomorph; productive d/t
  alternation is not implemented.
- Stem alternations are only accepted when explicitly registered. The
  prototype does not infer q/ğ, k/y, vowel loss, or other alternations.
- It does not implement possessive paradigms, derivation, apostrophe rules,
  clitics, proper-name orthography, or full morphological disambiguation.
- It does not parse AZERLANG source code.
- \`casefold()\` is used only as a temporary matching convenience. This is not
  an adopted AZERLANG identifier/case policy.
- The suffix inventory and morphophonological rules require Azerbaijani
  linguistic review before they can be treated as authoritative.
- It is not suitable for production or for claims of Azerbaijani morphology
  coverage.

The resolver accepts a call only when exactly one complete argument-to-
parameter assignment satisfies both case-role and static-type constraints.
