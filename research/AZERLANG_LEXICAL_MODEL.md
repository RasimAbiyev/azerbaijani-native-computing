# AZERLANG Lexical Model and Tokenization Architecture

**Project:** Azerbaijani Native Computing (ANC)  
**Component:** AZERLANG  
**Document status:** Research proposal; not a final lexical specification  
**Date:** 2026-12-20  
**Phase:** Phase 1 — Prior Art, Literature Review & Novelty Assessment  
**Decision status:** Provisional recommendations; no lexer implementation has started.

## 1. Purpose and scope

This document defines a research-level lexical model for AZERLANG. It focuses on source text, Unicode, identifiers, keywords, literals, comments, whitespace, token boundaries, diagnostics, and the boundary between lexical analysis and the optional morphology provider.

It does not define the complete grammar, settle the final keyword vocabulary, or authorize compiler implementation. The design must support Azerbaijani-native source code while remaining deterministic and practical to implement.

## 2. Design goals

1. Treat Azerbaijani letters as ordinary first-class source characters.
2. Preserve the exact source spelling and source offsets for diagnostics and tooling.
3. Make tokenization deterministic and independent of morphological guesses.
4. Keep identifiers distinct from natural-language morphology unless a grammar position explicitly requests morphological analysis.
5. Define Unicode normalization and identifier equality precisely.
6. Make malformed or suspicious source sequences diagnosable rather than silently rewriting them.
7. Keep the initial lexer small enough to test independently before parser work.

## 3. Unicode and Azerbaijani orthography

AZERLANG source is Unicode text. The standard Azerbaijani Latin alphabet includes characters such as Ə/ə, Ç/ç, Ğ/ğ, I/ı, İ/i, Ö/ö, Ş/ş, and Ü/ü in addition to the basic Latin letters.

The lexer must distinguish the dotted and dotless I characters. In particular, locale-sensitive lowercasing must not be used as a substitute for a language-defined identifier comparison rule. The characters I, İ, i, and ı are not interchangeable.

### Provisional recommendation: NFC for identifiers

Use Unicode NFC as the canonical comparison representation for identifiers, while retaining the original source spelling. Do not use NFKC or locale-sensitive case folding as the default identifier transformation.

Rationale:
- Unicode UAX #31 describes identifier syntax and normalization requirements. It recommends that language specifications define their normalization behavior precisely.
- Unicode UTS #55 recommends NFC-based normalized identifiers for case-sensitive languages and warns that string literal contents should not be silently normalized.
- NFC addresses canonically equivalent character sequences without the broader compatibility transformations of NFKC.
- Case sensitivity avoids accidental merging of distinct Azerbaijani letter forms and names.

The compiler should therefore maintain:
- source spelling: exact code-point sequence in the file;
- normalized identifier key: NFC form used for symbol lookup;
- source span: offsets into the original source buffer.

This policy needs explicit tests using composed and decomposed forms of Azerbaijani letters. It must never normalize string literal contents. See `research/AZERLANG_UNICODE_IDENTIFIER_RESEARCH.md` for the Python 3.13/UCD 15.1.0 compatibility analysis and the recommended pinned XID-table strategy.

Python 3.13 does not expose direct `unicodedata.isxidstart()` or `unicodedata.isxidcontinue()` functions. The implementation must not infer XID membership from general categories alone. A version-pinned XID range table derived from Unicode 15.1.0 `DerivedCoreProperties.txt` is the preferred reproducible route, subject to final version approval.

## 4. Identifier model

### 4.1 Candidate lexical rule

Use Unicode XID_Start and XID_Continue as the initial basis, following UAX #31, with underscore explicitly allowed as an identifier-start character.

Conceptually:

- identifier-start: underscore or a Unicode XID_Start character;
- identifier-continue: Unicode XID_Continue character;
- identifier: one start character followed by zero or more continue characters.

Digits are permitted after the first character, not as the first character. Combining marks are accepted only where allowed by XID_Continue. Punctuation, whitespace, and invisible formatting controls are not accepted as ordinary identifier characters unless a narrowly specified exception is justified.

The Unicode data version must be pinned in the language/toolchain specification so compiler releases do not silently change identifier acceptance.

### 4.2 Case sensitivity

Identifiers are provisionally case-sensitive. NFC-normalized forms are compared, but no lowercase or uppercase conversion is applied.

Examples:
- ad and Ad are distinct identifiers.
- I, İ, i, and ı remain distinct.
- Canonically equivalent spellings normalize to the same identifier key.

### 4.3 Quoted identifiers

A future quoted-identifier form may permit reserved words or unusual names to be used as identifiers. The exact delimiter and escaping rules are not selected in this document. Quoted identifiers must still have a well-defined normalization and symbol-equality policy.

