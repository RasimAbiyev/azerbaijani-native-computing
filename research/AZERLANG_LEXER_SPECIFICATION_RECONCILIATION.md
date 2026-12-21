# AZERLANG Lexer Specification Reconciliation

**Project:** Azerbaijani Native Computing (ANC)  
**Component:** AZERLANG  
**Document status:** Consolidation audit; provisional decisions only  
**Date:** 2026-12-21  
**Scope:** Reconcile existing lexical, literal/comment, Unicode, grammar, and token-oracle artifacts before lexer implementation.

## 1. Purpose

The repository contains several complementary AZERLANG design documents, but they are research proposals rather than one approved implementation contract. This document records their common baseline, identifies decisions that are sufficiently consistent for a first lexer prototype, and lists unresolved items that must not be silently guessed during implementation.

This document does not authorize a parser, compiler, or runtime implementation. The next implementation milestone, after review of the open decisions, is a standalone lexer and a test runner against the token oracle.

## 2. Repository evidence reviewed

The following files were present on the `main` branch when this audit was prepared:

- `research/AZERLANG_LEXICAL_MODEL.md`
- `research/AZERLANG_LITERAL_COMMENT_SPECIFICATION.md`
- `research/AZERLANG_UNICODE_IDENTIFIER_RESEARCH.md`
- `research/AZERLANG_SYNTAX_GRAMMAR_ARCHITECTURE.md`
- `research/AZERLANG_MORPHOLOGY_ENGINE_ARCHITECTURE.md`
- `benchmarks/azerlang/token_oracle_v1.json`
- `azerlang/README.md`

The repository README still identifies the project as being in Phase 1 (novelty and prior-art research). No root `ROADMAP.md` or `docs/ROADMAP.md` was found at the reviewed `main` ref. Therefore, phase numbering beyond the README's stated Phase 1 must be checked against an authoritative roadmap before being treated as official.

The `azerlang/` directory README lists planned components; it does not contain a lexer implementation.

## 3. Provisional baseline suitable for a first lexer

### 3.1 Source and identifiers

- Source text is Unicode.
- Identifier syntax is provisionally based on Unicode XID_Start and XID_Continue, with underscore explicitly allowed at the start.
- Identifiers are case-sensitive.
- Identifier comparison uses NFC-normalized keys while preserving the exact original source spelling and source span.
- Locale-sensitive lowercasing, case folding, and NFKC normalization are not used.
- Dotted and dotless I characters remain distinct.
- The Unicode data version is not yet formally frozen. Unicode 15.1.0 is the documented implementation candidate because it matches the Python 3.13 UCD baseline; the official data file still needs to be retrieved, checksummed, and pinned.
- The lexer does not invoke Azerbaijani morphological analysis for ordinary identifiers. Morphology is an optional later parser-authorized service.

### 3.2 Token and operator behavior

The lexical model's provisional token contract supplies the following spellings:

| Kind | Spelling |
|---|---|
| PLUS, MINUS, STAR, SLASH, PERCENT | `+`, `-`, `*`, `/`, `%` |
| ASSIGN, EQUAL, NOT_EQUAL | `=`, `==`, `!=` |
| LESS, LESS_EQUAL, GREATER, GREATER_EQUAL | `<`, `<=`, `>`, `>=` |
| ARROW, RANGE, BANG, DOT | `->`, `..`, `!`, `.` |
| COMMA, COLON, SEMICOLON | `,`, `:`, `;` |
| Parentheses | `(`, `)` |
| Braces | `{`, `}` |
| Brackets | `[`, `]` |

Overlapping operators use maximal munch. Unlisted symbolic characters must not be reinterpreted as identifiers.

### 3.3 Keywords and literal words

The current provisional reserved keyword spellings are:

`modul`, `dəyişən`, `sabit`, `funksiya`, `əgər`, `əks`, `halda`, `dövr`, `içində`, `qaytar`, `və`, `ya`, `deyil`.

The lexer emits the words separately. The parser recognizes the two-token phrases `əks halda` and `və ya`. `və` alone is logical AND; `və ya` is logical OR. Keyword recognition is exact and case-sensitive after scanning the complete identifier.

Literal spellings are:
- `doğru` -> BOOLEAN true
- `yanlış` -> BOOLEAN false
- `boş` -> NULL

The built-in type names `Tam`, `Həqiqi`, `Mətn`, and `Məntiqi` are ordinary IDENTIFIER tokens; the type resolver recognizes them in type positions.

### 3.4 Numbers, strings, comments, and layout

