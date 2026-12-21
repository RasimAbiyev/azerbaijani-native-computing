# AzLang Source Code Audit

**Project:** Azerbaijani Native Computing (ANC)  
**Component:** AZERLANG  
**Research phase:** Phase 1 — Prior Art Review  
**Status:** Preliminary source-code inspection  
**Repository:** https://github.com/AzLangProgramingLanguage/AzLang  
**Inspected branch:** main  
**Inspected version metadata:** 0.1.1  
**Repository license file:** GNU General Public License, Version 2

## 1. Scope

This audit examines the visible Rust workspace, tokenizer, parser, validator, transpiler, compiler configuration, tests, documentation, and license. It is a static source inspection; the project was not built or executed as part of this audit. CI success and runtime behavior are therefore not asserted.

## 2. Architecture

The repository is organized as a Rust workspace with separate components for:

- Tokenizer
- Parser and AST
- Semantic validator and type model
- Transpiler
- Compiler
- CLI
- File-system and logging support
- Standard-library submodule

The project therefore has a recognizable compiler frontend/backend structure.

## 3. Lexer and identifiers

The tokenizer uses Rust character iteration and `char::is_alphanumeric()` together with underscore handling when reading words. This can accept many Unicode letters, including Azerbaijani characters, but it is not by itself a complete Unicode identifier specification.

The inspected implementation does not establish explicit NFC normalization or Unicode XID_Start/XID_Continue compliance. A deliberate policy for mixed-script confusables was also not established.

The fallback path from token dispatch to word reading appears capable of making no input progress for some unsupported characters. This should be verified with a focused regression test before making stronger claims about runtime impact.

## 4. Keyword system

The inspected keyword mapping uses English-language forms, including:

- `var`, `const`
- `op`
- `if`, `elif`, `else`
- `while`, `loop`
- `return`, `break`, `continue`
- `true`, `false`
- `and`, `or`

The repository therefore demonstrates a compiler associated with the Azerbaijani ecosystem, but the inspected keyword system is not an Azerbaijani-native keyword grammar.

## 5. Parser and AST

A dedicated parser crate contains separate modules for expressions, declarations, identifiers, functions, and related syntax. The parser produces statement/expression structures and function contracts.

This confirms that AzLang is more than a keyword substitution table or a simple source-to-source text replacement tool.

## 6. Type system and semantic validation

The shared type model includes integer, natural, big integer, low integer, float, boolean, character, string, array, function, void, and related types.

The validator implements selected type inference and compatibility checks. However, the inspected source also contains incomplete paths and explicit TODOs. Examples include:

- Return-expression validation without a complete function return-type check.
- Assignment compatibility logic that is commented out in the inspected path.
- Unimplemented statement cases handled with `todo!`.
- Incomplete propagation of function parameters into a validated function AST.

These are source-level observations, not a complete defect inventory.

## 7. Backend and execution target

The documentation describes emitting FASM assembly and producing a standalone ELF executable. The example uses external assembly stubs through a link directive.

The inspected transpiler source contains incomplete branches, including TODOs for variable references and other AST constructs. The module transpilation function was observed returning an empty string in the inspected version.

Accordingly, the documented native-code target should be treated as the project's stated design, not as proof that every language construct is currently implemented.

## 8. Tests and CI

The repository includes tokenizer, parser, validator, and compiler test infrastructure, along with a GitHub Actions workflow. The tests were not executed during this audit. The inspected transpiler test file contains a substantial number of commented-out tests.

No claim is made here that the full test suite passes.

## 9. License

The repository contains the GNU General Public License, Version 2. Reuse, modification, and redistribution of source code must comply with the applicable GPL-2.0 terms. ANC should avoid copying implementation code unless the project explicitly accepts those obligations.

## 10. Implications for AZERLANG

AzLang is direct prior art for an Azerbaijani-associated programming-language/compiler project. Its current inspected keyword system is English, and the source inspection does not establish a morphology-aware Azerbaijani grammar.

AZERLANG should independently specify:

1. Unicode identifier and normalization rules.
2. Azerbaijani-native keywords and grammar.
3. AST and semantic invariants.
4. Complete static type-checking rules.
5. Function and control-flow semantics.
6. Backend requirements and supported language subset.
7. Reproducible tests for every claimed language feature.

The comparison must remain evidence-based. The existence of AzLang does not prove or disprove the novelty of the broader ANC architecture.

## 11. Conclusion

AzLang is important prior art because it provides a Rust-based compiler architecture and an implementation associated with the Azerbaijani language ecosystem. The inspected version uses English keywords and contains incomplete compiler paths. It should be included in the ANC comparison matrix, while its code should not be treated as an implementation template.

## References

- AzLang repository: https://github.com/AzLangProgramingLanguage/AzLang
- GNU GPL Version 2: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
