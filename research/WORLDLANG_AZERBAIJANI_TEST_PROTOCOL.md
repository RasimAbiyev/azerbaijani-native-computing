# WorldLang Azerbaijani Pack — Runtime Verification Protocol

**Date prepared:** 2026-12-21  
**Target under test:** `ZiadRabea/WorldLang`  
**Purpose:** Verify whether the repository's Azerbaijani keyword pack works end-to-end, and characterize exact-match keyword behavior. This document records source inspection and the runtime results reported from a Windows 11 / Python 3.13 test environment.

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
- `bin/data/Azerbaijani_KW.json`
- `bin/examples/factorial.world`
- `bin/examples/factorial_Arabic.world`

The repository has English and Arabic factorial examples at those paths. No Azerbaijani factorial example was found at the corresponding expected filename. The Azerbaijani keyword pack is located at `bin/data/Azerbaijani_KW.json`. Runtime tests T01–T06 and T08 have been executed successfully; T07 and T09 produced syntax errors as described below.

## 2. Execution constraints

Run tests in a disposable clone and isolated Python environment. Do not install optional AI, speech, hardware, or generative-AI dependencies for the basic interpreter test. The README states that `requests` is sufficient for the basic interpreter, while automatic language detection requires additional dependencies.

For deterministic Azerbaijani tests, set the environment variable **before starting Python**: `wlanguage=Azerbaijani_KW`. This exact identifier is confirmed by `KWLoader.py`, which opens `bin/data/{language}.json`. The lexer captures `get_lang()` into a module-level `language` variable when `Lexer.py` is imported. Therefore, changing the environment later through the REPL's `setlang` command may not update the already-imported lexer language value in that process. Start a fresh Python process after setting the environment variable.

Do not modify the upstream project during testing. Record:
- commit SHA tested;
- Python version and OS;
- exact command and environment;
- stdout, stderr, exit status;
- whether the failure is lexical, syntactic, runtime, or dependency-related.

## 3. Reproducible Windows PowerShell setup

Run this in a separate temporary directory; do not clone WorldLang inside the ANC repository:

```powershell
$work = Join-Path $env:TEMP "WorldLang-ANC-test"
if (Test-Path $work) { Remove-Item $work -Recurse -Force }
git clone https://github.com/ZiadRabea/WorldLang.git $work
Set-Location $work
$worldlangCommit = git rev-parse HEAD
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install requests
$env:wlanguage = "Azerbaijani_KW"
Set-Location (Join-Path $work "bin")
Use a temporary Python harness file rather than `python -c` with nested quotes. PowerShell stripped quote characters in the attempted one-line command during the reported test session. Example:

```powershell
@'
from run import run
result, error = run("T01", 'çap_et("Salam")')
print("ERROR:", error.as_string() if error else None)
print("RESULT:", result)
'@ | Set-Content -Encoding utf8 .\anc_worldlang_test.py
python .\anc_worldlang_test.py
```
```

If PowerShell blocks virtual-environment activation, use the interpreter directly instead: `& "$work\.venv\Scripts\python.exe" -m pip install requests`, then invoke that same executable in place of `python` below. Keep `$env:wlanguage` set in the same PowerShell session that launches Python.

For the remaining tests, call `run()` with each source string from the `bin` directory. Run each test in a fresh interpreter process if you need isolation, or create a small test harness that invokes `run()` repeatedly after the initial import. Save `$worldlangCommit`, Python version (`python --version`), and all output with the report.

## 4. Minimal positive tests

The following inputs were run against the Azerbaijani keyword pack. Observed results are recorded after each test.

### T01 — Output built-in

```text
çap_et("Salam")
```

Observed: PASS; stdout `Salam`; `ERROR: None`.  
Purpose: check whether the localized output built-in is callable and correctly registered.

### T02 — Variable assignment and arithmetic

```text
dəyişən x = 2 + 3
çap_et(x)
```

