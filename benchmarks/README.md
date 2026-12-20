# Benchmarks

Evaluation datasets, metrics, and benchmarks for ANC components.

## AZERLANG

### Preliminary grammar validation corpus

File: `azerlang/grammar_validation_cases.json`

- Version: 0.2.0
- 60 preliminary syntax, lexical, literal, and comment cases aligned to the provisional lexer/grammar contract.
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
