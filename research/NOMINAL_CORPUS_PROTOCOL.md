# Azerbaijani Nominal Morphology Corpus Protocol

**Status:** Protocol draft; no corpus examples are accepted by this document alone.  
**Date:** 2026-12-21  
**Scope:** Standard written Azerbaijani nominal morphology for validating the ANC/AZERLANG prototype.

## 1. Purpose

Create a small, manually reviewed, source-traceable evaluation set for noun number, possessive marking, and case. The corpus is intended to test descriptive coverage and expose errors; it is not a complete Azerbaijani lexicon or a claim of comprehensive grammatical coverage.

The initial corpus must be kept separate from implementation fixtures. Rules must not be changed merely to make the implementation pass the corpus.

## 2. Evidence policy

Each accepted item must have:
- a stable item ID;
- lemma and observed surface form;
- a gloss or concise English explanation;
- a source identifier and exact page/section/example location;
- source type (grammar, dictionary, corpus, academic study, educational material);
- register/variety label where known;
- human-reviewed segmentation and feature labels;
- an uncertainty note when the source does not determine a unique analysis.

Evidence priority:
1. Contemporary descriptive grammars and peer-reviewed linguistic descriptions of Standard Azerbaijani.
2. Published Azerbaijani dictionaries and edited text corpora with traceable examples.
3. Academic papers that explicitly identify their variety, method, and data.
4. Teaching materials for supplementary examples only.
5. Unattributed web examples are discovery leads, never sole evidence for a rule.

Do not silently combine Standard Azerbaijani, South Azerbaijani, dialectal speech, historical forms, and informal online writing.

## 3. Initial annotation schema

One JSONL record per attested surface form and intended analysis:

```json
{
  "id": "AZNOM-0001",
  "lemma": "ev",
  "surface": "evlərimdə",
  "segmentation": ["ev", "-lər", "-im", "-də"],
  "features": {
    "pos": "NOUN",
    "number": "PL",
    "possessive": "1SG",
    "case": "LOC"
  },
  "gloss": "in my houses",
  "variety": "Standard Azerbaijani",
  "register": "neutral",
  "source_id": "SRC-001",
  "source_locator": "chapter/page/example",
  "attestation_type": "explicit_example",
  "analysis_status": "reviewed",
  "notes": ""
}
```

Allowed initial feature values:
- number: `SG`, `PL`
- possessive: `NONE`, `1SG`, `2SG`, `3SG`, `1PL`, `2PL`, `3PL`, `UNCERTAIN`
- case: `NOM`, `GEN`, `DAT`, `ACC`, `LOC`, `ABL`, `UNCERTAIN`

The corpus schema deliberately includes possessive values not yet implemented by the prototype. The evaluation data must describe the language, not be constrained by current code coverage.

For ambiguous surface forms, create one record per supported analysis and give them the same surface-form group ID in a future schema revision. Never delete a linguistically plausible analysis just because the prototype cannot represent it.

## 4. Sampling plan

Build the first manually reviewed set in controlled batches:

- 30 singular noun forms across the six cases;
- 30 plural noun forms across the six cases;
- 30 possessive forms, balanced across available persons and vowel-final/consonant-final stems;
- 20 mixed-vowel and loanword stems;
- 20 potentially ambiguous surface forms;
- 10 negative or out-of-scope examples (e.g. unsupported variety, malformed form, or non-nominal item).

These are target counts, not claims about current dataset size. Do not fill quotas with invented forms. If an adequately sourced example cannot be found, leave the slot empty and record the gap.

## 5. Separation of linguistic layers

Keep the following distinct:
- orthographic form;
- phonetic realization;
- morphological segmentation;
- morphosyntactic features;
- syntactic function;
- dialect/register metadata.

In particular, do not encode dialectal consonant alternations as standard spelling rules without independent Standard Azerbaijani evidence. Do not assume that a suffix selector alone establishes a complete inflection paradigm.

## 6. Quality control

Every accepted item requires:
1. a traceable source locator;
2. a checked lemma and exact surface spelling;
3. a reviewed segmentation;
4. reviewed feature labels;
5. an explicit variety/register label or `unknown`;
6. a note for homonymy or unresolved ambiguity.

