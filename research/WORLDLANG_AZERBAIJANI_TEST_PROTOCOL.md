# WorldLang Azerbaijani Pack — Runtime Verification Protocol

**Date prepared:** 2026-12-21  
**Target under test:** `ZiadRabea/WorldLang`  
**Purpose:** Verify whether the repository's Azerbaijani keyword pack works end-to-end, and characterize exact-match keyword behavior. This document is a test plan; no runtime results are claimed here.

## 1. Evidence inspected before test design

The repository README identifies WorldLang as a Python interpreter and documents the REPL entry point as `python bin/World.py`. It lists Azerbaijani among 31 supported languages and says that basic interpreter execution requires Python 3.12+; optional AI-based language detection requires additional packages.

Inspected files:
- `README.md`
- `bin/run.py`
- `bin/Lexer.py`
- `bin/Parser.py`
- `bin/Interpreter.py`
- `bin/KWLoader.py`
- `bin/setlang.py`
- `bin/Tokens.py`
- `data/Azerbaijani_KW.json`
- `bin/examples/factorial.world`
- `bin/examples/factorial_Arabic.world`

The repository has English and Arabic factorial examples at those paths. No Azerbaijani factorial example was found at the corresponding expected filename. The existence of the Azerbaijani keyword JSON is verified; successful execution is not.

## 2. Execution constraints

Run tests in a disposable clone and isolated Python environment. Do not install optional AI, speech, hardware, or generative-AI dependencies for the basic interpreter test. The README states that `requests` is sufficient for the basic interpreter, while automatic language detection requires additional dependencies.

For deterministic Azerbaijani tests, explicitly select the language pack using the project's documented language-selection mechanism rather than relying on automatic language detection. The inspected `setlang.py` reads `wlanguage` from the process environment. Confirm the exact expected language identifier from the repository's language-selection code before running; the JSON filename is `Azerbaijani_KW.json`, but the runtime's identifier convention must be verified.

Do not modify the upstream project during testing. Record:
- commit SHA tested;
- Python version and OS;
- exact command and environment;
- stdout, stderr, exit status;
- whether the failure is lexical, syntactic, runtime, or dependency-related.

## 3. Minimal positive tests

The following snippets are proposed test inputs, not verified working programs. They use the spellings found in the Azerbaijani keyword pack.

### T01 — Output built-in

```text
çap_et("Salam")
```

Expected: successful parse and output of the string.  
Purpose: check whether the localized output built-in is callable and correctly registered.

### T02 — Variable assignment and arithmetic

```text
dəyişən x = 2 + 3
çap_et(x)
```

Expected: output representing numeric value 5.  
Purpose: check variable declaration mapping, assignment grammar, arithmetic, and built-in call resolution.

### T03 — Conditional and boolean operator

```text
əgər 2 == 2 və 3 > 1 et
    çap_et("doğru")
yoxsa
    çap_et("yanlış")
son
```

Expected: the true branch executes.  
Purpose: verify conditional delimiters and boolean keyword handling. Adjust only if the actual parser's documented grammar requires a different form; record any adjustment.

### T04 — Function and return

```text
funksiya ikiqat(x)
    qaytar x * 2
son
çap_et(ikiqat(4))
```

Expected: output representing 8.  
Purpose: verify function declaration, return, call, and scope.

### T05 — Loop control

Construct a minimal loop using the documented Azerbaijani forms for loop syntax, then test `qır` and `davam_et` separately.  
Expected: control flow matches the corresponding English program.  
Purpose: check keyword registration and interpreter semantics for loop control.

## 4. Negative and boundary tests

| ID | Input condition | Question |
|---|---|---|
| N01 | Replace `əgər` with an unknown spelling | Is an unknown keyword rejected with a clear syntax error? |
| N02 | Use a suffixed form such as `əgərim` in keyword position | Is it treated as an identifier, rejected, or accepted by another rule? |
| N03 | Use Azerbaijani letters in an ordinary identifier, e.g. `dəyişən şəhər = "Bakı"` | Are Unicode identifiers preserved correctly? |
| N04 | Compare composed and decomposed Unicode spellings of the same visible word | Is Unicode normalization performed, or are code-point sequences compared literally? |
| N05 | Change keyword capitalization | Is keyword matching case-sensitive? |
| N06 | Put a keyword-like string inside a quoted string or comment | Is it kept as literal/comment text rather than tokenized as a keyword? |
| N07 | Use an identifier whose spelling equals a localized keyword | Is the reserved-word policy consistent and documented? |

For N02, the inspected lexer classifies a token as a keyword only when its complete identifier string equals an item in the keyword list. Unless another source transformation applies, a suffixed form is therefore not automatically equivalent to the base keyword. Verify this by execution rather than assuming the outcome.

## 5. Differential baseline

For every positive test, create semantically equivalent English and Azerbaijani programs. Where supported, also include Arabic as an existing non-English comparison. Compare:
- parse success/failure;
- final value and observable output;
- runtime errors;
- source locations in diagnostics;
- behavior of built-ins;
- translation round-trip behavior, if the translator supports the construct.

A passing syntax test alone does not establish morphology-aware parsing. The test must distinguish exact keyword substitution from productive morphological analysis.

## 6. Morphology-specific probes

The initial probes should be deliberately narrow and reviewed by an Azerbaijani linguist. Do not invent inflected forms and treat them as valid language syntax without agreement on the intended grammar.

For each selected keyword, define:
1. canonical form;
2. any accepted inflected forms, with grammatical explanation;
3. forms that must remain ordinary identifiers;
4. expected token sequence;
5. expected AST;
6. expected diagnostic for unsupported forms.

The baseline expectation from the inspected lexer is exact-string keyword matching. A morphology-aware AZERLANG prototype should be compared against that baseline using a gold set with expert-reviewed labels.

## 7. Reporting template

| Field | Value |
|---|---|
| WorldLang commit SHA | |
| Python version | |
| OS | |
| Language identifier selected | |
| Test ID | |
| Input | |
| Expected result | |
| Actual result | |
| Exit status | |
| Failure layer | lexical / parser / runtime / dependency / none |
| Notes | |

## 8. Interpretation rules

- A passing T01–T04 set would demonstrate basic execution of selected Azerbaijani constructs, not full language support.
- A failure may be caused by the runtime setup or an incorrect language identifier; isolate these before attributing it to the language pack.
- Exact-match rejection of inflected keywords would support the description of the inspected lexer design, but does not by itself establish that no other morphology handling exists elsewhere.
- Do not claim that WorldLang has no morphology support beyond the inspected files and tests.
- Do not use this protocol as evidence that AZERLANG is novel. It is a reproducible comparison plan.

## 9. Source references

- WorldLang repository: https://github.com/ZiadRabea/WorldLang
- README: https://github.com/ZiadRabea/WorldLang/blob/main/README.md
- Runtime entry point: https://github.com/ZiadRabea/WorldLang/blob/main/bin/run.py
- Lexer: https://github.com/ZiadRabea/WorldLang/blob/main/bin/Lexer.py
- Parser: https://github.com/ZiadRabea/WorldLang/blob/main/bin/Parser.py
- Azerbaijani keyword pack: https://github.com/ZiadRabea/WorldLang/blob/main/data/Azerbaijani_KW.json
