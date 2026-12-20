# AZERLANG Token Oracle — Desk Audit Update

**Date:** 2026-12-20  
**Status:** Automated structural checks plus documentation review; no lexer execution

## Scope

Audited corpus v0.2.1 and expected-token oracle v1 against one another, then checked token source slices, EOF records, and one-based line/column coordinates using Unicode code-point offsets and CRLF-as-one-line-ending position logic.

## Verified structural results

- Grammar corpus: 61 cases.
- Oracle: 61 cases, based on corpus v0.2.1.
- Case IDs and source strings: exact one-to-one match.
- Non-EOF token source slices: all match their declared lexemes.
- EOF: exactly one per case, at the source's Unicode code-point length.
- Token start positions: no line/column mismatches found.
- Diagnostic start positions: no line/column mismatches found.
- Token records: 577 total, including 61 EOF records.
- ERROR tokens: 10 across the current corpus.
- Lexical diagnostics: 10 across 8 cases.

Diagnostic distribution:
- LEX_UNEXPECTED_CHARACTER: 2
- LEX_MALFORMED_NUMBER: 3
- LEX_INVALID_ESCAPE: 1
- LEX_NEWLINE_IN_STRING: 1
- LEX_UNTERMINATED_STRING: 2
- LEX_UNTERMINATED_BLOCK_COMMENT: 1

These checks establish internal consistency of the stored annotations only. They do not establish that the annotations are linguistically correct, that a lexer exists, or that an implementation conforms.

## Findings and decisions

1. **Boolean and null literals:** The lexical contract already specifies BOOLEAN and NULL token categories, but the 61-case corpus/oracle contains no BOOLEAN or NULL tokens. Add explicit cases for doğru, yanlış, and boş before implementation. Their provisional values should be true, false, and null respectively; confirm the representation in the language specification.
2. **Operator coverage:** Existing corpus cases cover only some operators. Add a compact longest-match matrix for .. versus ., -> versus -, == versus =, <= versus <, >= versus >, and != versus !. Each pair needs both the longer spelling and its single-character form where valid.
3. **Line-ending coverage:** Current coordinate audit found no mismatches, but the corpus does not explicitly establish LF, CRLF, and bare-CR behavior. Add dedicated cases. Retain the provisional rule that CRLF is one logical line ending and bare CR is accepted as one line ending; offsets remain code-point offsets into the original source.
4. **Comment-separated phrases:** The literal/comment specification explicitly permits comments between words in əks halda and və ya. Add at least one case to make this behavior an executable future test expectation.
5. **Unicode escapes:** The specification already excludes surrogate, out-of-range, empty, malformed, and overlong Unicode escape values. Add separate valid/invalid boundary cases, especially U+D800, U+110000, an empty body, and malformed hex.
6. **Unterminated string at EOF:** AZG-060 already tests an unterminated string at EOF. Retain it; do not duplicate it. A separate test may still be needed for a string ending immediately after a backslash.
7. **Unicode identifier offsets and normalization:** AZG-035 and AZG-037 cover a non-ASCII identifier and an NFC collision, but the oracle audit has not exhaustively tested decomposed sequences and every offset after multi-code-point graphemes. Add a focused offset case with a decomposed identifier and a following token.
8. **Recovery policy:** The literal specification says malformed numeric recovery should use a safe boundary and avoid cascaded diagnostics. The oracle currently encodes individual examples, not a fully generalized synchronization contract. Keep the exact boundary provisional until the prototype exposes practical behavior; do not silently broaden consumption.
9. **Lossless trivia:** Keep the v1 parser-facing token array trivia-free, but preserve the original source buffer and design a separate optional trivia channel for formatter/IDE use. This avoids forcing trivia into parser logic while retaining a path to source-preserving tools.
10. **Unicode version:** Do not pin Unicode 18.0 solely because a current UAX revision exists. Select and record a Unicode data version only after checking the chosen implementation/runtime's supported XID and normalization tables. The version remains unresolved.

## Documentation consistency corrections required

- The benchmark README must identify corpus v0.2.1, not v0.2.0.
- The token specification and lexical model must describe the 61-case oracle, not 60 cases.
- BOOLEAN and NULL are already specialized literal token kinds in the token contract; the remaining gap is test coverage, not token-kind design.

## Conclusion

The current oracle passes a structural desk audit for case/source alignment, token slices, EOF placement, and recorded line/column coordinates. It is not a validated conformance oracle: key token classes and boundary conditions remain untested, and there is no lexer implementation. The next task is to extend the corpus and oracle with the missing coverage, then repeat the audit. Lexer implementation remains deferred.

## Corpus v0.3.0 extension

The corpus and expected-token oracle were extended with AZG-062 through AZG-075.

New coverage includes:
- BOOLEAN literals `doğru` and `yanlış`, plus NULL literal `boş`.
- A longest-match operator matrix for all specified overlapping operator pairs.
- LF, CRLF, and bare-CR position cases.
- Block comments between the two words in both `əks halda` and `və ya`.
- Valid Unicode escape and invalid surrogate, out-of-range, empty, and malformed escape cases.
- A decomposed Unicode identifier followed by another token, for offset and NFC-value review.
- A string ending immediately after a backslash at EOF.

### v0.3.0 structural re-audit

- Corpus: 75 cases.
- Oracle: 75 cases; case IDs and source strings match one-to-one.
- Expected token records: 748.
- ERROR tokens and lexical diagnostics: 15 each, across 13 cases.
- Token source-slice mismatches: 0.
- EOF placement/count mismatches: 0.
- Token line/column mismatches: 0.
- BOOLEAN/NULL token-kind and value checks: passed.

The new expected streams were produced by a one-off reference scanner used only to populate the research oracle. It is not part of the AZERLANG repository implementation, is not an AZERLANG lexer, and has not been independently reviewed. The generated expected streams still require manual review, especially malformed escape recovery and the string-at-EOF case.

The corpus summary separates `lexical_only` cases from parser accept/reject classifications. Lexical-only cases are not claims about parser behavior.

### Remaining blockers before lexer prototype

1. Manually review every new expected token stream and diagnostic span.
2. Decide exact diagnostic/recovery semantics for a backslash immediately before EOF.
3. Review the operator matrix against the final operator inventory.
4. Pin a Unicode data version only after selecting and checking the implementation/runtime.
5. Keep the original source buffer and parser-facing token stream separate; a lossless trivia channel remains a future tooling design.

The v0.3.0 audit is a structural consistency check, not an implementation conformance result. Lexer implementation remains deferred.
