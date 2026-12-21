# Phase 1 — Pilot Search Log and Evidence Register

**Search session:** 2026-12-21  
**Protocol:** `SYSTEMATIC_SEARCH_PROTOCOL.md` v0.1  
**Status:** Pilot discovery log; not a completed systematic review.

## 1. Search execution notes

This session used indexed web discovery to identify and verify primary scholarly records. Direct OpenAlex and Crossref API endpoint URLs could not be retrieved through the current web retrieval interface. Therefore:
- No OpenAlex `meta.count` values are reported.
- No Crossref `total-results` values are reported.
- No complete database export or deduplicated database-wide corpus is claimed.
- OpenAlex and Crossref are retained as required next-stage databases, to be queried using a direct HTTP client or their web interfaces.

This distinction is deliberate: search-engine discovery is not equivalent to executing and exporting the underlying bibliographic database queries.

## 2. Pilot query log

| ID | Discovery query / target | Source used | Outcome |
|---|---|---|---|
| S01 | OpenAlex search: "Azerbaijani programming language" | Indexed web discovery; OpenAlex API URL inaccessible in this session | No API count/export; continue with direct API client |
| S02 | OpenAlex search: "Turkish programming language" | Indexed web discovery; OpenAlex API URL inaccessible in this session | Primary TPD and Chameleon records located |
| S03 | OpenAlex search: morphosyntactic programming | Indexed web discovery; Kip paper surfaced | Kip paper verified as high-relevance prior art |
| S04 | OpenAlex search: "Azerbaijani morphology" | Indexed web discovery; ACL Anthology surfaced | 2017 FST paper and MorAz prior art confirmed |
| S05 | OpenAlex search: "Turkish code generation" | Indexed web discovery; ACL Anthology surfaced | EN-TR CodeBench located |
| S06 | Crossref title query: Azerbaijani programming language | Crossref API URL inaccessible in this session | No Crossref count/export; verify DOI records individually |
| S07 | Exact title: "A FST Description of Noun and Verb Morphology of Azarbaijani Turkish" | ACL Anthology primary record | E2 bibliographic record and paper identified; DOI 10.18653/v1/W17-4008 |
| S08 | Exact title: "Chameleon Turkish Programming Language" | DergiPark primary record and full issue PDF | E2; DOI 10.31590/ejosat.442334 |
| S09 | Exact title: "A programming language for beginners based on Turkish syntax" | METU AVESIS institutional record | E1; thesis metadata and abstract verified |
| S10 | Exact title: "The Cost of Asking in Turkish: Prompt Language Effects on Code LLMs" | ACL Anthology primary record | E1; 2026 paper metadata and abstract verified |
| S11 | Exact title: "Morphosyntactic Programming: Case, Mood, and Type-Directed Disambiguation for Turkish-Like Syntax" | Authors' paper PDF | E2; paper inspected in earlier audit |

## 3. Primary records confirmed in this pilot

| Record | Year | Work type | Evidence level | Core relevance |
|---|---:|---|---|---|
| Ehsani, Özenç & Solak — Azerbaijani Turkish FST morphology | 2017 | Conference paper | E2 | Azerbaijani nominal and finite-verb morphology |
| Bingöl et al. — Chameleon Turkish Programming Language | 2018 | Journal article | E2 | Turkish syntax, compiler/interpreter and cross-platform execution |
| Tutar — TPD | 2004 | Master's thesis | E1 | Turkish-syntax programming language and Java target |
| İncidelen et al. — EN-TR CodeBench | 2026 | Workshop paper | E1 | Turkish prompt language and code LLM benchmark |
| Korkut, Keles & Akdemir — Kip | 2026 | Research paper/software | E2/E3 in separate audit | Morphology-guided typing and elaboration |
| Özenç, Ehsani & Solak — MorAz | 2018 | System demonstration/software | E2/E3 in separate audit | Azerbaijani morphological analyzer |

## 4. Primary-source verification notes

### Ehsani et al. (2017)
ACL Anthology confirms authors, venue, pages 62–68, year, and DOI. The paper describes a hybrid FST approach to Azerbaijani Turkish nominal and finite-verb morphology. It explicitly notes non-trivial morphotactic and phonological differences from Turkey Turkish. This supports treating Azerbaijani morphology as established computational-linguistics prior art, not as an ANC invention.

### Chameleon (2018)
DergiPark confirms article type, authors, issue, publication date, pages, and DOI. The full issue PDF was used in the earlier architecture review. Do not infer current source-code availability or reproducible build status from the paper alone.

### TPD (2004)
METU AVESIS confirms master's thesis, author, institution, year, language, and abstract. Full thesis implementation details remain unverified.

### EN-TR CodeBench (2026)
ACL Anthology confirms the 60-problem / 811-unit-test benchmark and the English, Turkish, and Turkish-localized prompt conditions. Full experimental details and benchmark artifact status require separate inspection.

## 5. Search quality and limitations

