# AZERLANG Literal and Comment Lexical Specification

**Project:** Azerbaijani Native Computing (ANC)  
**Component:** AZERLANG  
**Date:** 2026-12-20  
**Status:** Provisional lexical design; requires language and native-speaker review  
**Phase:** Phase 1 — Prior Art, Literature Review & Novelty Assessment

## 1. Scope

This document specifies a conservative first-pass representation for numeric literals, string literals, comments, and lexical recovery. It supplements `research/AZERLANG_LEXICAL_MODEL.md` and its provisional token contract. It does not define runtime numeric ranges, string-library APIs, interpolation, or a complete compiler.

## 2. Numeric literals

### 2.1 Decimal integers

The initial integer form is a non-empty sequence of ASCII decimal digits:

`INTEGER ::= DIGIT+`

`DIGIT ::= "0" | "1" | ... | "9"`

Leading zeroes are permitted and have ordinary base-10 meaning. Underscore separators, radix prefixes, suffixes, locale-specific digits, and implicit octal interpretation are excluded from this initial profile. The runtime's integer width and overflow behavior are semantic/runtime decisions and remain open.

### 2.2 Decimal floating-point literals

The initial floating-point form requires digits on both sides of a decimal point:

`FLOAT ::= DIGIT+ "." DIGIT+ [ EXPONENT ] | DIGIT+ EXPONENT`

`EXPONENT ::= ("e" | "E") [ "+" | "-" ] DIGIT+`

Examples: `0.5`, `12.0`, `6.02e23`, `1.5E-3`.

A leading sign is not part of the literal token; unary PLUS or MINUS is parsed separately. The forms `.5` and `1.` are not valid floating-point literals in this profile.

### 2.3 Interaction with the range operator

The lexer must recognize `1..5` as INTEGER(`1`), RANGE(`..`), INTEGER(`5`), not as a malformed float. A decimal point begins a FLOAT only when it is followed by a decimal digit and is not the first dot of a RANGE token. Maximal munch and explicit lookahead must be applied consistently.

### 2.4 Malformed numeric sequences

A numeric token immediately followed by an identifier-start character, or a malformed exponent, must produce a lexical diagnostic rather than silently splitting into unrelated tokens. Examples include `12abc`, `1e`, `1e+`, and `1.2.3`. Recovery should consume the malformed numeric-like sequence up to a safe token boundary and emit one ERROR token where practical.

The exact numeric magnitude limits, IEEE-754 behavior, NaN/infinity spellings, and integer overflow policy are outside lexical scope.

## 3. String literals

### 3.1 Delimiter and line policy

The initial string form uses double quotes only. A string is single-line: an unescaped line ending before the closing quote is an error. Single-quoted strings, raw strings, triple-quoted strings, interpolation, and multiline strings are deferred.

The string token's decoded value is distinct from its raw source slice. The lexer must retain source spans and must not apply NFC normalization, case conversion, or morphological analysis to string contents.

### 3.2 Escape sequences

The provisional escape set is:

| Source spelling | Decoded value |
|---|---|
| `\\\\` | Backslash |
| `\\"` | Double quote |
| `\\n` | Line feed |
| `\\r` | Carriage return |
| `\\t` | Horizontal tab |
| `\\0` | NUL |
| `\\u{H...}` | Unicode scalar value, 1–6 hexadecimal digits |

A Unicode escape must denote a valid Unicode scalar value: U+0000 through U+10FFFF, excluding surrogate code points U+D800–U+DFFF. Empty, overlong, malformed, out-of-range, or surrogate escapes are errors. Unknown escapes are errors; the lexer must not silently drop the backslash or preserve an ambiguous interpretation. If EOF occurs immediately after an escape introducer (`\\`), emit `LEX_INCOMPLETE_ESCAPE`; the diagnostic range covers the backslash through EOF, while the single ERROR token covers the complete unterminated string.

The treatment of NUL in downstream APIs and source-generation tools requires explicit safety review even though the escape is lexically representable.

### 3.3 Invalid strings

An unterminated string, invalid escape, incomplete escape at EOF, or raw line ending inside a string emits one lexical diagnostic and one ERROR token. For an incomplete escape, the diagnostic points to the trailing backslash; the ERROR token spans the whole string from its opening quote to EOF. For other string failures, the diagnostic points to the opening quote and, where applicable, the offending escape or line ending.

## 4. Comments and whitespace

### 4.1 Line comments

The line-comment delimiter is `//`. It begins a comment extending to, but not including, the next line ending or end of file. The line ending is then processed as ordinary whitespace/trivia.

### 4.2 Block comments

The block-comment delimiters are `/*` and `*/`. Block comments are non-nesting in the initial profile. The first subsequent `*/` closes the comment. A nested `/*` inside a block comment has no nesting effect.

An unterminated block comment emits a diagnostic at its opening delimiter and an ERROR token. Nested block comments are deferred rather than interpreted inconsistently.

### 4.3 Token separation

Comments are trivia and always separate the tokens on either side; they do not concatenate lexemes. Thus `ad/* note */soyad` is two identifier tokens, not one. Comments may occur between the words in a two-keyword phrase, so `əks /* note */ halda` is equivalent at the parser-token level to the two adjacent keyword tokens.

The comment openers take precedence over the slash operator when the next character is `/` or `*`. A standalone `/` remains SLASH.

### 4.4 Newlines and whitespace

Spaces, horizontal tabs, LF, and CRLF are accepted as whitespace/trivia. A CRLF pair is one logical line ending for line/column diagnostics while raw source offsets continue to refer to the original source buffer. Bare CR handling should be normalized consistently or diagnosed; the initial recommendation is to accept bare CR as a line ending for robust cross-platform source handling.

Newlines do not terminate statements. Semicolons remain mandatory according to the current grammar baseline.

## 5. Error recovery and source spans

The lexer should continue after a malformed literal or comment when a safe synchronization point exists. It should:
1. Emit a structured diagnostic with an error code and source span.
2. Emit an ERROR token covering the malformed construct, where token-stream recovery requires one.
3. Resume at a deterministic boundary, normally the next line ending for malformed single-line strings/numbers, or end of file for an unterminated block comment.
4. Avoid emitting cascades of secondary errors for the same malformed source sequence.

Every token and diagnostic retains offsets into the original source. Decoded string values and normalized identifier keys must never replace the raw source slice.

## 6. Provisional conformance cases

The accompanying grammar validation corpus is extended with lexical boundary examples for integers, floats, exponents, range adjacency, malformed numeric sequences, string escapes, invalid strings, line comments, block comments, slash division, and comment token separation. These are expected outcomes from this proposal, not execution results.

## 7. Open decisions

- Integer width, overflow behavior, and arbitrary-precision policy.
- Floating-point runtime representation and precision.
- Whether to add numeric separators or non-decimal radix prefixes.
- Whether to retain the NUL escape.
- Whether to support raw, interpolated, single-quoted, or multiline strings.
- Whether block comments should ever nest.
- Whether bare CR is accepted in all source modes.
- Whether diagnostics use byte, code-point, or editor-specific columns at API boundaries.

## 8. Implementation status

No lexer implementation or automated lexical test runner exists. The rules are provisional documentation intended to make later implementation and review deterministic. Native-speaker and independent language-design review remain outstanding.
