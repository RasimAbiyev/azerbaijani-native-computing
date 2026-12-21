# AZERLANG Nominal Morphology Specification (Working Draft)

**Status:** Experimental specification, not a normative grammar  
**Scope:** Nominal case marking, possessive marking, vowel harmony, and selected stem alternations  
**Implementation reference:** `prototype/morph_rules.py` and `prototype/morph_typecheck.py`

## 1. Purpose

This document defines the current morphology model used by the AZERLANG prototype. It separates language-level hypotheses from implementation details and records known gaps. The rules below must not be treated as a complete description of Azerbaijani morphology.

The analyser is candidate-generating: it may return multiple analyses for one surface form. It must preserve genuine ambiguity until lexical identity, syntax, or semantic/type constraints resolve it. It must not select a candidate merely because it appears first.

## 2. Representation

A nominal analysis is represented conceptually as:

`Analysis = (surface, lexical_stem, number, case, possessive, rule_id, binding_id)`

The Python prototype also exposes these three grammatical features together through an immutable `MorphFeatures` value object (`number`, `case`, `possessive`). The existing individual `Analysis` attributes remain available for compatibility; `Analysis.features` provides the structured view for future AST and type-system integration. Construction of an `Analysis` also validates these scalar fields through `MorphFeatures`, so invalid feature values cannot enter the candidate set. The value object validates concrete analyses strictly: number is `SG` or `PL`; case is `NOM`, `GEN`, `ACC`, `DAT`, `LOC`, or `ABL`; possessive is `NONE`, `1SG`, `2SG`, or `3SG`. Unlike function-parameter constraints, these fields do not accept `None`, because an analysis must state a concrete feature value.

- **surface:** observed source spelling.
- **lexical_stem:** canonical declared identifier.
- **matched_stem:** stem shape matched by the rule; may be an alternant.
- **number:** `SG` or `PL`; currently `SG` is the default and plural analyses are experimental.
- **case:** grammatical case.
- **possessive:** possessive person/number feature, or `NONE`.
- **rule_id:** stable identifier of the analysis rule.
- **binding_id:** identity of the declaration, distinct from its spelling.

Case and possessive features remain separate. For example, a form may be analysed as genitive plus second-person possessive; these are not collapsed into one feature.

## 3. Vowel inventory and harmony

The prototype recognizes the nine Azerbaijani vowel letters:

| Class | Vowels |
|---|---|
| Back | `a, ı, o, u` |
| Front | `ə, e, i, ö, ü` |
| Rounded back | `o, u` |
| Rounded front | `ö, ü` |

The current high-vowel selector is:

| Last-vowel class | High vowel (`V`) |
|---|---|
| Back, unrounded | `ı` |
| Back, rounded | `u` |
| Front, unrounded | `i` |
| Front, rounded | `ü` |

The low-vowel selector is `A = a` for back vowels and `A = ə` for front vowels.

This is a prototype-level feature model. It does not yet model every phonological or lexical exception. A stem without a recognized vowel is rejected by the current feature resolver.

## 4. Nominal case suffix templates

The current implementation defines the following templates. `N` is the buffer `n` for vowel-final stems; `Y` is the buffer `y` for vowel-final stems. Both are empty after consonant-final stems.

| Case | Template | Illustrative output |
|---|---|---|
| Genitive (GEN) | `{N}{V}n` | `evin`, `ananın` |
| Accusative (ACC) | `{N}{V}` | `evi`, `ananı` |
| Dative (DAT) | `{Y}{A}` | `evə`, `anaya` |
| Locative (LOC) | `d{A}` | `evdə`, `anada` |
| Ablative (ABL) | `d{A}n` | `evdən`, `anadan` |

These templates are incomplete. In particular, the prototype does not yet implement the full consonant voicing assimilation that selects `d` versus `t`. The table records current code behavior, not a claim that all Azerbaijani forms are covered.

Nominative is represented as the unmarked lexical form and is not listed as a suffix template.

## 5. Possessive suffix templates

The prototype currently distinguishes consonant-final and vowel-final stems.

| Person | Consonant-final | Vowel-final |
|---|---|---|
| 1SG | `{V}m` | `m` |
| 2SG | `{V}n` | `n` |
| 3SG | `{V}` | `s{V}` |

The case suffix is then composed with the possessed stem. For third-person possessive forms, the current implementation uses a linker `n` before DAT/LOC/ABL. GEN/ACC use the regular vowel-final buffer behavior.

Examples used as prototype fixtures include `evim`, `evin`, `evi`, `anam`, `anan`, and `anası`, together with selected case-marked forms.

The paradigm is not exhaustive. Plural possessors, all person/number combinations, exceptional stems (including `su`), and interactions with other suffix classes remain outside the current scope.