## 5. Keywords and names

Keywords should be recognized after scanning an identifier-shaped lexeme and applying the specified identifier normalization. Keyword matching is exact and case-sensitive.

The lexer should not perform Azerbaijani morphological analysis to recognize keywords. A keyword is a reserved spelling, not a stem plus an inferred suffix.

The language should maintain separate categories for:
- reserved keywords;
- built-in type names;
- built-in function names;
- ordinary user identifiers;
- quoted identifiers.

Whether built-in names are truly reserved or merely predeclared symbols remains a language-design question.

## 6. Token inventory for an initial lexer

The following is a candidate token inventory, not a final syntax decision.

| Group | Candidate token kinds | Notes |
|---|---|---|
| Names | IDENTIFIER, QUOTED_IDENTIFIER | Unicode-aware; morphology off by default |
| Keywords | KEYWORD | Exact reserved spellings |
| Literals | INTEGER, FLOAT, STRING, BOOLEAN, NULL | Exact forms and escape rules remain to be specified |
| Operators | PLUS, MINUS, STAR, SLASH, PERCENT, ASSIGN, EQUAL, NOT_EQUAL, LESS, LESS_EQUAL, GREATER, GREATER_EQUAL, ARROW, RANGE, BANG | Exact spellings below; longest-match rule |
| Delimiters | LPAREN, RPAREN, LBRACE, RBRACE, LBRACKET, RBRACKET, COMMA, COLON, SEMICOLON, DOT | Explicit statement terminator |
| Layout | NEWLINE, INDENT, DEDENT or explicit separators | Depends on syntax direction |
| Special | EOF, ERROR | Required for robust diagnostics |

The lexer should use maximal munch (longest valid token) for overlapping operators. For example, a two-character comparison operator must be recognized before its one-character prefix.

## 7. Numeric literals

The initial numeric grammar should be deliberately conservative:
- decimal integers;
- decimal floating-point literals;
- optional exponent notation only if specified;
- no locale-dependent decimal comma;
- no implicit digit grouping.

A numeric token must not absorb adjacent identifier characters. A sequence such as a digit followed immediately by letters should produce a clear lexical error or a defined split, not an implementation-dependent result.

Hexadecimal, binary, octal, digit separators, suffixes, and arbitrary-precision behavior remain open decisions. They should not be added without test cases and explicit grammar rules.

## 8. String literals

The initial design should support at least one quoted string form with explicit escape rules. The final specification must decide:
- single versus double quotes;
- multiline string support;
- escape sequences;
- raw strings;
- interpolation;
- treatment of invalid Unicode escape sequences.

String contents are data. They must preserve their source-decoded value according to the specified escape rules and must not be subjected to identifier normalization or morphological analysis.

Unterminated strings must produce a diagnostic with the opening delimiter's source position.

## 9. Comments and whitespace

A minimal initial design can use:
- spaces and horizontal tabs as token separators;
- line endings recognized consistently across LF and CRLF input;
- one line-comment form;
- an optional block-comment form only if nested or non-nested behavior is explicitly specified.

Comments should be discarded by the parser-facing token stream but retained as trivia by tooling if formatter, IDE, or source-preserving transformations are planned.

The language must decide whether newlines are significant. Two viable directions are:
- explicit statement terminators, with newlines treated as whitespace;
- newline-sensitive statements, with NEWLINE tokens and a defined continuation rule.

Indentation-sensitive syntax introduces INDENT/DEDENT state and should not be selected casually. For an initial compiler, explicit block delimiters or explicit statement separators may reduce lexer state and parser ambiguity. This is a trade-off, not a final choice.

## 10. Lexer and morphology boundary

The lexer must not call the morphology provider for every identifier. It should emit an ordinary IDENTIFIER token with its exact spelling and normalized lookup key.

Morphological analysis may be requested later only when the parser enters a grammar position explicitly declared morphology-aware. This follows the provisional staged architecture in AZERLANG_MORPHOLOGY_ENGINE_ARCHITECTURE.md:

1. Lexer identifies token class and source span.
2. Parser determines whether the grammar position permits morphology.
3. Morphology provider returns zero or more candidate analyses.
4. Parser or a later constraint pass evaluates candidates.
5. Unresolved ambiguity is reported; provider ordering is not treated as semantic precedence.

This prevents ordinary names such as dəyişən or kitabın from being reinterpreted as inflected natural-language expressions without grammatical authorization.

## 11. Source positions and diagnostics

Every token should carry:
- token kind;
- source start and end offsets;
- line and column information, or enough data to compute it;
- original source slice;
- normalized identifier key when applicable;
- leading/trailing trivia references if retained.

