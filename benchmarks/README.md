# Benchmarks

Evaluation datasets, metrics, and benchmarks for ANC components.

## AZERLANG

### Preliminary grammar validation corpus

File: `azerlang/grammar_validation_cases.json`

- Version: 0.5.0
- 80 preliminary syntax, lexical, literal, comment, and Unicode identifier cases aligned to the provisional lexer/grammar contract.
- Covers declarations, functions, assignments, control flow, expressions, precedence, calls, indexing, Unicode identifiers, numeric and string literals, comments, and malformed input.
- Includes explicit pending cases for unresolved lexer and syntax decisions.
- Not an executable parser test suite or gold-standard dataset.
- Requires grammar review before parser implementation.

### Literal and comment specification

File: `../research/AZERLANG_LITERAL_COMMENT_SPECIFICATION.md`

- Defines decimal integer and floating-point forms, exponent notation, and range-operator disambiguation.
- Defines double-quoted single-line strings and a conservative escape set.
- Defines `//` line comments and non-nested `/* ... */` block comments.
- Documents lexical error recovery and source-span requirements.
- All rules remain provisional and unimplemented.

### Expected tokenization oracle

File: `azerlang/token_oracle_v1.json`

- Contains expected token streams for all 78 cases in grammar validation corpus v0.4.0.
- Records token kinds, lexemes, source spans, line/column positions, decoded string values, and lexical diagnostics.
- Uses Unicode code-point offsets and one-based line/column coordinates.
- Specification oracle only; not produced by or verified against a lexer implementation.

### Unicode identifier research

File: `../research/AZERLANG_UNICODE_IDENTIFIER_RESEARCH.md`

- Documents the Python 3.13 / Unicode 15.1.0 baseline and XID-property implementation options.
- Records Azerbaijani alphabet and dotted/dotless-I test coverage.
- Proposes a pinned Unicode property table; identifier policy remains provisional.
