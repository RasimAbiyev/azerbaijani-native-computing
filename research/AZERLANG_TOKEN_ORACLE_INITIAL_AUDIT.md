# AZERLANG Token Oracle — Desk Audit

**Date:** 2026-12-20  
**Status:** Structural audit passed; AZG-062–075 manually reviewed; full inventory review in progress  
**Phase:** Phase 1 — Prior Art, Literature Review & Novelty Assessment

## 1. Scope and limitations

This audit covers grammar/lexical corpus v0.3.0 and expected-token oracle v1. The oracle was created with a one-off reference scanner. It is not AZERLANG implementation output and has not been independently validated. Structural consistency is not proof of lexical correctness.

## 2. Structural audit

- Corpus: 75 cases.
- Oracle: 75 cases, with exact case-ID and source-string alignment.
- Expected token records: 749 after the AZG-053 correction.
- ERROR tokens: 15.
- Lexical diagnostics: 15 across 13 cases.
- Duplicate corpus IDs: none.
- Non-EOF token source slices: all match declared lexemes.
- Exactly one EOF per case, at the source's Unicode code-point length.
- Token line/column positions: no mismatches.
- Diagnostic start line/column positions: no mismatches.
- BOOLEAN and NULL kinds and values: verified in AZG-062.

## 3. Manual review of AZG-062–AZG-075

| Case | Review result | Notes |
|---|---|---|
| AZG-062 | Consistent | `doğru` and `yanlış` map to BOOLEAN true/false; `boş` maps to NULL. |
| AZG-063 | Consistent with provisional inventory | Listed overlapping operator spellings are represented using longest-match tokenization. |
| AZG-064 | Consistent | CRLF advances one logical line; source offsets count both code points. |
| AZG-065 | Consistent | LF advances one logical line. |
| AZG-066 | Consistent with provisional policy | Bare CR is accepted as a line ending; this remains a language-design decision. |
| AZG-067 | Consistent | Block comment separates `əks` and `halda`; both remain separate KEYWORD tokens. |
| AZG-068 | Consistent | `\\u{41}` decodes to U+0041 (A); resulting string value is `AAB`. |
| AZG-069–072 | Consistent with scalar-value rule | Surrogate, out-of-range, empty, and malformed hexadecimal escapes produce LEX_INVALID_ESCAPE. |
| AZG-073 | Consistent | Decomposed identifier remains the source lexeme; identifier value is NFC `é`; offsets count code points. |
| AZG-074 | Open decision | A backslash immediately before EOF is currently reported as LEX_UNTERMINATED_STRING. Whether it should instead be LEX_INVALID_ESCAPE or a distinct incomplete-escape diagnostic remains unresolved. |
| AZG-075 | Consistent | Comment trivia separates `və` and `ya`; both remain KEYWORD tokens. |

## 4. Inventory-level review findings

### 4.1 Confirmed oracle token-boundary correction

AZG-053 (`"salam\\q";`) previously assigned the trailing semicolon to the ERROR token. This contradicted the literal/comment specification's recovery boundary and the treatment of other invalid-string cases. The oracle is corrected to emit:
- ERROR for the malformed quoted string only;
- SEMICOLON as its own token;
- EOF at the unchanged source end.

The diagnostic remains LEX_INVALID_ESCAPE. This changes the oracle record count from 748 to 749; the number of test cases, ERROR tokens, and diagnostics is unchanged.

### 4.2 Logical negation is not frozen

The grammar currently permits both BANG and KEYWORD(`deyil`) in UnaryExpression. Its prose says symbolic alternatives, including `!`, remain open. The lexical model lists `deyil` as a candidate keyword and `!` as a candidate token, but the corpus has no test for the word `deyil`. AZG-063 tests `!` lexically but does not settle its parser-level meaning. Do not freeze either form until the language design selects word-only, symbol-only, or dual support.

### 4.3 Operator coverage gap

PERCENT (`%`) appears in the candidate token inventory and multiplicative grammar, but no current corpus source exercises it. Add a dedicated lexical case after the logical-negation policy and authoritative operator inventory are resolved. The other operator spellings have coverage in the current corpus, although not all appear together in AZG-063.

### 4.4 Literal-word classification

`doğru`, `yanlış`, and `boş` are represented in the oracle as BOOLEAN and NULL, not KEYWORD. Documentation should consistently describe them as literal spellings with dedicated token kinds rather than ordinary KEYWORD tokens.

### 4.5 Quoted identifiers

AZG-039 deliberately treats backticks as unexpected characters. This is consistent with the current state: quoted-identifier syntax is not specified. The case must not be interpreted as evidence that a quoted-identifier feature exists.

## 5. Decisions retained provisionally

1. Parser-facing token arrays omit whitespace and comments. Preserve the original source buffer; a separate lossless trivia stream can be added for formatter/IDE use.
2. CRLF is one logical line ending. LF and bare CR are also accepted; bare-CR acceptance remains provisional.
3. Identifier source spelling is preserved; NFC is used for identifier lookup keys only. String contents are not normalized.
4. BOOLEAN and NULL are distinct literal token kinds.
5. Longest-match applies to the explicitly listed overlapping operators.
6. Unicode XID and normalization data version is not pinned. Select it based on actual implementation/runtime support.
7. Recovery behavior remains provisional, especially for malformed strings and numbers.

## 6. Remaining blockers

- Resolve AZG-074's trailing-backslash-at-EOF diagnostic classification.
- Decide whether logical negation is `deyil`, `!`, or both, and align grammar, lexical inventory, and tests.
- Add a focused PERCENT operator test once the operator inventory is approved.
- Review malformed-number recovery against all malformed-number cases.
- Decide public/editor offset conventions; internal code-point offsets remain the proposal.
- Reconcile duplicated/overlapping lexical inventory text and ensure one authoritative terminal inventory.
- Obtain native-speaker and independent language-design review.

## 7. Conclusion and next step

The current corpus/oracle pair passes structural checks. Manual review has found and corrected one token-boundary error in AZG-053 and identified unresolved grammar/lexical inventory questions. The token contract is not frozen and lexer implementation remains deferred.

Next: reconcile the authoritative keyword/operator/literal inventory across the grammar and lexical model, resolve logical negation, and then add focused tests for any newly approved terminal. Continue to defer lexer implementation until the contract is stable.