The implementation must define whether columns count Unicode code points, UTF-16 code units, or display cells. A practical compiler-internal choice is Unicode code-point offsets, with adapters for editor protocols that use UTF-16 positions.

Diagnostics should identify:
- invalid or unsupported code points;
- malformed identifiers;
- suspicious invisible characters;
- malformed numeric literals;
- unterminated strings/comments;
- invalid escape sequences;
- unexpected characters.

The lexer should recover after an error where possible, emitting ERROR tokens and continuing to find later diagnostics.

## 12. Security and source-integrity considerations

Unicode identifiers create risks beyond basic character recognition. The language should test for visually confusable characters, bidirectional controls, default-ignorable code points, and mixed-script identifiers.

A confusable-character warning policy may be useful, but visual similarity must not silently change identifier identity. Bidirectional controls and invisible formatting characters should be rejected or surfaced explicitly in source code unless a carefully justified exception is specified.

The compiler should preserve raw source and never rewrite identifiers invisibly. Any warning or normalization behavior must be reproducible across platforms.

## 13. Conformance test plan

Before implementation is accepted, create a lexer test corpus covering:

1. All Azerbaijani Latin letters in upper- and lowercase.
2. Dotted/dotless I distinctions.
3. NFC and decomposed spellings of Ə/ə and other relevant characters.
4. Valid and invalid XID_Start/XID_Continue boundaries.
5. Underscore and digit placement.
6. Case-sensitive keyword matching.
7. Reserved-word collisions and quoted identifiers.
8. Longest-match operator pairs.
9. Decimal, floating-point, exponent, and malformed numeric cases.
10. String escapes, multiline behavior, and unterminated strings.
11. LF, CRLF, tabs, spaces, comments, and end-of-file behavior.
12. Invisible controls, bidi controls, and confusable-script warnings.
13. Exact source spans for non-ASCII characters.
14. Identifier tokens that resemble inflected Azerbaijani words, verifying that no morphology provider is called during ordinary lexing.

Tests should assert token kinds, exact source spans, normalized identifier keys, diagnostics, and deterministic output. A passing test suite establishes conformance to the specified lexer rules only; it does not establish language usability or linguistic validity.

## 14. Current decision record

**Provisional recommendations**
- Unicode source text with XID-based identifiers.
- NFC-normalized, case-sensitive identifier comparison.
- Exact preservation of original source spelling.
- No automatic case folding or morphology analysis in the lexer.
- Longest-match operator recognition.
- Explicit source spans and recoverable lexical errors.
- Morphology invoked only by parser-authorized grammar positions.

**Open decisions**
- Exact keyword vocabulary and whether built-ins are reserved.
- Quoted-identifier syntax.
- String delimiters, escapes, interpolation, and multiline behavior.
- Significant newlines versus explicit statement terminators.
- Block-comment support and nesting.
- Numeric literal extensions.
- Pinned Unicode version and exact security-warning policy.

**Not implemented**
- No lexer code, token enum, parser, compiler, or runtime has been created by this research note.

## 15. References

1. Unicode Consortium. Unicode Standard Annex #31, *Unicode Identifiers and Syntax*, Version 18.0.0 (2026). https://www.unicode.org/reports/tr31/
2. Unicode Consortium. Unicode Standard Annex #15, *Unicode Normalization Forms*, Version 18.0.0 (2026). https://www.unicode.org/standard/reports/tr15/
3. Unicode Consortium. Unicode Technical Standard #55, *Unicode Source Code Handling*. https://www.unicode.org/standard/reports/tr55/
4. Python Language Reference, *Lexical Analysis*, for a mature example of XID-based identifier rules and lexical normalization. https://docs.python.org/3/reference/lexical_analysis.html

These references provide general Unicode and lexer design guidance. They do not determine AZERLANG's language-specific syntax.

## 14. Provisional token contract aligned with the grammar draft

The following mapping resolves the immediate inventory gaps found during grammar validation. It is a provisional contract for research consistency, not a frozen language specification.

### 14.1 Exact punctuation and operator spellings

| Token kind | Spelling |
|---|---|
| PLUS | `+` |
| MINUS | `-` |
| STAR | `*` |
| SLASH | `/` |
| PERCENT | `%` |
| ASSIGN | `=` |
| EQUAL | `==` |
| NOT_EQUAL | `!=` |
| LESS | `<` |
| LESS_EQUAL | `<=` |
| GREATER | `>` |
| GREATER_EQUAL | `>=` |
| ARROW | `->` |
| RANGE | `..` |
| BANG | `!` |
| DOT | `.` |
| COMMA | `,` |
| COLON | `:` |
| SEMICOLON | `;` |
| LPAREN / RPAREN | `(` / `) ` |
| LBRACE / RBRACE | `{` / `}` |
| LBRACKET / RBRACKET | `[` / `]` |