A second review should be performed for all ambiguous forms and for any item used to justify a new implementation rule.

## 7. Evaluation design

Keep the data in three logical partitions:
- development: examples used while designing or debugging rules;
- validation: examples used to compare alternative rule analyses;
- held-out test: examples not used to change the implementation.

Do not report accuracy until the dataset has sufficient reviewed items and the scoring policy for ambiguous analyses is defined. Report exact-match and ambiguity-aware scores separately. Record false positives as well as false negatives.

## 8. Known prototype gaps

The current prototype's supported possessive inventory is limited to `NONE`, `1SG`, `2SG`, and `3SG`. Its nominal case inventory is six cases. It does not yet provide a complete lexicon, comprehensive noun-class exceptions, or full standard/dialect phonological modelling. These gaps must remain visible in reports.

## 9. Source register (initial candidates)

- `SRC-001`: George L. Campbell and Gareth King, *Compendium of the World's Languages*, 3rd ed. (Routledge, 2013), Azerbaijani entry. The available preview describes the plural marker `lar/lər`, gives `evlər`, and lists noun case and possessive forms. Use as a secondary reference; verify bibliographic/page details against an accessible edition before quoting exact paradigms.
- `SRC-002`: *A Brief Introduction to the Azerbaijani Language*, Peace Corps/Azerbaijan. The available PDF includes possessive paradigms and example forms. Treat as pedagogical support, not the sole authority for a grammatical generalization.
- `SRC-003`: Jala Garibova and Sabina Aliyeva, *A Grammar of Contemporary Azerbaijani*. Search results expose discussion of noun number and six cases, but the full edition and exact page references must be checked before corpus annotation.
- `SRC-004`: Universal Dependencies, Azerbaijani language documentation and Azerbaijani-TueCL treebank. Useful for corpus/annotation conventions and a seven-case inventory that includes COM/INS; this differs from the six-case inventory used by the current prototype and requires investigation rather than silent normalization.
- `SRC-005`: George L. Campbell and Gareth King, *Compendium of the World's Languages*, 3rd ed. (Routledge, 2013), Azerbaijani entry, for the current documented plural baseline. This duplicates SRC-001's bibliographic work and should be consolidated after source verification.
- `SRC-006`: Öztopçu, *Elementary Azerbaijani*, Unit 7, p. 79 (PDF pagination), plus the possessive-suffix section cited in seed record AZNOM-0027. Teaching grammar; retain as candidate evidence until edition metadata and the exact page for the possessive example are checked. The AZNOM-0027 form is an analogical derivative, not a directly attested surface example.
- `SRC-007`: *Teach Yourself Azeri*, suffix-order section. Teaching material cited for plural + possessive + case combinations. Full author, edition, publisher, year, and page locator remain unverified; use only as provisional candidate evidence until bibliographic verification.


## 11. Case inventory decision: keep the prototype's six-case core for now

The initial comparison does **not** justify adding COM/INS as a seventh productive nominal case in the current Standard Azerbaijani core.

Evidence is mixed because sources describe different things:

- *A Grammar of Contemporary Azerbaijani* (Garibova and Aliyeva) explicitly describes six grammatical cases: nominative, genitive, dative, accusative, locative, and ablative.
- A 2023 dissertation abstract hosted by the Azerbaijan Supreme Attestation Commission also states that modern Azerbaijani generally has a six-case system and describes instrumental-comitative traces in adverbs such as *yazın*, *yayın*, and *güzün*.
- A 2025 article on the historical instrumental case describes it as archaic in literary Azerbaijani and retained in stabilized lexical forms.
- Universal Dependencies lists COM among its seven case values and its Azerbaijani-TueCL treebank contains forms such as *qardaşıynan* and *yoldaşıynan*. This is an annotation inventory for a corpus whose examples include colloquial/non-standard spellings; it is not, by itself, proof that Standard Azerbaijani has a seventh productive inflectional case.
- A recent linguistic description treats Standard Azerbaijani comitative expressions such as *mənimlə* as postpositional/clitic constructions, which is another reason not to conflate every “with” expression with a productive noun case.

