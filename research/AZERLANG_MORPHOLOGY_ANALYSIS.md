# AZERLANG Azerbaijani Morphology Analysis

**Project:** Azerbaijani Native Computing (ANC)  
**Component:** AZERLANG  
**Document status:** Research note; linguistic inventory and implementation implications  
**Date:** 2026-12-20  
**Phase:** Phase 1 — Prior Art, Literature Review & Novelty Assessment  
**Decision status:** No final language-design decision has been made.

## 1. Purpose and scope

This note records a first engineering-oriented inventory of Azerbaijani nominal morphology relevant to a possible morphology-aware AZERLANG surface syntax. It narrows the next research question; it does not define the complete grammar of Azerbaijani and does not authorize compiler implementation.

The immediate question is not whether AZERLANG should use every Azerbaijani suffix. It is whether a small, linguistically defensible subset can encode useful programming-language relationships without creating unacceptable ambiguity.

## 2. Evidence base and limitations

The following sources were consulted:

1. Ghaffarvand Mokari and Werner, **Azerbaijani**, *Journal of the International Phonetic Association* (2017). The description documents the vowel inventory and vowel-harmony behavior, including the limits of rounding harmony and exceptions in loanwords.
   - https://www.cambridge.org/core/journals/journal-of-the-international-phonetic-association/article/azerbaijani/EC9EF0910D4B8B6C24937E5C49F59A82
2. Özenç, Ehsani, and Solak, **MorAz: an Open-source Morphological Analyzer for Azerbaijani Turkish**, EMNLP System Demonstrations (2018), pp. 25–29.
   - https://aclanthology.org/D18-2005/
   - https://aclanthology.org/D18-2005.pdf
3. Government of Azerbaijan language information page, used only as a high-level cross-check for the six-case description.
   - https://azerbaijan.az/en/information/107
4. MorAz source repository:
   - https://github.com/berkeozenc/MorAz

Terminology and allomorph descriptions must be checked against a dedicated Azerbaijani grammar before a formal language specification is frozen. The inventory below is a research scaffold, not a complete morphology reference.

## 3. Nominal morphology relevant to a first prototype

Azerbaijani nouns express number, possession, and case through suffixation. A common nominal sequence is:

**STEM → NUMBER → POSSESSION → CASE**

For example:

- `evlərimdə` = `ev` (house) + `-lər` (plural) + `-im` (1st-person singular possessive) + `-də` (locative).
- `kitaba` = `kitab` + dative.
- `kitabı` = potentially accusative or 3rd-person singular possessive, depending on context and analysis.

The sequence is useful for compiler research because it makes the internal structure of a surface word potentially relevant to semantic interpretation. It also creates ambiguity that a compiler must not silently guess away.

### 3.1 Core nominal cases

The six-case inventory is:

| Case | Azerbaijani label | Illustrative suffix pattern | Typical grammatical contribution | AZERLANG research relevance |
|---|---|---|---|---|
| Nominative | Adlıq | zero-marked | Unmarked noun phrase; often subject in basic clauses | Baseline/unmarked argument; not sufficient by itself to identify a semantic role |
| Genitive | Yiyəlik | `-(n)ın` harmony series | Possessor / nominal dependency | Likely useful for named fields or ownership-like relations, but not a general function-argument marker |
| Dative | Yönlük | `-(y)a` harmony series | Goal, direction, recipient, target | Candidate for a restricted recipient/target argument marker |
| Accusative | Təsirlik | `-(n)ı` harmony series | Definite/direct object marking | Candidate for a restricted object/patient-like argument marker |
| Locative | Yerlik | `-da` harmony series | Location or state at/in | More naturally an adjunct/location relation than a general parameter role |
| Ablative | Çıxışlıq | `-dan` harmony series | Source, origin, separation | Candidate for a restricted source argument or data-flow origin relation |

The suffix patterns above are schematic. Actual surface forms depend on vowel harmony, phonological context, and buffer segments. They are not intended as a complete inflection table.

**Design caution:** grammatical case does not equal a universal semantic-role system. Dative can mark multiple relations; accusative marking is sensitive to syntax and definiteness; nominative is not synonymous with “function input”; genitive is not synonymous with a programming-language ownership type. Any AZERLANG mapping must be explicit and limited.

