# AZERLANG Syntax and Grammar Architecture

**Project:** Azerbaijani Native Computing (ANC)  
**Component:** AZERLANG  
**Document status:** Preliminary grammar research and design proposal; not a final language specification  
**Date:** 2026-12-20  
**Phase:** Phase 1 — Prior Art, Literature Review & Novelty Assessment  
**Decision status:** Conventional-core / hybrid direction remains provisional. No parser or compiler implementation is authorized by this document.

## 1. Purpose

This document advances AZERLANG research from lexical modeling to a preliminary syntactic architecture. It defines candidate grammar boundaries, compares conventional Azerbaijani-flavored syntax with morphology-aware alternatives, and provides an initial EBNF sketch that can be reviewed and tested before any parser implementation.

The grammar is deliberately small. It covers modules, declarations, functions, blocks, assignments, calls, expressions, conditionals, loops, and returns. It does not attempt to specify classes, generics, exceptions, concurrency, macros, pattern matching, or a complete standard library.

All Azerbaijani keywords and type names shown below are candidates. Their final spelling, reservation policy, and terminology require review by Azerbaijani-speaking programmers and language specialists.

## 2. Constraints inherited from earlier research

The syntax proposal must remain consistent with the existing AZERLANG lexical model:

- Source is Unicode; Azerbaijani letters are first-class.
- Identifiers are provisionally case-sensitive and NFC-normalized for comparison while preserving original source spelling.
- Dotted and dotless I remain distinct; locale-sensitive case folding is not used.
- Keywords are exact, case-sensitive reserved spellings, not stems recognized through morphological analysis.
- The lexer emits ordinary identifier tokens. Morphological analysis is not a general-purpose identifier-tokenization mechanism.
- Source spans and diagnostics must preserve original source positions.
- The lexer has candidate support for braces, parentheses, brackets, commas, colons, dots, operators, literals, and special tokens. The precise token inventory remains open.

The morphology-engine research also recommends a provider-neutral interface, preservation of multiple analyses, and morphology queries only at grammar-authorized positions. The parser must never select the first analyzer result merely because it appears first.

## 3. Syntax architecture options

### A — Conventional Azerbaijani-flavored syntax

A conventional grammar uses Azerbaijani keywords and readable labels but familiar programming-language structures: explicit declarations, parentheses for conditions and calls, braces for blocks, explicit operators, and conventional expression precedence.

**Advantages**
- Predictable parsing and relatively small grammar surface.
- Easy separation between lexer, parser, AST construction, and semantic analysis.
- Does not require a morphological analyzer to compile ordinary programs.
- Provides a clean baseline for usability and performance experiments.
- Makes examples and diagnostics easier to compare with established programming languages.

**Limitations**
- Linguistic integration may be largely lexical if no other Azerbaijani-specific design decisions are made.
- It does not, by itself, investigate how grammatical case or inflection might contribute to program structure.

### B — Morphology-aware syntax

A morphology-aware grammar allows inflectional features such as grammatical case, person, number, or mood to influence argument roles or syntactic interpretation.

**Potential research value**
- Makes Azerbaijani morphology a formal part of the language design rather than merely translating keywords.
- Creates testable questions about ambiguity, parsing, type constraints, and diagnostics.
- Could permit alternative argument orders when grammatical marking identifies semantic roles.

**Risks**
- Morphological ambiguity and analyzer coverage become part of compiler correctness.
- Error messages may be harder to explain when multiple morphological and syntactic analyses interact.
- The language becomes more dependent on dialect scope, lexical resources, and analyzer versions.
- The idea of using Turkic morphology and case marking in programming syntax is not new in itself: Kip is direct prior art for Turkish case/mood syntax and type-directed disambiguation. Any AZERLANG contribution must be narrower and demonstrated against that work.

### C — Hybrid syntax with a conventional semantic core

A hybrid design keeps one explicit conventional grammar as the semantic foundation. A limited optional morphology-aware surface form may be explored later for a carefully selected construct. Both surface forms must lower to exactly the same core AST and type rules.

**Advantages**
- Retains a dependable baseline that works without morphology.
- Makes controlled A/B experiments possible.
- Allows experimental syntax to be enabled, disabled, or replaced without changing core semantics.
- Limits the impact of analyzer errors and ambiguity.