## 6. Stem-final alternation candidates

The prototype currently contains two provisional rules:

| Rule ID | Underlying final | Surface final | Vowel class |
|---|---|---|---|
| `STEM_Q_TO_GH` | `q` | `ğ` | Back |
| `STEM_K_TO_Y` | `k` | `y` | Front |

Derived alternants are currently licensed only before vowel-initial case suffixes. The underlying form is retained before consonant-initial suffixes. A lexical binding may block a derived rule by its stable rule ID. Explicit lexical surface stems remain a separate mechanism.

These two rules are deliberately narrow hypotheses. They are not a complete consonant alternation system and must be validated against a broader lexical dataset before being generalized.

## 7. Ambiguity and resolution policy

The analyser preserves all analyses licensed by its current rules. Examples include:

- `evin`: genitive, or nominative with second-person possessive.
- `evi`: accusative, or nominative with third-person possessive.
- `evinin`: genitive with second-person or third-person possessive.

Resolution may use exact declaration identity, expected type, grammatical role, number, case, and possessive constraints. A function parameter may declare number="SG" or number="PL", case="NOM"/"GEN"/"ACC"/"DAT"/"LOC"/"ABL", and possessive="NONE"/"1SG"/"2SG"/"3SG". Leaving a feature as None imposes no restriction for that feature. Unsupported values are rejected when the parameter is constructed. The supported possessive values reflect the current prototype coverage, not the full Azerbaijani possessive paradigm. If more than one solution remains, the resolver emits an ambiguity diagnostic that reports the selected number, case, and possessive features. It must not use candidate order as a hidden preference.

## 8. Normalization policy

The prototype currently applies Unicode NFC normalization and case folding to identifiers. Case folding is a temporary implementation policy, not a final AZERLANG language-design decision. The language specification must later define identifier case sensitivity, Unicode equivalence, reserved words, and normalization at the lexical boundary.

## 9. Plural analysis and composition (experimental extension)

The prototype now has both a plural surface-form composer in `prototype/plural_inflection.py` and a plural candidate-analysis path in `analyse_identifier`.

The current suffix order is:

`lexical stem + plural (-lar/-lər) + possessive + case`.

The analyser records plural number explicitly as `number="PL"`; existing singular analyses retain `number="SG"`. The plural analyser currently covers unpossessed forms and `1SG`, `2SG`, and `3SG` possessive marking, followed by the implemented nominal cases.

Homonymy is intentionally retained. For example:

- `evlərində`: plural LOC with 2SG possessive or plural LOC with 3SG possessive.
- `evlərinə`: plural DAT with 2SG possessive or plural DAT with 3SG possessive.
- `evləri`: plural ACC without possessive or plural NOM with 3SG possessive.
- `evlərin`: plural GEN without possessive or plural NOM with 2SG possessive.

These are candidate analyses under the prototype's current rules, not claims that every contextual reading is equally likely. The generator and analyser share only the currently implemented suffix assumptions; neither constitutes a complete Azerbaijani inflection engine. The 1PL and 2PL possessor paradigms remain unsupported.

## 10. Explicitly unsupported or incomplete areas

The current prototype does not claim complete support for:

- consonant voicing assimilation (`d/t`) and the full phonological conditioning of suffix allomorphs;
- complete plural morphology and plural-possessive coverage (the current analyser is experimental and limited);
- all possessive paradigms and exceptional stems;
- derivational morphology;
- proper names, loanword classes, abbreviations, and orthographic exceptions;
- stress, phonetic realization, and morphophonemic interactions beyond the listed rules;
- sentence-level parsing or a complete source-level lexical scope resolver.

Unsupported forms must not be silently treated as evidence that the language itself disallows them. They indicate limits of this prototype.

## 11. Validation requirements

Any extension to these rules should include:

1. Positive examples for every new rule and each relevant vowel class.
2. Negative examples showing where a rule must not apply.
3. Ambiguity tests where multiple analyses are linguistically possible.
4. Lexical exception tests, including rule-specific blocking.
5. Stable rule IDs and deterministic diagnostics.
6. Regression tests confirming that existing analyses remain unchanged unless the specification is intentionally revised.

## 12. Next research tasks

1. Assemble a cited Azerbaijani morphology reference set and a manually reviewed lexical test corpus.
2. Verify each suffix and alternation rule against authoritative grammars and real usage.
3. Add plural and consonant-assimilation paradigms only after the evidence and test fixtures are documented.
4. Define identifier and Unicode policy for AZERLANG independently of Python's current `casefold` behavior.
5. Keep descriptive linguistic rules separate from compiler-specific resolution policy.