Apply maximal munch to overlapping spellings: `==` before `=`, `!=` before `!`, `<=` before `<`, `>=` before `>`, `->` before `-`, and `..` before `.`. The two-character tokens are distinct; a lone dot remains DOT.

The initial grammar does not include compound assignments, increment/decrement, bitwise operators, or symbolic logical operators. BANG (`!`) remains a recognized lexical token but has no unary-expression production in this grammar revision; `!=` remains NOT_EQUAL. Other unlisted symbolic operators must not be accepted accidentally.

### 14.2 Reserved keyword inventory

The following exact, case-sensitive spellings are KEYWORD tokens in the current provisional inventory:

| Spelling | Role |
|---|---|
| `modul` | Module declaration |
| `dəyişən` | Mutable declaration |
| `sabit` | Constant declaration |
| `funksiya` | Function declaration |
| `əgər` | Conditional |
| `əks` | First token of alternative-branch phrase |
| `halda` | Second token of alternative-branch phrase |
| `dövr` | Loop |
| `içində` | Loop-header marker |
| `qaytar` | Return |
| `və` | Logical AND |
| `ya` | Second token of logical OR phrase |
| `deyil` | Unary logical negation in the current provisional grammar |

The lexer emits each word as an individual KEYWORD token. The parser recognizes `əks` followed by `halda`, and `və` followed by `ya`, as two-token productions. Whitespace and comments may occur between these tokens because trivia is skipped by the parser-facing token stream. No morphology or fuzzy matching is involved.

The spelling `və` is a single AND operator. The sequence `və ya` is OR. The grammar must use these exact token sequences; `ya` alone has no logical-operator meaning.

### 14.3 Boolean and null literal spellings

| Spelling | Token kind | Value |
|---|---|---|
| `doğru` | BOOLEAN | `true` |
| `yanlış` | BOOLEAN | `false` |
| `boş` | NULL | `null` |

These spellings are recognized as dedicated literal token kinds, not generic KEYWORD tokens. The parser consumes the corresponding literal kinds in primary expressions.
 
### 14.4 Built-in type names

The initial policy is to tokenize `Tam`, `Həqiqi`, `Mətn`, and `Məntiqi` as ordinary IDENTIFIER tokens. The type resolver recognizes them as predeclared built-in type symbols in type positions. This avoids adding type names to the reserved-keyword set and leaves room for user-defined type names subject to scope and shadowing rules, which remain to be specified.

### 14.5 Layout and trivia

The grammar baseline uses braces and semicolons. NEWLINE is trivia, not a statement terminator; INDENT and DEDENT are not emitted. Spaces, tabs, and line endings separate tokens. Comments are trivia and cannot fuse adjacent word tokens into one token. The exact comment delimiters remain open, but comment contents must not alter keyword matching or operator recognition.

### 14.6 Lexical boundary examples

- `vəya` is one IDENTIFIER, not the two-token phrase `və ya`.
- `və /*comment*/ ya` is the two-keyword sequence if block comments are later adopted; otherwise the example is invalid under the selected comment policy.
- `əks halda` is two KEYWORD tokens, not one phrase token.
- `a..b` yields IDENTIFIER, RANGE, IDENTIFIER.
- `a.b` yields IDENTIFIER, DOT, IDENTIFIER.
- `a...b` yields IDENTIFIER, RANGE, DOT, IDENTIFIER under maximal munch.
- Built-in type names are identifiers and are resolved by the type environment, not keyword tokenization.

## 15. Remaining lexical decisions

This alignment does not settle quoted identifiers, comment delimiters, exact numeric grammar, string escapes, multiline strings, Unicode security-warning policy, or whether `deyil` is retained alongside `!`. These remain explicit open decisions. The grammar and corpus must not claim those features are finalized.

## 16. Literal and comment profile

The detailed provisional rules for numeric literals, string delimiters and escapes, line/block comments, whitespace, and lexical recovery are specified in `research/AZERLANG_LITERAL_COMMENT_SPECIFICATION.md`. That document is authoritative for this narrow topic until its decisions are reviewed. The rules remain provisional and have not been implemented or executed.

## 17. Expected tokenization oracle

The provisional expected token streams for the current 75-case lexical/grammar corpus are recorded in `benchmarks/azerlang/token_oracle_v1.json`. Each token records kind, raw lexeme, zero-based Unicode code-point offsets, and one-based line/column coordinates. Trivia is omitted from the parser-facing stream, and every case ends with EOF. This oracle is a specification artifact; it is not lexer output and has not been executed against an implementation.