**Risks**
- Two forms for the same construct increase documentation and testing costs.
- The boundary can become inconsistent if the two forms acquire different semantics.
- A hybrid wrapper is not a novelty claim; its value must be demonstrated through measurable usability, ambiguity, or engineering outcomes.

### Provisional direction

Continue investigating **C**, with **A as the mandatory baseline**. Do not implement B as the default grammar. No final decision is made. Before a morphology-aware construct is admitted, it must have:
1. a clearly stated linguistic motivation;
2. a formal mapping to an existing core construct;
3. a defined ambiguity and error policy;
4. a reproducible comparison against the explicit form; and
5. evidence that it improves a meaningful outcome without unacceptable complexity.

## 4. Block and statement policy

For the first grammar study, use explicit brace-delimited blocks and semicolon-terminated statements.

Example shape:

```text
funksiya hesabla(a: Tam, b: Tam) -> Tam {
    dəyişən nəticə: Tam = a + b;
    qaytar nəticə;
}
```

This is a candidate illustration, not accepted syntax.

Reasons for the initial choice:
- Braces make block boundaries explicit and avoid committing the lexer to indentation-sensitive INDENT/DEDENT state.
- Semicolons give statements an unambiguous terminator and allow newlines to remain ordinary whitespace.
- The lexer/parser boundary remains simpler while syntax is under review.
- A later study may compare newline-sensitive syntax, but it should not be mixed into the first grammar without a clear requirement.

The grammar should permit comments between tokens, but comments do not terminate statements. Line-comment and block-comment spelling remains a lexical decision. The grammar below treats comments and whitespace as lexer trivia.

## 5. Candidate keyword inventory

| Purpose | Candidate spelling | Status |
|---|---|---|
| Mutable declaration | `dəyişən` | Provisional |
| Immutable declaration | `sabit` | Provisional |
| Function declaration | `funksiya` | Provisional |
| Conditional | `əgər` | Provisional |
| Alternative branch | `əks halda` | Provisional two-keyword phrase |
| Loop | `dövr` | Provisional |
| Membership/range source | `içində` | Provisional |
| Return | `qaytar` | Provisional |
| Boolean true/false | `doğru`, `yanlış` | Provisional |
| Null-like value | `boş` | Provisional |

The lexer emits `əks` and `halda` as two separate KEYWORD tokens. The parser combines them in the relevant production; whitespace and comments remain trivia and do not create a phrase token.

Candidate primitive type names might include `Tam`, `Həqiqi`, `Mətn`, and `Məntiqi`. They are not fixed here. A decision is needed on whether built-in types are reserved keywords or predeclared identifiers.

## 6. Preliminary EBNF

### 6.1 Notation

The following is a readable EBNF-like notation, not yet a claim of strict ISO/IEC 14977 conformance.

- `::=` means “is defined as”.
- `|` means alternative.
- `{ X }` means zero or more repetitions.
- `[ X ]` means optional.
- Quoted strings denote exact terminal spellings.
- Uppercase names such as `IDENTIFIER` and `INTEGER` are token kinds emitted by the lexer.
- `EOF` is the end-of-file token.

The grammar is token-oriented: Unicode identifier and literal internals belong to the lexical specification, not these productions.

### 6.2 Program and declarations

```ebnf
Program              ::= [ ModuleDeclaration ] { TopLevelDeclaration } EOF ;

TopLevelDeclaration  ::= FunctionDeclaration
                       | VariableDeclaration
                       | ConstantDeclaration ;

ModuleDeclaration    ::= "modul" IDENTIFIER ";" ;

VariableDeclaration  ::= "dəyişən" IDENTIFIER
                         [ ":" TypeExpression ]
                         [ "=" Expression ] ";" ;

ConstantDeclaration  ::= "sabit" IDENTIFIER
                         [ ":" TypeExpression ]
                         "=" Expression ";" ;

TypeExpression       ::= QualifiedTypeName
                       | FunctionType ;

QualifiedTypeName    ::= IDENTIFIER { "." IDENTIFIER } ;

FunctionType         ::= "(" [ TypeList ] ")" "->" TypeExpression ;

TypeList             ::= TypeExpression { "," TypeExpression } ;
```

