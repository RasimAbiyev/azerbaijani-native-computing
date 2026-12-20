# Benchmarks

Evaluation datasets, metrics, and benchmarks for ANC components.

## AZERLANG

### Preliminary grammar validation corpus

File: `azerlang/grammar_validation_cases.json`

- Version: 0.3.0
- 75 preliminary syntax, lexical, literal, and comment cases aligned to the provisional lexer/grammar contract.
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

- Contains expected token streams for all 75 cases in grammar validation corpus v0.3.0.
- Records token kinds, lexemes, source spans, line/column positions, decoded string values, and lexical diagnostics.
- Uses Unicode code-point offsets and one-based line/column coordinates.
- Specification oracle only; not produced by or verified against a lexer implementation.