Observed: PASS; stdout `5`; `ERROR: None`; `RESULT: 5,`.  
Purpose: check variable declaration mapping, assignment grammar, arithmetic, and built-in call resolution.

### T03 — Conditional and boolean operator

```text
əgər 2 == 2 et
    çap_et("doğru")
son
```

Observed: PASS; stdout `doğru`; `ERROR: None`; `RESULT: 0`. The earlier `yoxsa`/`son` example was not used for the confirmed result.  
Purpose: verify conditional delimiters and boolean keyword handling. Adjust only if the actual parser's documented grammar requires a different form; record any adjustment.

### T04 — Function and return

```text
funksiya ikiqat(x)
    qaytar x * 2
son
çap_et(ikiqat(4))
```

Observed: PASS; stdout `8`; `ERROR: None`; `RESULT: <function ikiqat>,` (the result representation includes the defined function while the call prints 8).  
Purpose: verify function declaration, return, call, and scope.

### T05 — Unicode identifier

```text
dəyişən şəhər = "Bakı"
çap_et(şəhər)
```

Observed: PASS; stdout `Bakı`; `ERROR: None`.

A second identifier test used `şəhər_adı` and printed `Şəki`; observed PASS. This demonstrates preservation of these Unicode identifier spellings in the tested cases, not complete Unicode normalization compliance.

### T06 — Logical operators and boolean literals

```text
əgər doğru və deyil yalan et
    çap_et("məntiq işləyir")
son
```

Observed: PASS; stdout `məntiq işləyir`; `ERROR: None`. The Azerbaijani keyword JSON maps `true` to `doğru` and `false` to `yalan`; `yanlış` is not the configured false literal.

### T07 — Loop control

Construct a minimal loop using the documented Azerbaijani forms for loop syntax, then test `qır` and `davam_et` separately.  
Expected: control flow matches the corresponding English program.  
Purpose: check keyword registration and interpreter semantics for loop control.

## 5. Negative and boundary tests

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

### Runtime boundary observations

- `əgərim` in keyword position produced `Invalid Syntax: Token cannot appear after previous tokens`, with the caret at the following token. It was not accepted as the `əgər` keyword. This is consistent with exact whole-token keyword matching.
- `əgərxyz` likewise produced an invalid-syntax error rather than being interpreted as the `əgər` control keyword.
- These outcomes are consistent with the inspected lexer: it classifies an identifier as `TT_KEYWORD` only if the entire `id_str` is an exact member of `self.keywords`.
- The failed logical-operator attempt used `yanlış` as false; the configured literal is `yalan`. With `yalan`, the logical expression passed.

## 6. Differential baseline

For every positive test, create semantically equivalent English and Azerbaijani programs. Where supported, also include Arabic as an existing non-English comparison. Compare:
- parse success/failure;
- final value and observable output;
- runtime errors;
- source locations in diagnostics;
- behavior of built-ins;
- translation round-trip behavior, if the translator supports the construct.

A passing syntax test alone does not establish morphology-aware parsing. The test must distinguish exact keyword substitution from productive morphological analysis.

## 7. Morphology-specific probes

The initial probes should be deliberately narrow and reviewed by an Azerbaijani linguist. Do not invent inflected forms and treat them as valid language syntax without agreement on the intended grammar.

For each selected keyword, define:
1. canonical form;
2. any accepted inflected forms, with grammatical explanation;
3. forms that must remain ordinary identifiers;
4. expected token sequence;
5. expected AST;
6. expected diagnostic for unsupported forms.

The baseline expectation from the inspected lexer is exact-string keyword matching. A morphology-aware AZERLANG prototype should be compared against that baseline using a gold set with expert-reviewed labels.

## 8. Reporting template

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

## 9. Interpretation rules