The module declaration is optional and, when present, must be the first and only module declaration in a source file. This is encoded syntactically by placing the optional ModuleDeclaration before the repeated TopLevelDeclaration production.

A variable declaration may omit an initializer only when an explicit type is present; this is a semantic constraint to formalize. A constant must have an initializer syntactically.

### 6.3 Functions and parameters

```ebnf
FunctionDeclaration  ::= "funksiya" IDENTIFIER
                         "(" [ ParameterList ] ")"
                         [ "->" TypeExpression ]
                         Block ;

ParameterList        ::= Parameter { "," Parameter } ;

Parameter            ::= IDENTIFIER ":" TypeExpression
                         [ "=" Expression ] ;
```

The initial design requires parameter type annotations. Default parameter expressions are included as a candidate feature but can be removed from the minimum viable grammar if they complicate evaluation order or overload resolution. Function overloading, variadic parameters, named arguments, and generic parameters are outside this draft.

### 6.4 Blocks and statements

```ebnf
Block                ::= "{" { Statement } "}" ;

Statement            ::= VariableDeclaration
                       | ConstantDeclaration
                       | AssignmentStatement
                       | ReturnStatement
                       | IfStatement
                       | LoopStatement
                       | ExpressionStatement
                       | Block ;

AssignmentStatement  ::= AssignmentTarget "=" Expression ";" ;

AssignmentTarget     ::= IDENTIFIER
                         { "." IDENTIFIER
                         | "[" Expression "]" } ;

ReturnStatement      ::= "qaytar" [ Expression ] ";" ;

ExpressionStatement  ::= Expression ";" ;
```

The grammar allows nested blocks. Whether arbitrary standalone blocks have a practical scoping meaning must be specified in the semantic model. Assignment targets are intentionally limited to identifiers and simple member/index chains; mutability, member existence, and index validity are semantic checks.

### 6.5 Conditional and loop statements

```ebnf
IfStatement          ::= "əgər" "(" Expression ")" Block
                         [ "əks" "halda" ( Block | IfStatement ) ] ;

LoopStatement        ::= "dövr" "(" IDENTIFIER "içində"
                         Expression ".." Expression ")" Block ;
```

The loop form is only a placeholder for a bounded range iteration. It does not yet decide whether the upper bound is inclusive, whether a step is supported, whether ranges can be general iterables, or how loop variables are scoped. Those decisions must be made before the grammar is frozen.

An alternative candidate is an iterator-oriented form such as `dövr (element içində kolleksiya)`. The two should not be combined until the language defines one coherent iteration model.

### 6.6 Expressions and precedence

```ebnf
Expression           ::= LogicalOrExpression ;

LogicalOrExpression  ::= LogicalAndExpression
                         { "və ya" LogicalAndExpression } ;

LogicalAndExpression ::= EqualityExpression
                         { "və" EqualityExpression } ;

EqualityExpression   ::= ComparisonExpression
                         { ( "==" | "!=" ) ComparisonExpression } ;

ComparisonExpression ::= AdditiveExpression
                         [ ( "<" | "<=" | ">" | ">=" )
                           AdditiveExpression ] ;

AdditiveExpression   ::= MultiplicativeExpression
                         { ( "+" | "-" ) MultiplicativeExpression } ;

MultiplicativeExpression
                     ::= UnaryExpression
                         { ( "*" | "/" | "%" ) UnaryExpression } ;

UnaryExpression      ::= ( MINUS | PLUS | KEYWORD("deyil") ) UnaryExpression
                       | PostfixExpression ;

PostfixExpression    ::= PrimaryExpression
                         { CallSuffix
                         | MemberSuffix
                         | IndexSuffix } ;

CallSuffix           ::= "(" [ ArgumentList ] ")" ;
MemberSuffix         ::= "." IDENTIFIER ;
IndexSuffix          ::= "[" Expression "]" ;

ArgumentList         ::= Expression { "," Expression } ;

PrimaryExpression    ::= IDENTIFIER
                       | INTEGER
                       | FLOAT
                       | STRING
                       | "doğru"
                       | "yanlış"
                       | "boş"
                       | "(" Expression ")" ;
```