### 3.2 Number and possession

A first morphology-aware prototype should recognize, at minimum:

- Singular vs plural: commonly zero vs `-lar/-lər`.
- Possessive person/number: 1sg, 2sg, 3sg, 1pl, 2pl, 3pl.
- The ordering of number, possessive marking, and case.
- Buffer consonants and harmony-conditioned surface variants.

The MorAz paper represents number and possession as explicit morphological features. Its nominal lexicon uses feature labels such as `Num:Sg`, `Num:Pl`, `Poss:No`, `Poss:1s`, `Poss:2s`, and `Poss:3s`, and its case labels include nominative, dative, locative, accusative, ablative, and genitive. The source `ninfl.lexc` also contains an instrumental case label. The difference between the paper's broad feature discussion and the actual source inventory must be retained as a compatibility question rather than silently normalized.

### 3.3 Verb morphology

MorAz models a substantially richer verbal system, including voice, ability, polarity, tense/aspect/mood-like categories, person, copular forms, and question marking. Its paper reports 15 verb classes used to constrain causative/passive selection.

For an initial AZERLANG experiment, verb inflection should **not** be allowed to control program structure. The first study should focus on nominal argument marking. Verb morphology can be considered later, after the nominal experiment has a stable semantic model.

## 4. Phonological and orthographic constraints

A compiler-facing morphology layer must account for surface-form alternations rather than treating suffixes as fixed strings.

### 4.1 Vowel harmony

The phonetic description reports nine Azerbaijani vowels and front/back harmony. Rounding harmony is more limited than front/back harmony, and loanwords may violate root-internal harmony while suffix vowels still follow the relevant phonological context.

Engineering implications:

- Store abstract morpheme features separately from their surface spellings.
- Do not implement harmony as a simplistic “all vowels in a word must match” rule.
- Determine suffix realization from a documented phonological context.
- Include loanwords and mixed-vowel roots in the test suite.
- Preserve the actual surface form and the abstract morphological analysis in diagnostics.

### 4.2 Consonant alternations and buffer segments

The MorAz paper describes archiphonemes for harmony and consonant alternations, and discusses context-dependent insertion of segments such as `y`, `n`, `ş`, and `s`. The source repository has separate two-level rules for vowel changes, voicing, epenthesis, and letter deletion.

Engineering implication: AZERLANG must not infer morphological features by suffix-string matching alone. A finite-state analyzer or a similarly explicit morphophonological component is more appropriate than a list of suffix regexes if the research later justifies morphology-aware syntax.

### 4.3 Orthographic scope

The MorAz paper states that its implementation handles Latin-script Azerbaijani used in Azerbaijan; it notes Arabic-script usage for Azerbaijani Turkish in Iran. For ANC's initial target, the working scope should be explicitly **standard Azerbaijan Latin orthography**, unless a later requirement broadens it. Cyrillic and Arabic-script input are not assumed to be supported.

## 5. MorAz feasibility audit

The MorAz repository and paper were inspected at source level.

### 5.1 Verified repository facts

- Public repository: `berkeozenc/MorAz`.
- Default branch: `master`.
- Root source includes `words.lexc`, `ninfl.lexc`, `vinfl.lexc`, `deriv.lexc`, `nounPred.lexc`, `num.lexc`, multiple `.twol` rules, and a Makefile.
- The Makefile builds an HFST finite-state transducer using `hfst-lexc`, `hfst-twolc`, `hfst-compose-intersect`, and conversion tools.
- The paper reports 2,707 verb roots, 35,547 nominal roots, 14,937 person names, and 929 adverbs.
- The paper reports 239 morphotactic rules and 67 states, plus separate rule counts for nominal inflection, verbal inflection, nominal predicates, and derivation.
- The repository metadata currently declares no license (`license: null`); no LICENSE file appeared in the inspected root listing.
- The repository's latest recorded push is 2018-04-24. The GitHub metadata's later `updated_at` field is not evidence of recent source maintenance.

### 5.2 Reported evaluation limitation

The paper evaluates 10,890 distinct Azerbaijani words from BBC Azerbaijani text after removing capitalized tokens and punctuation. It reports that MorAz returned no analysis for 23.92% of the input words; for analyzed words, the mean number of analyses was 1.96.

