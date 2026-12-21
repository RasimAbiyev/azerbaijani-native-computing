# AZERLANG morphological ambiguity — design note (0.3 planning)

Status: `evin` candidate generation (0.3.1), explicit binding identity (0.3.2), a prototype semantic resolver with ambiguity diagnostics (0.3.3), a narrow consonant-final 1SG/2SG possessive-plus-case subset (0.3.4), and a consonant-final 3SG subset (0.3.5) are implemented. Full compiler integration remains planned.

## 1. Problem

A surface identifier must not be forced into one morphological reading merely
because the analyser finds a familiar suffix. The analyser returns a set of
candidate analyses. A later semantic/type-checking stage may eliminate
candidates, but it must not invent a reading that the morphology did not
produce.

A candidate is associated with a lexical binding identity, canonical stem,
matched surface stem, grammatical case, possessive features, and the rule
which produced it. Candidate identity must retain the binding identity:
two variables with similar stems are not interchangeable.

## 2. Minimal ambiguity fixture

For a lexically registered noun stem `ev`, the surface form `evin` has at
least these two relevant readings:

| Surface | Stem | Reading | Features |
| --- | --- | --- | --- |
| `evin` | `ev` | genitive | case=GEN, possessive=NONE |
| `evin` | `ev` | second-person singular possessive | case=NOM, possessive=2SG |

This fixture is intentionally narrow. It does not claim to enumerate every
possible lexical, syntactic, or dialectal reading of the string.

The prototype must preserve both candidates. It must not silently choose the
genitive reading or the possessive reading.

## 3. Candidate representation

Implemented in 0.3.1–0.3.2: each analysis is immutable structured data with:

- `binding_id`: explicit stable identity when supplied on `Binding`; otherwise the canonical registry key is used as a backward-compatible provisional identity;
- `canonical_stem`: registered lexical stem;
- `matched_stem`: stem/allomorph matched in the surface form;
- `case`: grammatical case, including NOM;
- `possessive`: person/number feature, including NONE;
- `surface`: original source spelling;
- `normalized_surface`: NFC-normalized matching form;
- `rule_id`: stable identifier for the applied morphology rule.

Do not deduplicate candidates solely by surface spelling or stem string.
Deduplicate only identical feature structures for the same binding and rule
provenance policy.

The helper `filter_candidates_by_binding()` selects candidates by exact ID. `ArgumentReference` now carries an optional resolved `binding_id`, and `resolve_call()` filters by it before semantic checks. The caller must provide that ID when lexical identity is already known; a full source-level scope resolver is not implemented.\n\n## 4. Resolution contract

Resolution is a separate phase from analysis:

1. The morphology layer returns all candidates supported by the lexicon and
   enabled rules.
2. Name resolution restricts candidates to the exact declared binding
   identity. It must not bind an argument to another variable because the
   stems happen to look alike.
3. A function parameter's semantic role and static type filter candidates.
   Morphological features such as case and possessive person/number may also
   be constrained by the parameter contract.
4. Exactly one compatible candidate permits resolution.
5. Zero compatible candidates produce a type/role mismatch diagnostic.
6. More than one compatible candidate produces an ambiguity diagnostic.
   The compiler must not use declaration order or candidate-generation order
   as a tie-breaker.

The current prototype's positional permutation resolver is only a small
experiment. It is not yet a complete call-binding or overload-resolution
specification.

## 5. Diagnostic requirements

An ambiguity diagnostic should include:

- stable diagnostic codes: `AZMORPH_AMBIGUOUS` and `AZMORPH_TYPE_MISMATCH`;
- original surface form and normalized form;
- source span when the lexer/parser provides one;
- each surviving candidate's binding, case, possessive features, and rule;
- the constraints that were applied and why they did not select one reading;
- a concise remediation hint, such as adding an explicit annotation or
  rewriting the expression to make the intended role explicit.

Diagnostics must not claim that the source is invalid when the only issue is
that the current compiler cannot decide between valid analyses.

## 6. Possessive + case composition (0.3.4)

The prototype now composes a restricted set of possessive and case features
for consonant-final stems:

| Surface | Stem | Analysis |
| --- | --- | --- |
| `evim` | `ev` | NOM, possessive=1SG |
| `evimdən` | `ev` | ABL, possessive=1SG |
| `evimə` | `ev` | DAT, possessive=1SG |
| `evindən` | `ev` | ABL, possessive=2SG |

The implementation first forms the possessive stem (`evim`, `evin`) and
then applies the existing provisional case-suffix generator to that form.
The resulting candidate records both grammatical case and possessive person.
Rule IDs preserve the two stages.

This is deliberately not a full Azerbaijani possessive paradigm. The current
increment is limited to consonant-final stems and 1SG/2SG/3SG possessive forms.
Vowel-final stems, plural possessives, and productive consonant
assimilation remain outside scope. LOC/ABL still use the prototype's
provisional `d` allomorph.

## 7. Third-person possessive composition (0.3.5)

For consonant-final stems, the prototype adds a narrow 3SG possessive suffix
with vowel harmony. The surface `evi` is intentionally ambiguous:

| Surface | Stem | Analysis |
| --- | --- | --- |
| `evi` | `ev` | ACC, possessive=NONE |
| `evi` | `ev` | NOM, possessive=3SG |
| `evinə` | `ev` | DAT, possessive=2SG |
| `evinə` | `ev` | DAT, possessive=3SG |
| `evindən` | `ev` | ABL, possessive=2SG |
| `evindən` | `ev` | ABL, possessive=3SG |

The readings of `evi`, `evinə`, and `evindən` must remain separate
candidates. In particular, 2SG and 3SG possessive case forms are homonymous
in these fixtures. Semantic constraints may later select one; candidate
order must not.

This increment does not add vowel-final stems, plural possessives, or the
complete 3SG case paradigm. The underlying case suffix generator remains
provisional.

## 7. Scope boundaries for 0.3

The first implementation increment should add candidate-preserving
possessive analysis for a deliberately small, documented subset and a
regression fixture for `evin`. It should not attempt to implement the full
possessive-plus-case paradigm in one step.

Keep these limitations explicit:

- no productive `d/t` assimilation yet;
- no automatic `q/ğ` or `k/y` stem alternation;
- no full noun paradigm or dialect coverage;
- no syntactic disambiguation;
- no claim of complete Azerbaijani morphological coverage.

Every newly enabled suffix rule requires positive and negative tests and
linguistic review. The existing 0.2 tests must remain unchanged in meaning.