The precedence levels above are conventional and provisional. They define:
1. postfix calls, member access, and indexing;
2. unary operators;
3. multiplication/division/remainder;
4. addition/subtraction;
5. comparisons;
6. equality;
7. logical AND;
8. logical OR.

Comparison chaining is intentionally not admitted by this grammar: a comparison expression contains at most one comparison operator. Whether chained comparisons should be supported must be a deliberate language decision rather than an accidental parser behavior.

Assignment is a statement in this draft, not an expression. This avoids implicit assignment values and assignment chaining at the initial stage.

The initial grammar selects the Azerbaijani word `deyil` for unary logical negation. The `!` spelling remains a lexical BANG token for maximal-munch compatibility and possible future reconsideration, but it is not a unary operator in this grammar version. The `!=` spelling remains the inequality operator. This is a provisional language-design decision, not a claim of native-speaker validation.

## 7. Worked syntax examples

The following examples illustrate the candidate grammar only.

### Variable and constant declarations

```text
sabit limit: Tam = 10;
dəyişən say: Tam = 0;
```

### Function

```text
funksiya cəmlə(a: Tam, b: Tam) -> Tam {
    qaytar a + b;
}
```

### Conditional

```text
əgər (say < limit) {
    say = say + 1;
} əks halda {
    say = 0;
}
```

### Loop

```text
dövr (i içində 0..10) {
    çap(i);
}
```

The `çap` call is illustrative; it is not declared as a built-in function by this document.

## 8. Morphology-aware extension boundary

The conventional grammar must remain valid without a morphology provider. A future morphology-aware extension should be introduced only in a grammar-authorized location, such as an explicitly marked argument-list form, rather than by analyzing all identifiers.

Any extension must obey these rules:

1. Preserve the original source token and span.
2. Preserve all viable morphological analyses until syntax and semantic constraints can evaluate them.
3. Do not use analyzer ranking or output order as a substitute for a language rule.
4. If zero analyses remain, report an explicit morphology-related diagnostic and a fallback policy.
5. If multiple interpretations remain, report ambiguity rather than silently choosing one.
6. Define how the morphology-aware form lowers to the same AST node as its conventional equivalent.
7. Keep compilation reproducible offline; a remote morphology service must not be mandatory.
8. Record analyzer/provider identity and version in reproducibility metadata when analyzer output affects compilation.

A future experiment may compare a conventional call such as `funksiyaAdı(arg1, arg2)` with one carefully designed case-marked argument form. No concrete case-marked grammar is selected in this document. Kip must be included in the comparison, and no broad novelty claim is permitted.

## 9. Grammar and parser risks

### 9.1 Keyword collisions

A candidate keyword may also be a valid Azerbaijani identifier. The language must decide whether keywords are fully reserved, context-sensitive, or escapable through quoted identifiers. The lexical model currently favors exact reserved spellings; this draft assumes reserved keywords for simplicity.

### 9.2 Newline and semicolon behavior

This grammar assumes semicolons terminate statements and newlines are whitespace. A later change to automatic semicolon insertion would affect lexer and parser behavior and must be specified with concrete continuation examples.

### 9.3 Assignment and expression ambiguity

Assignment is excluded from the expression grammar. The parser can distinguish an assignment after parsing a valid assignment target and seeing the assignment token. Expression statements must be restricted semantically or syntactically to useful expression forms; this draft does not intend to make every literal a meaningful standalone statement.

### 9.4 Type syntax and declaration semantics

The type grammar is intentionally minimal. It does not define nullable types, union types, generic types, tuples, records, arrays, or inference rules. The syntax for types should not be expanded until the type-system research has established the required concepts.

### 9.5 Error recovery

The parser should synchronize at semicolons and closing braces where possible, while preserving source spans and avoiding cascades of misleading errors. Recovery strategy is an implementation concern to test after the grammar stabilizes; it is not fully specified here.

### 9.6 Grammar formalism

EBNF is suitable for communicating the initial language structure. It does not itself select a parser algorithm. If the implementation later uses PEG, ordered choice must be documented because PEG choice is prioritized rather than the unordered alternative used by conventional context-free grammar notation. The grammar must not be copied from EBNF to PEG mechanically without checking that the recognized language remains the intended one.

## 10. Open decisions