This is a historical evaluation on the authors' dataset and setup, not a current benchmark of the repository against modern corpora. It is nevertheless a concrete warning: a compiler cannot assume every valid user identifier or Azerbaijani word will receive an analysis.

### 5.3 Reuse decision

**Do not integrate MorAz as a dependency yet.**

Reasons:
1. No license is declared in the inspected repository metadata and root listing. Public availability and a paper's “open-source” description do not, by themselves, grant a clear software reuse license.
2. Its source build depends on HFST tooling; compatibility with the current ANC development environment has not been tested.
3. The published evaluation reports a non-trivial no-analysis rate.
4. The lexicon and morphophonological rules require independent validation against the precise standard variety and programming-language vocabulary AZERLANG intends to support.

Permitted next action for research: continue source inspection and create a small independent test set. Do not copy or redistribute MorAz source into ANC unless the licensing position is clarified.

## 6. Morphological ambiguity: concrete compiler risks

The following are illustrative ambiguity classes. They must be checked with native-speaker and grammar references before becoming normative test gold labels.

| Surface form | Possible analysis / interpretation | Compiler risk |
|---|---|---|
| `kitabı` | `kitab + Case:Acc` or `kitab + Poss:3sg` | Accusative object vs possessive noun |
| `evin` | `ev + Case:Gen` or `ev + Poss:2sg` | Possessor relation vs “your house” |
| `yaz` | Noun (“summer”) or verb imperative (“write”) | Part-of-speech ambiguity |
| Loanword + suffix | Root may not obey native root harmony, while suffix realization remains conditioned | False rejection by over-strict harmony rules |
| Unknown proper name + suffix | Productive suffix may be valid although the root is absent from a lexicon | Incorrect rejection of identifiers |

A morphology-aware parser must preserve multiple candidate analyses when justified. Type information may help resolve an ambiguity only if the language specification defines the rule and guarantees deterministic, explainable resolution. If multiple analyses remain valid, the compiler should report ambiguity rather than choose arbitrarily.

## 7. Architecture implications

A candidate processing design is:

`Source text → Lexer → Token stream → Morphology candidate analysis → Parser/ambiguity-aware parse → AST → Name resolution → Type checking → Elaboration → Core IR`

This is a candidate, not an architecture decision.

Two implementation placements remain open:

- **Pre-parser morphology:** tokens receive candidate morphological analyses before grammar parsing. This may help the parser but risks analyzing ordinary identifiers as natural-language words.
- **Parser-integrated morphology / delayed elaboration:** the parser retains alternatives and later semantic/type constraints resolve them. This resembles the research direction explored by Kip, so any AZERLANG contribution must be Azerbaijani-specific and precisely distinguished.

A third option is to keep the conventional parser and use morphology only in a separate opt-in syntax form. This is consistent with the hybrid direction documented in `AZERLANG_DESIGN_OPTIONS.md`.

## 8. Candidate minimal experiment — not yet implemented

The first experiment should compare a conventional explicit form against one morphology-aware form while producing exactly the same typed core representation.

Proposed target relation: a function argument with a recipient/target role, using a narrowly defined dative-marked nominal form.

Do not yet write a final surface syntax. First define:
- the abstract function signature;
- the semantic role represented by the case;
- whether the argument may be reordered;
- how multiple dative-marked arguments are distinguished;
- how optional, omitted, or implicit arguments behave;
- how ambiguity is diagnosed;
- how the conventional form expresses the same call.

### Proposed test categories

A 30-item provisional candidate set now exists at `benchmarks/azerlang/morphology_candidate_cases.json`. Its current composition is:

1. 6 basic nominal case forms.
2. 6 plural + case combinations.
3. 6 possessive + case combinations.
4. 6 verb-inflection examples.
5. 3 harmony/allomorphy examples.
6. 3 ambiguity candidates.

This is a candidate research dataset, not a validated benchmark. It does not yet include a dedicated loanword/unknown-identifier subtest. A preliminary source-based review is documented in `AZERLANG_MORPHOLOGY_CANDIDATE_REVIEW.md`; native-speaker and independent linguist validation remain outstanding.

## 9. Current findings