**Provisional engineering decision:** retain the six-case inventory in `MorphFeatures` and `FunctionParameter`. Do not add `COM` or `INS` to the core case enum yet. Represent comitative meaning separately in a future adposition/clitic layer, unless a reviewed Standard Azerbaijani grammar establishes a productive inflectional paradigm that warrants a different analysis.

**Important qualification:** this is a scoped implementation decision, not a claim that comitative/instrumental meanings or historical markers do not exist in Azerbaijani. Historical, lexicalized, dialectal, colloquial, postpositional, and corpus-annotation evidence must be preserved as separate phenomena.

### Follow-up evidence required

1. Inspect the full Garibova and Aliyeva grammar and record the exact edition, publication details, and page range for the six-case statement and paradigms.
2. Inspect the full 2025 historical instrumental article and verify its exact examples and conclusions.
3. Inspect the UD Azerbaijani-TueCL metadata and individual sentence contexts before deciding whether each COM-tagged form is dialectal, colloquial, cliticized, or standard.
4. Add a separate annotation field such as `construction_type` (e.g. `INFLECTIONAL_CASE`, `POSTPOSITION`, `CLITIC`, `LEXICALIZED`, `DIALECTAL`) before importing comitative examples into the corpus.

## 10. Immediate next actions

1. Verify full bibliographic metadata and page locators for SRC-001 through SRC-004.
2. Keep the six-case core provisionally; investigate comitative/instrumental as a separate construction layer and record the evidence listed in Section 11.
3. Obtain a legally usable source of attested Azerbaijani noun forms.
4. Add only source-located items to a versioned JSONL corpus.
5. Generate implementation tests from the reviewed corpus without treating generated tests as independent linguistic evidence.


## 12. Source-variety correction for the first seed batch

A provenance review identified an important scope issue. The work by Parisa Erfani is *Azeri Morphosyntax: The Influence of Persian on a Turkic Language* (MA thesis, Simon Fraser University, 2012). Its fieldwork was conducted with speakers in Tabriz, Iran, and the thesis explicitly studies Iranian Azeri. It must therefore **not** be treated as direct evidence for the Standard Azerbaijani variety used as the target of this protocol.

Correct source register:
- `SRC-001`: Campbell and King, *Compendium of the World's Languages*, 3rd ed. (2013), Azerbaijani entry. The preview explicitly gives `ev` → `evlər` and a summary of plural and possessive morphology (p. 154 in the preview). This is a secondary description; confirm edition pagination before formal citation.
- `SRC-002`: Peace Corps/Azerbaijan, *A Brief Introduction to the Azerbaijani Language*. Pedagogical source for possessive paradigms and examples.
- `SRC-003`: Parisa Erfani, *Azeri Morphosyntax: The Influence of Persian on a Turkic Language*, MA thesis, Simon Fraser University, 2012. Iranian Azeri; Tabriz fieldwork. Use only for comparative/variety-specific research, not as an in-scope Standard Azerbaijani gold example.
- `SRC-004`: Universal Dependencies Azerbaijani documentation and Azerbaijani-TueCL treebank. Corpus evidence requiring individual sentence and variety/register review.
- `SRC-005`: Garibova and Aliyeva, *A Grammar of Contemporary Azerbaijani*. Keep bibliographic/page details pending direct verification; do not assign it to SRC-003.

**Seed-batch correction:** the records sourced from SRC-003 are retained only as comparative reference records. They are marked `variety: Iranian Azerbaijani` and `analysis_status: out_of_scope_reference`; they must be excluded from Standard Azerbaijani evaluation and from training rules for the Standard Azerbaijani core unless independently re-attested in an in-scope source. The single Campbell & King example `evlər` remains a provisional Standard Azerbaijani candidate.


## 13. Suffix order and possessive/case interaction

A directly accessible Azerbaijani teaching grammar (Öztopçu, *Elementary Azerbaijani*, Unit 7, p. 79 in the PDF pagination) explicitly gives the order:

`stem → plural → possessive → case`

It also supplies sentence examples:
- `evinizi` — definite object form, analysed as `ev + -(I)nIz + -(n)I`;
- `evinizə` — dative, `ev + -(I)nIz + -(y)A`;
- `evinizdə` — locative, `ev + -(I)nIz + -dA`;
- `evinizdən` — ablative, `ev + -(I)nIz + -dAn`;
- `məktəbində` — locative after third-person possessive, with a linking `n`.

