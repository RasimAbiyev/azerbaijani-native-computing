# AZERLANG Unicode Identifier Specification

**Project:** Azerbaijani Native Computing (ANC)  
**Component:** AZERLANG  
**Document status:** Proposed implementation contract; pending project approval and data-file verification  
**Date:** 2026-12-21  
**Target Unicode version:** 15.1.0

## 1. Purpose

This document specifies the proposed Unicode identifier profile for AZERLANG. It narrows the existing lexical research into rules that can be implemented and tested independently. It does not authorize parser, compiler, or runtime implementation.

The profile deliberately separates:
- identifier character eligibility;
- identifier normalization and equality;
- source spelling and source locations;
- security diagnostics.

These are different concerns and must not be collapsed into one normalization operation.

## 2. Normative Unicode source

Use the Unicode Character Database (UCD) release **15.1.0** as the proposed pinned source.

Primary data file:
- `https://www.unicode.org/Public/15.1.0/ucd/DerivedCoreProperties.txt`

Required properties:
- `XID_Start`
- `XID_Continue`
- `Default_Ignorable_Code_Point` (for security diagnostics, not identifier acceptance)

The explicit property listings in the versioned UCD data files are authoritative. Do not recreate XID properties from general categories or ad-hoc character ranges. Unicode's UAX #44 explicitly recommends consuming the derived property data rather than re-deriving it, to avoid implementation errors and divergence.

**Integrity status:** The exact UCD file must be downloaded from the versioned Unicode URL, stored in the repository or a reproducible build input location, and SHA-256 recorded before implementation is declared reproducible. The checksum is intentionally not fabricated in this document and remains an open acceptance item.

## 3. Identifier grammar

Proposed AZERLANG identifier grammar:

```ebnf
Identifier       ::= IdentifierStart IdentifierContinue* ;
IdentifierStart  ::= XID_Start | "_" ;
IdentifierContinue ::= XID_Continue ;
```

The underscore exception is an AZERLANG language choice: UAX #31's default XID_Start set does not make underscore a start character, while XID_Continue includes connector punctuation such as underscore. AZERLANG explicitly permits underscore at the beginning for conventional programming-language ergonomics.

Consequences:
- `şəhər` is a valid identifier.
- `_şəhər` is valid under the AZERLANG underscore extension.
- `şəhər_2` is valid if each continuation code point is XID_Continue.
- `2şəhər` is not a valid identifier start.
- A combining mark cannot start an identifier unless it independently has XID_Start (it normally does not); it may occur only where XID_Continue permits it.
- Unlisted punctuation, whitespace, and symbols are not identifier characters.

The lexer must scan the entire maximal identifier candidate before checking whether its normalized spelling is a reserved keyword.

## 4. Normalization and equality

Proposed identifier identity policy:
1. Preserve the exact source spelling as `raw_name`.
2. Compute `normalized_key = NFC(raw_name)`.
3. Compare identifiers by exact, case-sensitive equality of `normalized_key`.
4. Do not apply lowercase conversion, uppercase conversion, Unicode case folding, or NFKC to identifier identity.
5. Preserve original source offsets and line/column locations independently of normalization.

This means canonically equivalent NFC/NFD spellings compare as the same identifier, while case differences remain distinct. Dotted and dotless I remain distinct. Compatibility characters are not collapsed by NFKC identity normalization.

The use of XID properties does not mean AZERLANG uses NFKC to compare identifiers. XID is the Unicode-defined identifier eligibility property; NFC is the separately selected AZERLANG identity normalization. The lexer must not use Python's `str.isidentifier()` as its only conformance implementation unless its Unicode version and exact behavior are proven to match the pinned profile.

## 5. Unicode scalar and source-offset model

- Source input is a sequence of Unicode scalar values; isolated surrogate code points are invalid input and must produce a controlled diagnostic at the decoding/input boundary.
- Internal offsets count Unicode code points, not UTF-8 bytes, UTF-16 code units, or display cells.
- Line and column are one-based in diagnostics; offsets are zero-based.
- The original source text is immutable during lexing.
- If an editor protocol uses UTF-16 code units, provide a conversion adapter; do not change compiler-internal offset semantics.

## 6. Azerbaijani-specific acceptance cases

The conformance suite must explicitly test uppercase and lowercase forms of:
`A B C Ç D E Ə F G Ğ H X I İ J K Q L M N O Ö P R S Ş T U Ü V Y Z`

It must also test:
- `I` versus `İ` versus `ı` versus `i`;
- NFC and NFD spellings of characters with canonical decompositions;
- NFC declaration followed by NFD reference;
- NFD declaration followed by NFC reference;
- combining marks in valid continuation positions;
- underscore at start and continuation positions;
- digits at start (reject) and continuation positions (accept);
- visually confusable characters from Latin, Cyrillic, and Greek scripts.

Do not assume every Azerbaijani letter has a decomposed sequence. Test only actual Unicode canonical decompositions and retain explicit cases for letters without decompositions.

## 7. Security policy: minimum lexical behavior

The initial lexer profile must:
- reject bidi formatting controls in identifiers and surface them in diagnostics;
- reject default-ignorable code points in identifiers unless a specific exception is explicitly approved;
- preserve and report the exact offending source span;
- never silently strip or rewrite suspicious characters;
- optionally emit a warning for mixed-script identifiers, but mixed-script policy must be specified before it becomes an error;
- avoid claiming full confusable detection from a simple script-mixing heuristic.

The Unicode confusables mechanism is a separate security feature and should be based on the relevant Unicode security data if adopted. It is not part of the initial XID membership test.

## 8. Required implementation artifacts

Before claiming conformance, add:
1. the exact `DerivedCoreProperties.txt` 15.1.0 source or reproducible acquisition script;
2. a recorded SHA-256 checksum;
3. a generator that extracts XID_Start, XID_Continue, and Default_Ignorable_Code_Point ranges;
4. generated, version-labelled tables committed to the repository;
5. tests proving the generated tables match the source property records;
6. tests for the AZERLANG underscore extension and NFC identity policy.

The generator must be deterministic. Regenerating from the same source file must produce byte-identical output.

## 9. Acceptance criteria

The Unicode identifier component is ready for lexer integration only when:
- UCD 15.1.0 source provenance and checksum are recorded;
- no property is inferred from Python general categories;
- generated ranges match the source file;
- identifier start and continuation rules pass positive and negative tests;
- NFC-equivalent names resolve to the same key;
- case-distinct and dotted/dotless-I names remain distinct;
- original spelling and offsets remain unchanged;
- invalid controls produce deterministic diagnostics;
- the implementation's Unicode version is visible in build/test metadata.

## 10. References

1. Unicode Standard Annex #31, *Unicode Identifiers and Syntax*: `https://www.unicode.org/reports/tr31/`
2. Unicode Standard Annex #44, *Unicode Character Database*: `https://www.unicode.org/reports/tr44/`
3. Unicode Character Database 15.1.0, `DerivedCoreProperties.txt`: `https://www.unicode.org/Public/15.1.0/ucd/DerivedCoreProperties.txt`
4. Unicode Character Encoding Stability Policy: `https://www.unicode.org/policies/stability_policy.html`

## 11. Decision status

The proposed profile is ready for review but is **not yet frozen**. The UCD file checksum and source artifact must be verified before implementation. The open security policy choices in Section 7 also require explicit project approval.
