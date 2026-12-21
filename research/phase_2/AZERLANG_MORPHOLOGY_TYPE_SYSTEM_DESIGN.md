# AZERLANG Morphology-Aware Type-System Design Note

**Version:** 0.1 — research proposal  
**Date:** 2026-12-21  
**Status:** Design hypothesis; not an adopted language specification and not an implementation claim.

## 1. Purpose

This note explores whether selected Azerbaijani nominal case morphology can contribute to function-argument role resolution and static checking in AZERLANG.

The proposal is deliberately narrower than “make every identifier inflect like Azerbaijani.” It separates:
1. lexical binding identity;
2. morphological candidate analysis;
3. syntactic argument-role interpretation;
4. static type compatibility;
5. final elaboration into an ordinary typed call.

The intended outcome is predictable compiler semantics, not unrestricted natural-language parsing.

## 2. Prior-art constraint

Kip already demonstrates Turkish case-marked argument roles, flexible argument order, preservation of morphological ambiguity, type-directed disambiguation, and a syntactic purity/effect distinction. Its paper reports a Rocq mechanization proving progress, preservation, and elaboration correctness for a core calculus. Kip's own documentation describes an experimental language and acknowledges constrained grammar and diagnostic/usability costs.

Therefore AZERLANG must not claim novelty for case suffixes as argument-role markers, type-directed resolution of morphological ambiguity, or morphology-informed static typing in general. Any contribution would have to be specifically Azerbaijani, formally specified, empirically evaluated, and compared directly with Kip.

## 3. Azerbaijani morphology scope

Initial candidate nominal cases and common surface forms:

| Case | Semantic role candidate | Typical suffix forms (harmony/phonology conditioned) |
|---|---|---|
| Yiyəlik | possessor / genitive relation | -ın, -in, -un, -ün; vowel-final stems may use -nın/-nin/-nun/-nün |
| Təsirlik | definite direct object | -ı, -i, -u, -ü; vowel-final stems may use -nı/-ni/-nu/-nü |
| Yönlük | goal / recipient | -a, -ə; vowel-final stems may use -ya/-yə |
| Yerlik | location | -da, -də, -ta, -tə |
| Çıxışlıq | source / origin | -dan, -dən, -tan, -tən |
| Vasitəlik | instrument / accompaniment | often analytic `ilə` / `-la, -lə`; defer from the first formal core |

These are descriptive candidate forms, not a complete morphotactic specification. Stem alternations, proper names, borrowed words, apostrophe conventions, clitics, lexicalized forms, and ambiguity require dedicated rules and native-speaker review.

Crucially, Azerbaijani suffixes must not be copied mechanically from Turkish TRmorph. AZERLANG needs an Azerbaijani-specific analyzer or a separately validated adapter.

## 4. Proposed semantic model

### 4.1 Binding identity is not the inflected spelling

A declaration creates a canonical binding identifier. A surface form such as `siyahını` is not treated as a new variable name if it can be analyzed as the binding `siyahı` plus a case suffix.

The analyzer returns candidate analyses, for example:

```text
Surface: kitabı
Candidates:
  A: stem=kitab, case=ACC
  B: stem=kitab, possessive=3SG, case=NOM
```

This is an illustrative ambiguity, not an assertion that these are the only valid analyses in every context.

The resolver must map each candidate stem to a visible binding before it can be considered as an argument. Unbound candidates are discarded.

### 4.2 Role signatures

A function declaration may specify the grammatical role expected for each parameter. The compiler maps case labels to abstract roles, not directly to arbitrary types.

Illustrative internal signature:

```text
function köçür(
    mənbə: Mətn [ABL],
    təyinat: Mətn [DAT]
) -> Məntiqi
```

The square-bracket notation is metasyntax for this design document, not finalized AZERLANG syntax.

A call may present arguments in any order only when every argument has exactly one role-compatible interpretation:

```text
köçür(qovluqdan, arxivə)
```

This example is conceptual. The final surface grammar remains undecided.

### 4.3 Type checking and disambiguation

For each argument surface form:
1. produce zero or more morphological analyses;
2. retain analyses whose stem resolves to a visible binding;
3. retain analyses whose case maps to an accepted parameter role;
4. retain analyses whose binding type is compatible with the parameter type;
5. apply overload constraints;
6. elaborate only if exactly one complete assignment remains.

Resolution outcomes:
- **0 candidates:** unresolved name, role mismatch, or type error (diagnostics distinguish these).
- **1 candidate:** accept and elaborate.
- **more than 1:** ambiguity error; require explicit disambiguation rather than silently choosing.
- **multiple valid global assignments:** ambiguity error even if each argument has locally valid candidates.

This conservative policy avoids “first candidate wins” semantics.

### 4.4 No implicit semantic coercion from morphology

A suffix does not change the underlying value type. For example, dative marking does not convert a string into a path, and accusative marking does not guarantee that a collection is mutable. Case marks the argument's grammatical role; static type compatibility remains a separate check.

## 5. Proposed core grammar (abstract)

```ebnf
Call          ::= FunctionName "(" ArgumentList? ")"
ArgumentList  ::= Argument ("," Argument)*
Argument      ::= SurfaceIdentifier
SurfaceIdentifier ::= Identifier MorphSuffix?
MorphSuffix   ::= CaseSuffix
CaseSuffix    ::= GEN | ACC | DAT | LOC | ABL
```

This grammar is only a high-level sketch. A real grammar must define suffix tokenization, identifier boundaries, apostrophe escape syntax, Unicode normalization order, and interactions with literals, member access, indexing, and nested calls.