These are **candidate examples** from a teaching grammar, not yet accepted gold items. The same source explicitly says the buffer consonant after third-person possessive is `n`, whereas first/second-person possessive forms take the case suffix directly in the examples above.

Implementation implications:
1. The morphological representation must preserve suffix order; case cannot be attached before possessive marking in these forms.
2. A single surface form should retain the observed spelling and a separate segmented representation.
3. The third-person linking `n` is a morphophonological boundary phenomenon and must not be generalized to first/second-person possessors.
4. The corpus feature `possessive` identifies the possessor person/number, not merely a unique suffix string.
5. Distinguish possessor number from possessed-noun number. For example, `onların kitabı` and `onların kitabları` differ in the number of possessed objects; the third-person possessive morphology does not map one-to-one to a simple `3PL` suffix category.

### 13.1 Annotation schema clarification

For future records, retain the current `features.possessive` as the possessor agreement label (`1SG`, `2PL`, etc.), but add:
- `possessed_number`: `SG` or `PL`;
- `possessor_number`: `SG`, `PL`, or `UNKNOWN`;
- `possessive_exponent`: the actual exponent sequence (e.g. `-ı`, `-ları`, `-ımız`).

This prevents the ambiguity in third-person forms from being hidden inside a single label. Existing records should be migrated only after a reviewed mapping, not by blind string replacement.


## 14. Plural + possessive + case: attested order and ambiguity

The accessible teaching grammar *Teach Yourself Azeri* explicitly states the order `plural → possessive → case` and gives the following combinations:
- `kitab-lar-ınız-da` — in your (plural/formal) books;
- `uşaq-lar-ım-a` — to my children;
- `məktub-lar-ın-ı` — your letters (definite direct object);
- `universitet-lər-imiz-dən` — from our universities.

The same passage states that third-person possessors take a linking `-n-` before case suffixes, including consonant-initial case suffixes. This needs careful implementation: the linker is conditioned by third-person possessive morphology, not simply by whether the following case suffix begins with a vowel.

A second reference, *Elementary Azerbaijani* (Öztopçu), gives `küçələrindən` and explicitly notes the `n` buffer after possessive suffixes. These sources support the ordering principle, but the corpus must retain each source's orthography and analysis separately.

### 14.1 Corpus examples added as candidates

The new candidate records are:
- `evlərimizdə`: `ev + -lər + -imiz + -də`;
- `kitablarımızın`: `kitab + -lar + -ımız + -ın`;
- `kitablarınızda`: `kitab + -lar + -ınız + -da`;
- `uşaqlarıma`: `uşaq + -lar + -ım + -a`;
- `universitetlərimizdən`: `universitet + -lər + -imiz + -dən`.

These are source-backed candidates, not yet gold items. Review stem allomorphy and spelling carefully (especially `uşaq` → `uşaqlar`), and do not infer that every plural/possessive/case combination is productive solely from these examples.

### 14.2 Third-person possessive: two distinct analyses

Do not label every `-ları/-ləri` sequence as a single third-person-plural possessive exponent without context. The sources distinguish:
- singular possessed item with plural possessor: `onların evi`;
- plural possessed item with plural possessor: `onların evləri`;
- plural possessed item with singular possessor: `onun evləri`.

Consequently, a bare surface form such as `evləri` may be ambiguous. The corpus must represent possessor number and possessed-noun number separately, and preserve multiple analyses where context does not disambiguate.

For this reason, `features.number` remains the number of the possessed noun, while `features.possessive` should be treated as a compact possessor-agreement label only where the analysis is clear. The extended fields `possessed_number`, `possessor_number`, and `possessive_exponent` are recommended for the next schema version.


## 15. Code-to-grammar gap review (2026-12-21)

A read-only review of `prototype/morph_typecheck.py` against the possessive/case paradigms above identifies the following implementation gaps. No grammar rule should be changed until each gap has a source-backed regression test.