The current literal/comment proposal defines:
- ASCII decimal digits for integer literals.
- Decimal floats with digits on both sides of the decimal point, with optional exponent notation.
- A leading sign as a separate PLUS or MINUS token.
- `1..5` as INTEGER, RANGE, INTEGER.
- Malformed numeric-like sequences such as `12abc`, `1e`, and `1.2.3` as lexical errors.
- Double-quoted, single-line strings only in the initial profile.
- Explicit escapes: backslash, quote, newline, carriage return, tab, NUL, and `\\u{...}` Unicode scalar escapes.
- `//` line comments and non-nesting `/* ... */` block comments.
- Spaces, tabs, LF, CRLF, and provisionally bare CR as whitespace.
- Newlines as trivia; semicolons as statement terminators in the current grammar baseline.

Comments separate neighboring lexemes and are omitted from the parser-facing token stream.

## 4. Source locations and error contract

The token oracle defines zero-based Unicode code-point offsets and one-based line/column positions; CRLF counts as one logical line ending. The lexer must preserve the raw source slice and must not replace it with a normalized identifier or decoded string value.

The minimum robustness invariant is:

> Every lexer loop iteration must either consume at least one source code point, emit EOF and stop, or return a controlled fatal result. It must never repeatedly emit an empty token without advancing.

For recoverable errors, the lexer should:
1. emit a structured diagnostic with a stable error code and source span;
2. emit one ERROR token for the malformed construct where the token contract requires it;
3. advance to a deterministic recovery boundary;
4. continue without producing unbounded duplicate diagnostics.

Unknown characters must produce a controlled unexpected-character diagnostic. They must never be passed to identifier scanning unless they satisfy the identifier-start rule.

## 5. Token-oracle audit

The file `benchmarks/azerlang/token_oracle_v1.json` currently contains **80 cases**, IDs AZG-001 through AZG-080. Its status is explicitly:

`provisional_expected_tokenization_not_executed`.

It is an expected-result oracle, not evidence that a lexer exists or passes the tests. The corpus includes expected ERROR tokens and diagnostics, but it has not yet been executed against an implementation.

The oracle's metadata references grammar corpus version 0.5.0. Any later edits must update the dataset metadata and version deliberately rather than silently changing expected outputs.

## 6. Open decisions before implementation

The following points remain unresolved or require explicit confirmation:

1. **Unicode pin:** formally approve Unicode 15.1.0, retrieve the official `DerivedCoreProperties.txt`, record its SHA-256, and generate versioned XID tables.
2. **Identifier security:** define reject/warn behavior for bidi controls, default-ignorables, mixed scripts, and confusables.
3. **Quoted identifiers:** the lexical model lists QUOTED_IDENTIFIER as a candidate, but delimiter and escaping syntax are not selected. The current oracle treats backticks as unexpected characters; do not implement quoted identifiers until the conflict is resolved.
4. **String profile:** the literal/comment document selects double quotes only for the initial profile. Confirm that this supersedes the earlier open question about single versus double quotes.
5. **Bare CR:** confirm whether bare carriage return is accepted as a line ending or diagnosed.
6. **BANG:** `!` is listed as a token, but the current grammar has no unary-expression production for it. Keep it lexically recognized only if this is intentional; otherwise remove it from the token contract.
7. **Recovery details:** verify every malformed-input oracle case has a consistent recovery boundary and does not produce unintended cascaded errors.
8. **Token schema:** finalize whether raw lexeme, decoded literal value, normalized identifier key, trivia references, and diagnostics are represented as separate fields in the implementation API.

## 7. WorldLang comparison: scope boundary

The separate WorldLang experiment is comparative evidence only; its token spellings and behavior do not define AZERLANG. In particular, WorldLang's Azerbaijani false literal `yalan` must not be substituted for AZERLANG's provisional `yanlış`.

The T26 probe demonstrated a no-progress failure in the tested WorldLang lexer: an unrecognized `@` character was routed to identifier scanning, which could return an empty token without advancing. AZERLANG must enforce the progress invariant in Section 4. The WorldLang test clone and its temporary Python compatibility patch are not part of the ANC repository.

## 8. Exit criteria for the lexer-design stage

Before implementing the first lexer:
- resolve or explicitly defer each open decision above;
- freeze the token record and diagnostic schemas;
- confirm the oracle's expected behavior for malformed strings, numbers, comments, and Unicode identifiers;
- add an explicit no-progress regression case;
- record the selected Unicode data version and source checksum.

The first implementation should be a standalone lexer only. Parser, AST, semantic analysis, type system, compiler, runtime, and morphology integration remain out of scope until lexer conformance is measured.

## 9. Related documents

- `research/AZERLANG_LEXICAL_MODEL.md`
- `research/AZERLANG_LITERAL_COMMENT_SPECIFICATION.md`
- `research/AZERLANG_UNICODE_IDENTIFIER_RESEARCH.md`
- `research/AZERLANG_SYNTAX_GRAMMAR_ARCHITECTURE.md`
- `research/AZERLANG_MORPHOLOGY_ENGINE_ARCHITECTURE.md`
- `benchmarks/azerlang/token_oracle_v1.json`
