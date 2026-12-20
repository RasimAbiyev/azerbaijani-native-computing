# AZERLANG Token Oracle — Initial Desk Audit

**Date:** 2026-12-20  
**Status:** Documentation review only; no lexer execution

## Scope

Reviewed the expected tokenization artifact against the lexical and literal/comment proposals. The oracle now covers 61 corpus cases (corpus v0.2.1), with raw lexemes, token kinds, code-point offsets, one-based line/column coordinates, EOF, and provisional lexical diagnostics.

## Correction made

Added AZG-061 for `1.2.3`. The initial oracle-generation pass did not explicitly distinguish a malformed repeated-decimal numeric sequence from a valid FLOAT followed by DOT and INTEGER. The corpus now requires a lexical error for this numeric-like sequence, and the oracle contains one ERROR token with LEX_MALFORMED_NUMBER.

## Remaining audit items

1. Manually verify every token span against source code points, especially Azerbaijani letters and decomposed Unicode sequences.
2. Confirm the pinned Unicode version and whether the implementation's XID tables match it.
3. Decide whether malformed numeric recovery should consume through a semicolon, line ending, or narrower lexical boundary in all contexts.
4. Confirm how a raw newline in a string should recover: the current proposal emits an error for the string prefix and resumes at the next line; a later quote may therefore produce another diagnostic.
5. Add explicit cases for Boolean and null literals, every operator pair, CRLF/bare-CR positions, comment-separated keyword phrases, invalid Unicode escapes, and unterminated strings at EOF.
6. Decide whether a lossless trivia channel is required for formatting and source-to-source tools.

## Conclusion

The token oracle is now a useful review target, but it is not yet a validated conformance oracle. Do not implement the lexer by treating this file as infallible. Resolve the listed audit items, then build a small independent lexer prototype and compare actual output against a reviewed oracle.