1. **Plural possessed nouns with 1PL/2PL possessors:** `_plural_analysis_candidates` currently generates only `1SG`, `2SG`, and `3SG` possessive candidates. It cannot currently analyse forms such as `evlərimizdə` or `kitablarınızda`, although the documented suffix sequence is plural + possessive + case.
2. **3PL possessor representation:** the current scalar `possessive` field cannot distinguish possessor number from possessed-noun number. The grammar sources explicitly distinguish `onların evi` (singular possessed noun) from `onların evləri` (plural possessed noun); the latter uses the plural possessed form. Do not map every `-ları/-ləri` string to one unambiguous `3PL` value.
3. **Third-person linker scope:** current code inserts linker `n` before DAT/LOC/ABL in the 3SG possessive branch. This matches the cited examples `evinə`, `evində`, `evindən`. GEN/ACC require their own boundary analysis and must not be handled by a broad rule that blindly inserts `n`.
4. **Plural possessive case tests:** existing tests cover `evlərimdə`, `evlərində`, and `evlərinə`, but these do not establish complete 1PL/2PL support. Add explicit expected tests for `evlərimizdə`, `kitablarımızın`, `kitablarınızda`, and `universitetlərimizdən` only after source/segmentation review.
5. **Schema migration:** keep `number` as the number of the possessed noun. Add explicit `possessor_number` and `possessed_number` only in a versioned schema change; preserve backward compatibility for current `Analysis` and `MorphFeatures` consumers until migration tests exist.

Source comparison:
- Öztopçu, *Elementary Azerbaijani*, Unit 3, possessive suffixes section, explicitly contrasts `onların evi` and `onların evləri`, states that case endings follow possessive suffixes, and identifies `n` as the buffer consonant in examples such as `küçələrindən`.
- Peace Corps/Azerbaijan, *A Brief Introduction to the Azerbaijani Language*, p. 9, gives `onların bacısı` and contrasts singular/plural possessed forms `kitabı/kitabları`, `dəftəri/dəftərləri`, `yazısı/yazıları`.
- Campbell and King, *Compendium of the World's Languages*, 3rd ed., p. 154, summarizes possessive endings and plural marking.
  
**Decision:** do not extend the runtime model in this commit. First create a versioned feature-schema proposal and source-derived tests; then implement 1PL/2PL and 3PL analyses in isolated steps.


## 16. Versioned feature-schema proposal

A separate draft has been added at `research/NOMINAL_MORPH_FEATURE_SCHEMA_V2.md`. It separates possessed-noun number from possessor number and possessive person, defines ambiguity representation, and proposes backward-compatible migration. The schema is not adopted by runtime code. Adoption requires verified corpus evidence, ambiguity groups, migration tests, and a full test run.


## 17. Source-register reconciliation after validator run (2026-12-21)

The first validator run parsed all 30 seed records without structural errors. It reported 10 undeclared-source warnings for records AZNOM-0021 through AZNOM-0030: the corpus used SRC-006, SRC-007, and SRC-008 while the source register stopped at SRC-005.

The register now declares SRC-006 and SRC-007 as provisional teaching-material references, with incomplete bibliographic metadata explicitly visible. Record AZNOM-0027 was reassigned from the undeclared SRC-008 to SRC-006 because its locator names *Elementary Azerbaijani*. It remains a `derived_example`, not an explicit attestation: `kitablarımızın` is an analogical target form derived from the source phrase `paltar-lar-ımız-ın rəng-lər-i`. It must not be counted as a directly attested token or accepted gold item without independent confirmation.

The seven Iranian Azerbaijani records remain correctly marked `out_of_scope_reference`; their warnings are expected and are not validator failures. The remaining seed records are candidates, not gold data. A structurally clean report does not certify linguistic correctness or source-page verification.

## 18. Segmentation and allomorphy policy

The seed corpus uses a versioned draft policy for separating surface spelling, morphological segmentation, and morphophonological explanation. See `research/NOMINAL_SEGMENTATION_ALLOMORPHY_POLICY.md`. Literal concatenation of the segmentation array is not a validator invariant: suffix allomorphy, linkers, and stem alternations must be represented explicitly and supported by evidence. No runtime rule should be inferred from a candidate record alone.
