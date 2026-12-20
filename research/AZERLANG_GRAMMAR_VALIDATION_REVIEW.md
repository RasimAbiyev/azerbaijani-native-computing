# AZERLANG Grammar Validation Corpus — Initial Review

**Project:** Azerbaijani Native Computing (ANC)  
**Component:** AZERLANG  
**Date:** 2026-12-20  
**Status:** Initial desk review; no parser implementation or execution results  
**Corpus:** `benchmarks/azerlang/grammar_validation_cases.json` (v0.1.0)

## 1. Purpose

The first grammar validation corpus translates the preliminary EBNF into concrete source examples and expected outcomes. It is a design-review artifact, not an executable parser suite, gold standard, or evidence that AZERLANG currently parses programs.

## 2. Corpus inventory

The corpus contains 45 cases:

| Expected category | Count |
|---|---:|
| Accepted syntax or accepted with semantic warning | 25 |
| Rejected syntax | 14 |
| Lexical/design decision pending or conflict | 6 |
| **Total** | **45** |

Coverage includes:
- Empty source and module declarations.
- Mutable and constant declarations.
- Functions and typed parameters.
- Assignment targets and equality.
- Conditional branches and else-if.
- Range-loop headers.
- Operator precedence and comparison chaining.
- Calls, member access, and indexing.
- Missing delimiters and statement terminators.
- Azerbaijani Unicode identifiers and NFC collisions.
- Reserved words, quoted identifiers, string preservation, and lexer dependencies.

Counts describe annotations in the corpus only. They are not parser pass rates.

## 3. Findings that require grammar/lexer reconciliation

### 3.1 Missing lexical terminals

The syntax draft uses `modul` and the range operator `..`, but the lexical inventory does not explicitly list either. Add them to the candidate token inventory or revise the grammar.

### 3.2 Logical word operators

The grammar uses `və` and `və ya` as logical operators. The lexer must define whether these are reserved keyword tokens, sequences of keyword tokens, or ordinary identifiers interpreted contextually. Multi-word operator handling must not depend on whitespace normalization or morphology.

### 3.3 Type-name classification

The grammar treats type names as `IDENTIFIER`, while the lexical model leaves built-in types as either reserved words or predeclared symbols. Choose one consistent rule. A practical baseline is to tokenize type names as identifiers and resolve built-ins in the symbol/type environment, unless there is a strong reason to reserve them.

### 3.4 NFC-equivalent declarations

The lexical model proposes NFC-normalized identifier keys. Therefore two differently encoded spellings that normalize to the same key must not silently create distinct symbols in the same scope. The expected result is a duplicate-declaration diagnostic during semantic analysis, while source spelling remains preserved.

### 3.5 Quoted identifiers

Quoted-identifier syntax is not defined. The backtick example is marked deferred and must not be treated as accepted syntax until delimiters, escapes, normalization, and reserved-word interaction are specified.

### 3.6 Comparison and expression statements

The grammar rejects chained comparisons by design. It also syntactically admits literal expression statements such as `42;`. The language should either restrict expression statements to side-effecting/call forms or retain the grammar and issue a semantic diagnostic for expressions whose value is discarded.

### 3.7 Loop semantics

The range-loop syntax is only a placeholder. The grammar and semantic model still need to define inclusive/exclusive endpoints, step behavior, iteration variable scope, and whether general iterables are supported.

## 4. Test design limitations

- The corpus contains source snippets and expected structural summaries, not exact token streams.
- The AST shapes are descriptive labels, not a formal AST schema.
- Some examples rely on candidate built-ins or type names whose declarations are not part of this corpus.
- No native-speaker review, independent grammar review, parser execution, or automated validation has been performed.
- The corpus does not cover modules across multiple files, imports, declarations nested in modules, function overloading, generic types, classes, or error recovery in depth.

## 5. Recommended corrections before AST design

1. Reconcile the lexical token inventory with every terminal used by the EBNF.
2. Decide how multi-word logical operators are tokenized.
3. Decide whether type names are reserved tokens or predeclared identifiers.
4. Define duplicate declaration behavior for NFC-equivalent identifiers.
5. Decide whether expression statements are limited to calls.
6. Specify range-loop endpoint and step semantics.
7. Defer quoted identifiers until a complete lexical rule exists.
8. Review every expected accept/reject annotation against a single revised grammar version.

## 6. Current conclusion

The corpus makes the grammar review concrete and has exposed several specification gaps that were less visible in the EBNF alone. The next step should be a grammar/lexer consistency revision, not parser implementation or AST finalization.

No AZERLANG lexer, parser, AST, compiler, or runtime has been implemented. No performance, correctness, or usability result is claimed.