A safer first implementation may require explicit argument grouping and prohibit morphology on arbitrary expressions. That avoids ambiguity about whether a suffix attaches to a variable, a call result, a property, or an entire expression.

## 6. Explicit disambiguation

The compiler should support a visible escape hatch for ambiguous forms. Candidate options:
- explicit role annotation, e.g. `arg(siyahı, ACC)`;
- a quoted/canonical binding reference with a role marker;
- an uninflected named-argument form.

Do not adopt an apostrophe convention by imitation alone. Kip uses apostrophes for ambiguity control, but AZERLANG should test apostrophe conventions against Azerbaijani orthography, proper-name conventions, and editor behavior before choosing one.

## 7. Effect system: keep separate in v0.1

Kip also uses grammatical mood to distinguish pure definitions from effectful computations. This is a separate design axis and should not be combined with case-role typing in the first AZERLANG prototype.

For v0.1:
- functions have explicit effect annotations or a conventional explicit effect declaration;
- case morphology handles argument roles only;
- no suffix or verb mood silently grants I/O, mutation, or other effects.

A future experiment may compare a syntax-level effect distinction, but it must be a separate research question.

## 8. Unicode and morphology pipeline

Proposed frontend order:

1. Decode source as UTF-8; reject malformed sequences.
2. Normalize identifiers to NFC using a complete Unicode implementation, not a hand-written Azerbaijani-only composer.
3. Apply the documented identifier policy (Unicode XID or a narrower explicitly defined profile).
4. Lex source into stable tokens while preserving original source spans.
5. Resolve canonical identifier bindings.
6. Run Azerbaijani morphological candidate analysis only on syntactic positions where inflection is allowed.
7. Pass candidate sets to parser/elaborator and type checker.
8. Emit diagnostics with original spelling, normalized form, candidate parses, and expected role.

Do not run a whole-file natural-language morphological analyzer over arbitrary source code. The compiler's lexer and parser own code structure; the morphology component is a constrained frontend service.

## 9. Minimal implementation experiment

Implement a standalone Python prototype first, with no mandatory external NLP dependency.

### Inputs
- small curated lexicon of canonical identifiers;
- suffix/allomorph table for the five selected cases;
- a deterministic suffix candidate generator;
- explicit binding environment;
- small function-signature table.

### Outputs
For every argument:
- original source span;
- candidate stem;
- candidate case;
- binding ID;
- parameter role;
- type compatibility;
- rejection reason.

### Required test classes
1. Each case and all supported allomorphs.
2. Vowel-final and consonant-final stems.
3. Vowel harmony.
4. Consonant alternation/assimilation.
5. Ambiguous surface forms.
6. Two bindings whose names share suffix-like endings.
7. Unbound stem candidates.
8. Shadowed bindings and nested scopes.
9. NFC versus decomposed input.
10. Latin/Cyrillic and mixed-script rejection/warnings according to the eventual identifier policy.
11. Proper names and apostrophe edge cases.
12. Invalid suffix combinations.
13. Reordered arguments with unique role assignment.
14. Duplicate role assignment.
15. Overloaded functions with one versus multiple valid assignments.

Every test should state expected candidate set, expected diagnostic/acceptance, and why.

## 10. Evaluation plan

Compare three frontends on the same curated programs:
- **A:** ordinary positional/named arguments;
- **B:** Azerbaijani case-marked arguments with deterministic morphology;
- **C:** case-marked arguments plus type-directed ambiguity resolution.

Measure:
- accepted valid programs;
- rejected invalid programs;
- false acceptance and false rejection;
- ambiguity resolution accuracy;
- diagnostic localization and explanation;
- parser/elaborator time;
- annotation agreement among Azerbaijani-speaking reviewers.

Do not use subjective “naturalness” as the only measure. Conduct a small usability study only after semantic correctness is established. The study must be ethically reviewed as appropriate and report participant numbers and limitations.

## 11. Threats and failure modes

- Azerbaijani suffix homonymy can produce multiple analyses.
- Proper nouns and borrowed identifiers may not follow regular suffix rules.
- Canonical identifier matching can become unpredictable if users expect the inflected form to be a separate name.
- Overly permissive stemming can bind the wrong variable.
- Argument order flexibility can reduce readability in functions with multiple same-role parameters.
- Case morphology may be unnatural for APIs with many parameters or repeated roles.
- An external NLP model can introduce nondeterminism, version drift, or latency.
- Native-speaker intuitions may vary by dialect, register, and orthographic convention.
- Diagnostics become more complex because they must explain both morphology and type mismatch.

## 12. Decision gate

Do not merge this proposal into the AZERLANG v0.1 language specification until:
1. Azerbaijani linguist/native-speaker review of suffix paradigms;
2. explicit grammar and normalization rules;
3. a working deterministic prototype;
4. positive and negative test suite;
5. baseline comparison against ordinary named arguments;
6. direct comparison with Kip's formal design;
7. evidence that morphology adds measurable value without unacceptable ambiguity or usability cost.

**Current decision:** keep as a research prototype proposal. AZERLANG v0.1 remains with conventional explicit syntax and static types until the experiment passes the gate.

## References

- Korkut, J., Keles, A., & Akdemir, O. (2026). *Morphosyntactic Programming: Case, Mood, and Type-Directed Disambiguation for Turkish-Like Syntax*. Proc. ACM Program. Lang. https://joomy.korkutblech.com/papers/kip.pdf
- Kip source and language documentation: https://github.com/kip-dili/kip
- MorAz: https://github.com/berkeozenc/MorAz
- Azerbaijani FST morphology paper: https://aclanthology.org/W17-4008/
- az-lang-nlp: https://github.com/az-ai-labs/az-lang-nlp
