# AZERLANG Token Oracle — Desk Audit

**Date:** 2026-12-20  
**Status:** Structural audit passed; 80-case desk review extended; token contract remains provisional  
**Phase:** Phase 1 — Prior Art, Literature Review & Novelty Assessment

## 1. Scope and limitations

This audit covers grammar/lexical corpus v0.4.0 and expected-token oracle v1. The oracle was created with a one-off reference scanner and hand-maintained expected records. It is not AZERLANG implementation output and has not been independently validated. Structural consistency is not proof of lexical correctness.

## 2. Structural audit

- Corpus: 80 cases.
- Oracle: 78 cases, with exact case-ID and source-string alignment.
- Expected token records: 771.
- ERROR tokens: 15.
- Lexical diagnostics: 15 across 13 cases.
- Duplicate corpus IDs: none.
- Non-EOF token source slices: all match declared lexemes.
- Exactly one EOF per case, at the source's Unicode code-point length.
- Token line/column positions: no mismatches.
- Diagnostic start line/column positions: no mismatches.
- AZG-053 recovery boundary: ERROR token ends before the semicolon; SEMICOLON is a separate token.
- AZG-074 incomplete escape: diagnostic spans the trailing backslash to EOF; ERROR token spans the full string.
- AZG-076–078: dedicated tests added for %, word-form negation, and symbolic BANG rejection at grammar level.

These checks establish annotation consistency, not lexer correctness or conformance.

## 3. Design decisions recorded provisionally

### 3.1 Logical negation

The initial grammar now selects the Azerbaijani word `deyil` as unary logical negation. Rationale: it is language-readable and consistent with the project's Azerbaijani-native design goal. The symbolic `!` remains a recognized BANG token for lexical completeness and possible future reconsideration, but it is not admitted by the current UnaryExpression production. The inequality operator `!=` remains supported.

This is an engineering design choice, not a finding about universal Azerbaijani programming-language preference. Native-speaker review remains necessary.

### 3.2 Incomplete escape at EOF

A backslash immediately before EOF inside a string now produces `LEX_INCOMPLETE_ESCAPE`. The diagnostic points to the backslash and extends to EOF. The single ERROR token spans from the opening quote through EOF. This distinguishes an incomplete escape introducer from an ordinary unterminated string and from a malformed escape with a following character.

### 3.3 Operator coverage

AZG-076 adds a positive `%` remainder-operator case. AZG-077 confirms the word-form `deyil` token sequence. AZG-078 confirms that `!` is lexically BANG but is not accepted as unary negation by the current grammar.

## 4. Prior manual review retained

- AZG-062 Boolean/null literal kinds and values are consistent.
- AZG-063 maximal-munch operator spellings are consistent with the provisional inventory.
- AZG-064/065 CRLF and LF coordinates are consistent.
- AZG-066 bare-CR behavior remains provisional.
- AZG-067/075 comments separate phrase tokens without merging them.
- AZG-068 valid Unicode escape decodes to U+0041.
- AZG-069–072 invalid Unicode escapes are rejected.
- AZG-073 preserves decomposed source spelling while using NFC identifier value.
- AZG-053 malformed-string recovery keeps the semicolon outside the ERROR token.

## 5. Unicode research update

A separate `research/AZERLANG_UNICODE_IDENTIFIER_RESEARCH.md` records the Python 3.13/UCD 15.1.0 baseline, the absence of direct XID query functions in Python 3.13, and the recommended pinned XID range-table strategy. The available analysis runtime was Python 3.13.5; the user's Windows Python 3.13.9 environment has not been executed in this session. AZG-079 and AZG-080 add Azerbaijani-letter and dotted/dotless-I coverage.

## 6. Remaining blockers

- Review malformed-number recovery and all string-recovery cases against a future executable lexer.
- Decide public/editor offset conventions; internal code-point offsets remain the proposal.
- Reconcile the complete terminal inventory and verify every token kind has a rationale and test.
- Select and pin a Unicode data version after runtime capability inspection.
- Obtain native-speaker and independent language-design review.
- Consider whether BANG should remain reserved as a lexical token in a future language release; it is not a unary operator in the current grammar draft.

## 7. Conclusion and next step

The 80-case corpus and oracle have passed structural consistency checks after the latest additions. Logical negation and incomplete-escape recovery now have explicit provisional rules, and the remainder operator has direct test coverage. The token contract is still not frozen: full inventory review, runtime Unicode capability inspection, native-speaker review, and future implementation-based differential testing remain outstanding.

Next: inspect Python 3.13 Unicode database capabilities without starting lexer implementation, then complete a final terminal-inventory matrix and freeze only the parts that are sufficiently specified.
