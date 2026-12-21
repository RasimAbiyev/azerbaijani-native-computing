# Additional Turkish-Language Programming Prior-Art Screening

**Phase:** 1 — Prior Art Review  
**Status:** Preliminary source/documentation screening; not a complete execution audit  
**Date:** 2026-12-21

This note records three additional Turkish-language programming projects identified during discovery: Sigun, Kavun, and FEYZ. These are relevant analogues for language design methodology, but they are not Azerbaijani-language projects. Their existence does not establish direct Azerbaijani prior art.

## 1. Sigun

**Repository:** https://github.com/berkinozturk/Turkish-Programming-Language  
**License reported by GitHub repository metadata:** Apache-2.0  
**Default branch inspected:** `main`

### Evidence inspected
- `README.md`
- `src/lcalc.flex`
- `src/ycalc.cup`
- `src/Main.java`
- Repository tree, including generated Java class files and bundled JFlex/CUP jars.

### Architecture
Sigun is a Turkish-syntax language implemented in Java using:
- JFlex lexical specification.
- Java CUP LALR parser specification.
- Syntax-directed semantic actions that construct custom expression/instruction objects.
- A Java interpreter that executes the resulting instruction representation.

This is a more explicit lexer/parser/AST-like architecture than a keyword substitution layer. The implementation contains expression and instruction interfaces/classes, and the parser creates corresponding objects.

### Language scope
The grammar includes arithmetic and boolean expressions, assignments, conditionals, while/for/foreach loops, functions, return, list operations, input/output, and program start/end constructs. Turkish phrase forms are used directly in productions, e.g. `olduğu sürece`, `içindeki her ... değeri için`, and `... ile ... işi`.

### Limitations visible in inspected sources
- The identifier regular expression is ASCII-only: `[A-Za-z_][A-Za-z_0-9]*`. Thus Turkish letters such as ğ, ş, ı, İ, ö, ü, ç are not accepted as identifier characters by this rule, despite Turkish keywords being supported.
- The inspected runtime stores variables in a `HashMap<String,Object>` and performs dynamic runtime checks; no static type checker was identified in the inspected source.
- Numeric operator implementations are integer-oriented in the inspected code.
- No Unicode normalization or identifier-confusable policy was identified.
- Repository contains generated/binary artifacts. The source was inspected, but a clean build and test run were not performed.

### Relevance to AZERLANG
Sigun is useful prior art for a natural-language-like grammar built with generated lexer/parser tools and syntax-directed translation. AZERLANG's differentiation cannot rest on having a dedicated lexer/parser alone. It must be grounded in Azerbaijani linguistic requirements, semantics, static analysis, formal properties, or measured evaluation.

## 2. Kavun

**Repository:** https://github.com/DemieroX/kavun  
**License:** MIT  
**Default branch inspected:** `main`  
**Version banner in inspected interpreter:** V0.65

### Evidence inspected
- `README.md`
- `interpreter/interpreter.py`
- Example programs and repository tree.

### Architecture
Kavun is a beginner-oriented Turkish-like interpreted language. The inspected implementation is a Python interpreter with:
- A line-oriented interpreter loop.
- Regular-expression recognition of statements and block headers.
- A custom environment/frame stack for variables and function calls.
- Explicit handling of `bitir`, conditionals, loops, functions, break/continue and return.
- Expression translation for Turkish comparison/logical words, followed by Python `ast.parse`, AST transformation, compilation, and `eval`.

The language supports spoken-language-like forms such as `eşittir`, `küçüktür`, `büyüktür`, `ise`, `yoksa`, `iken`, `için`, `ile ... işi`, and postfix `yaz`.

### Limitations visible in inspected sources
- Statement and block parsing is substantially line/regex driven rather than implemented as a complete independent grammar with a dedicated lexer and parser.
- Expressions are ultimately parsed and executed using Python's AST/compiler/evaluation machinery. The language therefore inherits important Python expression semantics and is not an independent VM.
- The implementation's `eval` call evaluates compiled Python expressions using a variable mapping; the inspection did not establish a sandbox or capability isolation. Do not treat untrusted Kavun programs as safely sandboxed.
- No static type checker was identified in the inspected implementation.
- The README and interpreter were inspected; no test suite was executed.