- Azerbaijani nominal morphology provides a structured feature inventory that could support a limited programming-language experiment.
- Case marking is potentially useful for selected argument relations, but it cannot be mapped naively to all function parameters or types.
- Vowel harmony, consonant alternations, possessive stacking, lexical ambiguity, and out-of-vocabulary identifiers are core compiler concerns.
- MorAz is a valuable prior-art implementation and source of hypotheses, but it is not yet a safe dependency for ANC because the inspected repository declares no license and the published evaluation reports coverage limitations.
- Kip remains direct prior art for morphology-driven syntax/type disambiguation; AZERLANG must articulate a specific Azerbaijani-language problem and measurable contribution beyond adapting the same general concept.

## 10. Status and next steps

- [x] Consulted a phonetic/linguistic description of Azerbaijani.
- [x] Recorded a first nominal case, number, and possession inventory.
- [x] Inspected MorAz paper and key implementation files.
- [x] Verified repository metadata, build approach, source layout, and absence of a declared license in inspected metadata/root listing.
- [x] Recorded MorAz's published no-analysis rate and average ambiguity count.
- [x] Identified ambiguity classes relevant to a compiler.
- [x] Conduct preliminary reference-based desk review of candidate annotations; record corrections and limitations in `AZERLANG_MORPHOLOGY_CANDIDATE_REVIEW.md`.
- [ ] Validate all illustrative ambiguity examples with a dedicated modern Standard North Azerbaijani grammar and native-speaker review.
- [ ] Clarify MorAz software licensing with authors or a clearly licensed release.
- [x] Create a 30-item provisional morphology candidate set (`benchmarks/azerlang/morphology_candidate_cases.json`); labels are not gold-standard validated.
- [x] Perform preliminary desk review against published Azerbaijani linguistic references and correct identified annotation issues.
- [ ] Independently validate and annotate the 30 candidate items with native-speaker and linguist review.
- [ ] Compare analyzer alternatives and assess HFST build feasibility.
- [ ] Specify a conventional baseline and one morphology-aware syntax prototype.
- [ ] Decide whether the hybrid design is justified by measured results.

**Status:** Initial morphology analysis documented. No AZERLANG implementation has been started. No final architecture or dependency decision has been made.


## 11. Candidate morphology test-set artifact

A 30-item provisional candidate dataset has been added at:

`benchmarks/azerlang/morphology_candidate_cases.json`

Coverage includes:
- Six core nominal case forms.
- Plural + case combinations.
- Possessive + case combinations.
- Selected present, past, negative, and future verb forms.
- Front/back vowel-harmony examples and a buffer-consonant example.
- Candidate lexical/morphological ambiguity cases.

**Important quality boundary:** the file is explicitly marked `candidate_research_data_not_gold_standard`. The segmentations and labels are working annotations, not verified gold labels. Grammar review and independent native-speaker validation remain outstanding. It has not been run against MorAz or another analyzer. It is not yet a benchmark result and no accuracy metric can be reported.


## 12. Preliminary candidate review update

The 30-item candidate set was reviewed against Campbell & King (2013), *Compendium of the World's Languages*, Azerbaijani entry, pp. 153–156, and Ghaffarvand Mokari & Werner (2017). The dataset was updated to version 0.1.2, including alternative analyses and sentence-context pairs for seven ambiguous/context-sensitive forms.

Notable changes:
- `kitabın` is now marked as a potential genitive / second-person possessive ambiguity.
- `qapıya` uses the suffix representation `-(y)a`, rather than treating the glide and vowel as two independent grammatical suffixes.
- `evinin` and `gələcək` remain context-sensitive candidates pending validation.

The review is documented in `research/AZERLANG_MORPHOLOGY_CANDIDATE_REVIEW.md`. The Cambridge phonetic description includes a Tabriz/South Azerbaijani recording basis; it is used only with that dialect-scope caveat. The dataset remains provisional and is not a gold standard.


The dataset now includes seven contextual disambiguation groups for `kitabın`, `qələmi`, `evinin`, `gələcək`, `kitabı`, `evin`, and `yaz`. These paired contexts illustrate how syntax or possessor pronouns can select among candidate readings. They remain provisional and require native-speaker validation.