- Passing T01–T04 demonstrates basic execution of the tested Azerbaijani output, variable, conditional, and function constructs, not full language support.
- Current reported runtime outcomes: T01–T06 PASS (T05 covers Unicode identifiers; T06 covers logical operators); the second Unicode identifier probe also PASS. T07 (`əgərim`) and T09 (`əgərxyz`) were rejected with syntax errors as expected for non-keyword spellings. T10 and T11 basic `dən` loops PASS. T12 (`qır`) and T13 (`davam_et`) also PASS for the tested forms; the loop's upper bound is exclusive in these examples. T14 (NFC identifier) and T15 (NFD identifier) each PASS when used consistently. T16 (uppercase `ƏGƏR`) was rejected. T17 cross-form lookup (NFC declaration, NFD reference) failed with `Runtime Error: 'şəhər' is not defined`. T18 initially appeared inconclusive in a shared process because it printed a stale value; the isolated rerun then failed with `Runtime Error: 'şəhər' is not defined`. Thus both cross-form directions fail in separate tests. T19 lowercase `əgər` passed. T20 confirmed keyword-like text is preserved inside a string; T21 confirmed a comment containing keyword spellings does not affect the following statement; T22 rejected `əgər` as an identifier, consistent with reserved-keyword behavior.
- A failure may be caused by the runtime setup or an incorrect language identifier; isolate these before attributing it to the language pack.
- Exact-match rejection of inflected keywords would support the description of the inspected lexer design, but does not by itself establish that no other morphology handling exists elsewhere.
- Do not claim that WorldLang has no morphology support beyond the inspected files and tests.
- Do not use this protocol as evidence that AZERLANG is novel. It is a reproducible comparison plan.

## 10. Runtime test environment and provenance

- Host OS: Windows PowerShell environment; user reports Windows 11 in the ANC project setup.
- Python: 3.13 virtual environment (`py -3.13 -m venv .venv`).
- Dependency installed: `requests`.
- Environment variable: `wlanguage=Azerbaijani_KW`, set before Python import.
- WorldLang clone path: `%TEMP%\\WorldLang-ANC-test`.
- Exact WorldLang commit SHA: not captured in the console output supplied for this run; record it before treating this as a fully pinned reproduction.
- Results in this report are based on console output supplied by the tester; they have not been independently rerun by ANC maintainers.

### T10 — Basic for-loop

```text
dən i = 1 ilə 3 et
    çap_et(i)
son
```

Observed: PASS; stdout lines `1`, `2`; `ERROR: None`; `RESULT: 0`.

### T11 — For-loop with explicit step

```text
dən i = 1 ilə 5 addım 2 et
    çap_et(i)
son
```

Observed: PASS; stdout lines `1`, `3`; `ERROR: None`; `RESULT: 0`.

These tests establish that the two tested loop forms execute. They do not yet establish the exact endpoint convention for all ranges, negative steps, nested loops, or loop-control statements. The observed outputs are consistent with an exclusive upper bound for these particular inputs, but a dedicated boundary test is required before documenting that as language semantics.

### T12 — Break statement

```text
dən i = 1 ilə 5 et
    əgər i == 3 et
        qır
    son
    çap_et(i)
son
```

Observed: PASS; stdout lines `1`, `2`; `ERROR: None`; `RESULT: 0`. The loop terminates when the condition becomes true.

### T13 — Continue statement

```text
dən i = 1 ilə 5 et
    əgər i == 3 et
        davam_et
    son
    çap_et(i)
son
```

Observed: PASS; stdout lines `1`, `2`, `4`; `ERROR: None`; `RESULT: 0`. The value 3 is skipped. The value 5 is not expected because the tested loop's upper bound is exclusive, consistent with T10 and T11. This supports basic `davam_et` execution for this loop form.

### T14 — NFC identifier

Input used the precomposed NFC spelling `şəhər` as a variable name and then referenced it.

Observed: PASS; stdout `Bakı`; `ERROR: None`; `RESULT: Bakı,`.

### T15 — NFD identifier

