# AZERLANG Unicode Identifier Research

**Date:** 2026-12-20  
**Status:** Research note; provisional implementation guidance  
**Component:** AZERLANG  
**Phase:** Phase 1 — Prior Art, Literature Review & Novelty Assessment

## 1. Scope

This note evaluates Unicode identifier handling for AZERLANG, with emphasis on Azerbaijani Latin letters and the Python 3.13 runtime baseline. It does not implement a lexer and does not claim that the user's Windows installation has been executed or inspected in this session.

## 2. Python 3.13 Unicode baseline

The official Python 3.13 documentation states that `unicodedata` is built from Unicode Character Database (UCD) version **15.1.0**. The documented API includes normalization, character names, general categories, and the `unidata_version` constant. It does **not** expose `unicodedata.isxidstart()` or `unicodedata.isxidcontinue()`; those convenience functions were added in Python 3.15.

The Python language reference describes Python identifiers using Unicode XID_Start and XID_Continue-based rules, with Python-specific behavior and NFKC normalization. Therefore, Python's identifier parser is useful as a diagnostic comparison, but it must not silently become AZERLANG's normative language definition.

A local analysis runtime available for this research reported Python 3.13.5 and UCD 15.1.0. This is not the user's Windows Python 3.13.9 installation. The patch-version environment must still be checked on the user's machine before implementation.

## 3. Azerbaijani character observations

The following standard Azerbaijani Latin letters are expected to be ordinary identifier characters: Ə/ə, Ç/ç, Ğ/ğ, I/ı, İ/i, Ö/ö, Ş/ş, Ü/ü.

In the available Python 3.13.5 analysis runtime, each of these letters passed Python's single-character identifier test. The four I variants remained distinct under NFC and were not merged by the tests. This is supporting evidence for the alphabetic baseline, not an exhaustive XID conformance test.

A combining mark is not a valid first character in the tested runtime, but may occur after an identifier-start character. A decomposed sequence such as `e` followed by COMBINING ACUTE ACCENT is therefore a relevant continuation/normalization test; the existing AZG-073 already covers this shape.

## 4. XID membership and runtime strategy

Python 3.13 does not provide direct public `unicodedata` functions for querying XID_Start and XID_Continue one character at a time. Do not approximate these properties using only general-category prefixes: Unicode identifier properties include explicit derived-property exceptions.

For experiments, `str.isidentifier()` can check a complete candidate identifier under Python's own identifier rules. A character-level probe can be approximated with `ch.isidentifier()` for a start position and `("A" + ch).isidentifier()` for a continuation position, but this is a Python-behavior probe, not a normative AZERLANG implementation API.

Recommended implementation choices, in order of reproducibility:
1. Pin Unicode 15.1.0 and derive compact XID_Start/XID_Continue ranges from the official Unicode 15.1.0 `DerivedCoreProperties.txt`; record its source URL and SHA-256.
2. Generate and commit a versioned range table with a reproducible generation script and tests.
3. Keep Python's `str.isidentifier()` as a development cross-check only, not the language specification.

Do not introduce a runtime dependency on an unpinned third-party regex package merely to obtain Unicode properties.

## 5. Normalization and identity

The current lexical proposal retains raw source spelling and uses NFC for the identifier lookup key. This is a deliberate AZERLANG policy and differs from Python's NFKC-based identifier normalization. Keep case sensitivity and do not use locale-sensitive lowercasing. In particular, I, İ, i, and ı must not be collapsed.

NFC and NFKC are not interchangeable. Compatibility characters such as the Kelvin sign can remain distinct from their ASCII compatibility equivalents under NFC while mapping to them under NFKC. This behavior should be documented and covered by a later policy test before the identifier contract is frozen.

## 6. Security considerations

Unicode validity is not the same as visual safety. A Latin `a` and a Cyrillic `а` may look similar while being different code points. Bidi controls, default-ignorable characters, mixed-script identifiers, and confusables need explicit policy.

Recommended minimum:
- preserve raw source and report exact code-point spans;
- reject bidi formatting controls and default-ignorable format characters in identifiers unless a future specification explicitly allows them;
- emit warnings or diagnostics for mixed-script and confusable identifiers rather than silently rewriting them;
- never apply locale-sensitive case folding;
- test source display and diagnostic directionality separately from lexical validity.

The exact warning/error policy remains open.

## 7. Added corpus coverage

Corpus v0.5.0 adds:
- AZG-079: Azerbaijani Latin letters inside an identifier;
- AZG-080: separate identifier spellings for I, İ, i, and ı.

These are expected-result annotations only. No AZERLANG lexer has been implemented or run against them.

## 8. Decisions still required

- Confirm the actual Windows Python 3.13.9 `unicodedata.unidata_version`.
- Retrieve and checksum the official Unicode 15.1.0 `DerivedCoreProperties.txt`.
- Decide whether Unicode version 15.1.0 is pinned for the first AZERLANG language version.
- Decide compatibility-character handling under the NFC identifier-key policy.
- Decide the exact error/warning policy for bidi controls, default-ignorables, mixed scripts, and confusables.
- Add adversarial Unicode tests before declaring the identifier contract stable.

## 9. References

- Python 3.13 `unicodedata`: https://docs.python.org/3.13/library/unicodedata.html
- Python 3.13 lexical analysis and identifier rules: https://docs.python.org/3.13/reference/lexical_analysis.html
- Python PEP 3131: https://peps.python.org/pep-3131/
- Unicode UAX #31: https://www.unicode.org/reports/tr31/
- Unicode UCD 15.1.0 DerivedCoreProperties: https://www.unicode.org/Public/15.1.0/ucd/DerivedCoreProperties.txt