### Relevance to AZERLANG
Kavun is useful as a contrast between a natural-language-like surface syntax and a Python-hosted interpreter. It reinforces the need to distinguish a language's surface syntax from the parser, semantic model, and execution engine beneath it.

## 3. FEYZ

**Repository:** https://github.com/feyzlang/feyz  
**Discovery evidence:** GitHub repository search result and project README excerpt surfaced by GitHub search.

FEYZ describes itself as a Turkish programming language with Turkish keywords and syntax. Its public project description indicates a C++ implementation, brace-delimited blocks, optional semicolons, variables, arithmetic, comparisons, logical operations, conditionals, loops, functions, and type casting. The surfaced feature table describes a dynamic language and marks lists/arrays, modules, object-oriented features, and parts of error handling as unavailable or planned.

### Evidence limits
The repository API redirected during this inspection and the raw source could not be reliably fetched. Therefore this is a documentation-level screening only, not a verified source audit. Claims about parser internals, runtime behavior, Unicode, and actual feature completeness remain unverified.

### Relevance to AZERLANG
FEYZ should remain in the discovery inventory as Turkish-keyword language prior art. Do not use it for detailed architecture comparisons until the repository source and current revision are directly inspected.

## 4. AzLang: website/compiler documentation mismatch

Two different evidence sets have now been inspected:

1. The AzLang website repository describes the language as Azerbaijani-syntax, type-safe, and built with a custom AST, transpiler, validator, and compiler components.
2. The compiler repository's inspected documentation examples use English keywords such as `const`, `var`, `enum`, `op`, `if`, and `else`. Its frontend documentation describes a tokenizer, indentation handling, parser, AST, and semantic validation.

This is an unresolved documentation/source discrepancy. Possible explanations include an unfinished Azerbaijani syntax layer, an older/newer project snapshot, a website that is ahead of the compiler source, or an inaccurate website description. The available evidence does not establish which explanation is correct.

Before making a definitive statement about AzLang's current syntax, obtain a reproducible release/commit and verify the actual compiler behavior against Azerbaijani source examples. The website's marketing description must not be treated as proof of implemented syntax.

## 5. Comparative summary

| Project | Surface language | Frontend evidence | Execution model | Static typing evidence | Evidence level |
|---|---|---|---|---|---|
| Sigun | Turkish, phrase-oriented | JFlex + CUP LALR grammar; custom instruction/expression objects | Java interpreter | Not identified in inspected source | Source files inspected; not built |
| Kavun | Turkish-like, spoken-language style | Regex/line parser; Python AST for expressions | Python-hosted interpreter with custom environment | Not identified in inspected source | Interpreter source inspected; not executed |
| FEYZ | Turkish keywords | C++ project; detailed frontend not verified | Project describes compiled execution | Dynamic language described | README/search excerpt only |
| AzLang | Website claims Azerbaijani syntax; compiler docs inspected use English keywords | Custom tokenizer/parser/AST documented | Compiler backend documented | Website/docs claim type safety and validation | Contradictory snapshots; needs end-to-end verification |

## 6. Consequences for ANC

1. Add Sigun and Kavun to the Turkish-language prior-art comparison set.
2. Keep FEYZ as a discovery lead, not as a fully audited system.
3. Do not equate natural-language-like syntax with morphology-aware semantics.
4. Do not equate a custom AST with a static type system or formally specified semantics.
5. Keep Nasimi as the directly relevant Azerbaijani language-layer comparator.
6. Resolve AzLang's website/compiler discrepancy before making claims about the current Azerbaijani syntax implementation.
7. Continue systematic literature and repository discovery; this screening is not sufficient to close Phase 1.

## References

- Sigun: https://github.com/berkinozturk/Turkish-Programming-Language
- Sigun grammar wiki: https://github.com/berkinozturk/Turkish-Programming-Language/wiki
- Kavun: https://github.com/DemieroX/kavun
- FEYZ: https://github.com/feyzlang/feyz
- AzLang website repository: https://github.com/AzLangProgramingLanguage/website
- AzLang compiler repository: https://github.com/AzLangProgramingLanguage/AzLang