Input used the decomposed NFD spelling of the visually identical identifier. Python reported:
- NFC: `'şəhər'`
- NFD: `'şəhər'`
- NFC == NFD: `False`

Observed: PASS; stdout `Bakı`; `ERROR: None`; `RESULT: Bakı,`.

Interpretation: both code-point sequences are accepted as identifiers when each spelling is used consistently for declaration and reference. This does **not** establish that the lexer normalizes NFC and NFD or treats them as the same identifier. A cross-form lookup test is still required.

### T16 — Uppercase keyword spelling

Input began with uppercase `ƏGƏR` in place of lowercase `əgər`.

Observed: rejected with `Invalid Syntax: Token cannot appear after previous tokens`; caret points to the uppercase keyword. This is consistent with exact-case keyword matching, but a broader case-folding policy should not be inferred from one probe.

### T17 — NFC declaration, NFD reference

The program declared `şəhər` in NFC form, then referenced the visually identical NFD form.

Observed: FAIL as a cross-form lookup; runtime error `'şəhər' is not defined`. This indicates the two spellings were not treated as the same identifier in this execution.

### T18 — NFD declaration, NFC reference

The program declared the NFD spelling with value `Şəki`, then referenced the NFC spelling.

Observed in the supplied sequential harness: stdout was `Bakı`, with `ERROR: None` and `RESULT: Şəki,`. This conflicts with the expected value and matches the value assigned to the NFC spelling in the preceding T17 test. Because multiple `run()` calls were executed in one Python process, interpreter state may have persisted between tests. The isolated rerun of T18 failed with `Runtime Error: 'şəhər' is not defined`, confirming that NFD declaration does not make the NFC spelling resolvable.

### T19 — Lowercase keyword control

Input used lowercase `əgər`.

Observed: PASS; stdout `lowercase-ok`; `ERROR: None`; `RESULT: 0`.

Interpretation: T16 and T19 together support case-sensitive recognition for the tested keyword spelling.

### T18 — Isolated NFD declaration, NFC reference

The test was rerun in its own Python process to remove possible interpreter state leakage.

Observed: FAIL; runtime error `'şəhər' is not defined` when the NFC spelling was referenced after declaring the NFD spelling. This confirms that the two code-point sequences are not treated as equivalent identifiers in the tested case.

Together, T17 and isolated T18 show that WorldLang accepts each spelling independently but does not equate the NFC and NFD forms during identifier lookup. The evidence supports literal/code-point-sensitive identifier matching for these cases; it does not establish the behavior of every Unicode sequence.

### T20 — Keyword-like text inside a string

Input: `çap_et("əgər dəyişən funksiya")`.

Observed: PASS; stdout `əgər dəyişən funksiya`; `ERROR: None`. The keyword spellings remained ordinary string content.

### T21 — Keyword-like text inside a comment

Input contained a comment with `əgər dəyişən funksiya`, followed by `çap_et("comment-ok")`.

Observed: PASS; stdout `comment-ok`; `ERROR: None`. The comment did not interfere with execution of the following statement.

### T22 — Reserved keyword used as an identifier

Input attempted to declare a variable named `əgər`.

Observed: rejected with `Invalid Syntax: Expected identifier`, with the caret under `əgər`. This confirms that this tested keyword is reserved in variable-declaration position.

## 11. Source references

- WorldLang repository: https://github.com/ZiadRabea/WorldLang
- README: https://github.com/ZiadRabea/WorldLang/blob/main/README.md
- Runtime entry point: https://github.com/ZiadRabea/WorldLang/blob/main/bin/run.py
- Lexer: https://github.com/ZiadRabea/WorldLang/blob/main/bin/Lexer.py
- Parser: https://github.com/ZiadRabea/WorldLang/blob/main/bin/Parser.py
- Azerbaijani keyword pack: https://github.com/ZiadRabea/WorldLang/blob/main/bin/data/Azerbaijani_KW.json