The following questions remain open and should be resolved through small, explicit design studies:

1. Are statement terminators always semicolons, or should newline-sensitive syntax be evaluated?
2. Are braces the preferred block delimiters?
3. Are built-in types reserved keywords or predeclared identifiers?
4. Should logical operators use Azerbaijani words, symbols, or both?
5. Should `dəyişən` and `sabit` be the final declaration terms?
6. Should a module declaration be mandatory, optional, or inferred from the file?
7. Should functions require explicit return types in the first language version?
8. What is the exact range and iterator model for loops?
9. Should expression statements be restricted to calls?
10. What is the quoted-identifier syntax and how does it escape reserved words?
11. What is the minimum type system required for a coherent first grammar?
12. Which single morphology-aware construct, if any, merits an isolated experiment?

## 11. Validation plan before parser implementation

The next research iteration should not begin with parser code. First, create a small grammar test corpus containing:

- valid and invalid declarations;
- functions with zero, one, and multiple parameters;
- nested blocks;
- conditional branches and nested `əks halda`;
- loop boundaries and malformed loop headers;
- every operator precedence boundary;
- chained comparisons that must be rejected;
- calls, member access, and indexing;
- assignment versus equality;
- keyword-like and Unicode identifiers;
- NFC-equivalent identifier spellings;
- strings and comments around token boundaries;
- missing semicolons, braces, parentheses, and expressions.

For each example, record the expected token sequence, parse success/failure, and expected structural shape. Once the grammar and test corpus agree, the next stage can define AST node types and semantic constraints.

## 12. Research references

1. Kuhn, M. “A summary of the ISO EBNF notation.” University of Cambridge. Explains the role of ISO/IEC 14977 EBNF and the variation among grammar notations. https://www.cl.cam.ac.uk/~mgk25/iso-ebnf.html
2. Ford, B. “Parsing Expression Grammars: A Recognition-Based Syntactic Foundation.” 2004. Introduces PEG as a recognition-based alternative using prioritized choice. https://bford.info/pub/lang/peg.pdf
3. RFC 8610, Appendix A. “Parsing Expression Grammars.” Summarizes the distinction between generative BNF-style grammars and PEG prioritized choice. https://www.rfc-editor.org/rfc/rfc8610.html
4. KIP project and research paper. Direct prior art for Turkish morphosyntactic programming, case/mood, and type-directed disambiguation. https://github.com/kip-dili/kip and https://joomy.korkutblech.com/papers/kip.pdf
5. AZERLANG internal research: `AZERLANG_DESIGN_OPTIONS.md`, `AZERLANG_MORPHOLOGY_ENGINE_ARCHITECTURE.md`, and `AZERLANG_LEXICAL_MODEL.md`.

## 13. Current conclusion

A conventional Azerbaijani-flavored grammar is the necessary baseline. A hybrid architecture remains a reasonable research direction because it can preserve that baseline while allowing a constrained morphology-aware experiment. This is a provisional engineering judgment, not an empirical result or a novelty claim.

The EBNF above is a first reviewable draft, not a frozen specification. No lexer, parser, AST, compiler, or runtime implementation has been started as a result of this document.

**Recommended next research task:** define the AZERLANG AST and semantic model against this grammar, but only after reviewing the open syntax decisions and creating the grammar validation corpus.

## 14. Lexer contract cross-reference

The provisional token contract is recorded in `research/AZERLANG_LEXICAL_MODEL.md`, section 14. The current grammar assumes:
- Exact, case-sensitive KEYWORD tokens for all reserved words.
- `əks` + `halda` as two keyword tokens.
- `və` as logical AND and `və` + `ya` as logical OR.
- `modul` as an optional first declaration in a source file.
- `..` as one RANGE token, distinct from DOT.
- `->` as one ARROW token.
- `Tam`, `Həqiqi`, `Mətn`, and `Məntiqi` as IDENTIFIER tokens resolved as predeclared types in type positions.
- Semicolons as explicit statement terminators; newlines are trivia.
- No INDENT/DEDENT tokens in this grammar baseline.

The EBNF's quoted terminal notation remains a readable shorthand for these token kinds. A future machine-readable grammar should name token kinds explicitly and must be generated from one authoritative terminal inventory.
