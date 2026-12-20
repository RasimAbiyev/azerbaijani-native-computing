# Benchmarks

Evaluation datasets, metrics, and benchmarks for ANC components.

## AZERLANG

### Preliminary grammar validation corpus

File: `azerlang/grammar_validation_cases.json`

- Version: 0.1.1
- 45 preliminary syntax and policy cases, aligned to the provisional lexer/grammar token contract.
- Covers declarations, functions, assignments, control flow, expressions, precedence, calls, indexing, Unicode identifiers, and malformed input.
- Includes explicit pending cases for unresolved lexer and syntax decisions.
- Not an executable parser test suite or gold-standard dataset.
- Requires grammar review before parser implementation.