1. Search queries were exploratory and not exhaustive.
2. Search-engine result ranking may omit relevant works.
3. The pilot has no documented OpenAlex or Crossref result counts.
4. No formal two-reviewer screening has been conducted.
5. Citation chasing is incomplete.
6. Patent databases have not yet been searched.
7. Non-English publications may be missed by English-only queries; Turkish and Azerbaijani query variants must be added.
8. No negative claim such as “no Azerbaijani programming language/compiler exists” is supported by this pilot.

## 6. Next execution batch

1. Run the protocol queries directly against OpenAlex `/works`, storing query, timestamp, `meta.count`, selected fields, and raw JSON.
2. Run Crossref `/works` title queries and DOI lookups for each identified paper.
3. Add Turkish and Azerbaijani-language query variants:
   - `Türkçe sözdizimli programlama dili`
   - `Türkçe programlama dili`
   - `Türkçe doğal dil kod üretimi`
   - `Azerbaycanca programlama dili`
   - `Azərbaycan dilində proqramlaşdırma dili`
   - `Azərbaycan dilinin morfoloji analizi`
   - `morfoloji analizator Azərbaycan dili`
4. Search ACM, IEEE, Google Scholar, theses repositories, and patent databases.
5. Export and deduplicate records by DOI, then normalized title/author/year.
6. Update the evidence register and research-gap hypotheses only after screening.


## 7. Additional Azerbaijani foundation-model record

| Record | Year | Work type | Evidence level | Core relevance |
|---|---:|---|---|---|
| Isbarov et al. — Open foundation models for Azerbaijani language | 2024 | SIGTURK conference paper | E2 | DOLLMA corpus (651.1M words), aLLMA encoder models, Azerbaijani NLU datasets and benchmark |

Primary record: https://aclanthology.org/2024.sigturk-1.2/ ; DOI 10.18653/v1/2024.sigturk-1.2 ; OpenAlex ID W4402683392. The paper and associated dataset cards were inspected. This is prior art for Azerbaijani corpus/model/NLU benchmark development, not evidence of code-generation capability.


## 8. AZ-Eval and TurkicNLP (2026-12-21)

| Record | Evidence | Finding | Audit limitation |
|---|---|---|---|
| AZ-Eval v0.1.0, Zenodo 22050777 | E2 | 356 parallel Azerbaijani-English factual QA items; morphology aliases; nested normalization; human verification | Version-specific archive not independently executed |
| AZ-Eval v2.0.1, Zenodo record 22695092 | E2 | Zenodo description reports 1,006 items, 708 control items, 200-item second-annotator sample with 93.5% agreement, raw outputs and 37 model evaluations | Release DOI/manifest and archive need exact metadata reconciliation; GitHub main README/HF card still expose 356-item snapshot |
| TurkicNLP, GitHub/arXiv | E2 | Turkic-wide toolkit with Azerbaijani scripts, FST/neural morphology, POS/lemma/dependency and transliteration components | Source README/roadmap inspected; no local install or independent Azerbaijani evaluation |

Primary artifacts: https://zenodo.org/records/22050777 ; https://zenodo.org/records/22695092 ; https://github.com/nihatgaribli/AZ-Eval ; https://huggingface.co/datasets/nihatgaribli/az-eval ; https://github.com/turkic-nlp/turkicnlp ; https://arxiv.org/abs/2602.19174 .

AZ-Eval is factual short-answer QA, not code generation. It is prior art for parallel AZ/EN evaluation, morphology-aware aliases, and script normalization. TurkicNLP is optional NLP infrastructure, not a compiler; its own roadmap reports low Azerbaijani Apertium coverage and segmentation-evaluation limitations. See `AZ_EVAL_TURKICNLP_PRIOR_ART_AUDIT.md`.


## 9. Source-level repository audit (2026-12-21)

| Repository | Evidence | Source-level result | Limitations |
|---|---|---|---|
| AzLang (`AzLangProgramingLanguage/AzLang`) | E2 | Current main tree inspected; Rust tokenizer/parser/AST/validator/transpiler/compiler crates; English keyword table; FASM/ELF64 target documented | Multiple `todo!()` paths and `transpile_module()` empty; no build/test execution; docs and source completeness differ |
| Nasimi (`arazgray/nasimi`) | E2 | Current `nasimi.py`, AZJ/AZB maps, README/docs inspected; Python tokenize + regex phrase rewrite + keyword map + runpy; MIT | No independent parser/type system/runtime; regex pre-pass requires edge-case tests; no sandbox; no execution tests in this audit |
| az-lang-nlp (`az-ai-labs/az-lang-nlp`) | E2 | Go NLP toolkit; morphology FSM/backtracking, Azerbaijani casing, transliteration, tokenizer; Apache-2.0; Go 1.25.7 | Not a compiler; partial Azerbaijani-only ComposeNFC (explicitly not full NFC); morphological ambiguity/over-stemming documented; no local tests run |

Source snapshots: AzLang tree `a6fd9ae0f427de192ddaa761d4cb254c227fac39`; Nasimi tree `15a31a91e476822d77d66a11b06b1c82bff24831`; az-lang-nlp commit `9341272f87ad32763563cf1cc40bb7b7ff41e9c9`. Full analysis: `AZLANG_NASIMI_AZLANG_NLP_SOURCE_AUDIT.md`.
