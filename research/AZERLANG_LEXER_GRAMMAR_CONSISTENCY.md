# AZERLANG Lexer–Grammar Consistency Revision

**Project:** Azerbaijani Native Computing (ANC)  
**Component:** AZERLANG  
**Date:** 2026-12-20  
**Status:** Provisional specification alignment; not an implementation report  
**Phase:** Phase 1 — Prior Art, Literature Review & Novelty Assessment

## 1. Purpose

This revision reconciles the token inventory in the lexical model with terminals used by the preliminary EBNF and the 45-case grammar corpus. It resolves several documentation-level mismatches by defining a provisional token contract. It does not freeze the language specification or authorize lexer/parser implementation.

## 2. Documents aligned

- `research/AZERLANG_LEXICAL_MODEL.md` — expanded token inventory and exact candidate spellings.
- `research/AZERLANG_SYNTAX_GRAMMAR_ARCHITECTURE.md` — module placement, logical operator productions, and lexer contract cross-reference.
- `benchmarks/azerlang/grammar_validation_cases.json` — updated to v0.1.1 with four formerly pending lexical cases resolved and NFC collision classified as a semantic diagnostic.
- `benchmarks/README.md` — benchmark index.

## 3. Provisional token decisions

### Operators and punctuation

The grammar now has explicit candidate tokens for arithmetic operators, assignment/equality, comparisons, unary bang, arrow, range, delimiters, and semicolon. The range operator `..` is distinct from DOT. Maximal munch resolves overlapping spellings such as `==`/ `=`, `->`/ `-`, and `..`/ `.`.

Compound assignment, increment/decrement, bitwise operators, and symbolic logical operators are not part of the current grammar baseline.

### Reserved words

The exact candidate keyword set includes module, declaration, function, conditional, alternative branch, loop, return, logical-word operators, and Boolean/null-like literals. Keywords are case-sensitive and are emitted as individual KEYWORD tokens.

The two-word constructs are sequences:
- `əks halda` → KEYWORD(`əks`), KEYWORD(`halda`)
- `və ya` → KEYWORD(`və`), KEYWORD(`ya`)

Logical AND is the single keyword `və`. The identifier `vəya` is not the two-token phrase.

### Built-in types

`Tam`, `Həqiqi`, `Mətn`, and `Məntiqi` are provisionally ordinary IDENTIFIER tokens resolved by the type environment in type positions. This keeps type names out of the reserved-word set. Shadowing and namespace rules remain open.

### Layout

The baseline uses braces and semicolons. Newlines are trivia; INDENT/DEDENT are not emitted. Comments remain trivia, but their delimiters and nesting behavior are not finalized.

### Module placement

The grammar now allows at most one optional module declaration, and only as the first declaration in a source file. This is expressed in the Program production rather than left solely as an informal semantic note.

## 4. Corpus revision

Corpus version 0.1.1 retains 45 cases. Four cases previously marked lexical-policy-pending are now accepted under the provisional token contract: logical word operators, range token, module keyword, and built-in type-name tokenization.

The NFC-equivalent identifier case is classified as syntactically parseable but requiring a semantic duplicate-symbol error in the same scope. Quoted identifiers remain deferred.

Current annotation counts:
- Accepted syntax: 29
- Rejected syntax: 14
- Semantic error expected after parsing: 1
- Deferred design case: 1

These counts are corpus annotations, not parser execution results or accuracy metrics.

## 5. Remaining inconsistencies and open decisions

1. The lexical model still needs exact numeric-literal grammar and string escape rules.
2. Comment delimiters and nested-comment behavior are not selected.
3. Quoted identifiers remain undefined and are excluded from the accepted grammar.
4. The EBNF uses human-readable terminal spellings in places; a future machine-readable grammar should reference named token kinds consistently.
5. `deyil` and `!` are both provisionally accepted unary negation forms; the project should decide whether both are desirable.
6. Loop endpoint inclusivity, step behavior, and iterator protocol remain undefined.
7. The function-type production and qualified type-name semantics need further review.
8. The scope of module declarations and multi-file import behavior are not specified beyond the single-file header rule.

## 6. Verification limits

The GitHub files were updated as documentation artifacts. No lexer, parser, corpus runner, or compiler exists yet, so no tokenization or parse execution was performed. The updated corpus remains a human-review dataset.

## 7. Recommended next step

Conduct a focused **literal and comment lexical specification**: define integer/float forms, string quoting and escapes, line/block comments, and malformed-token recovery. Then convert the EBNF terminal references to a consistent named-token grammar and review all 45 cases again. AST design should follow only after this grammar/lexer contract is stable.
