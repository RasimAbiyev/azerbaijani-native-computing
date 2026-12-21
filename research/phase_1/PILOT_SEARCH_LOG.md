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
