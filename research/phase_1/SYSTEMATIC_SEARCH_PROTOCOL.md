# Phase 1 — Systematic Literature Search Protocol

**Protocol version:** 0.1  
**Protocol date:** 2026-12-21  
**Status:** Search protocol drafted; database searches are pilot searches, not yet a completed systematic review.  
**Scope:** AZERLANG language design, morphology-aware semantics, Azerbaijani computational linguistics, and multilingual natural-language-to-code generation.

## 1. Research questions

- **RQ1:** What programming languages, compilers, interpreters, or educational environments use Azerbaijani or other Turkic-language syntax?
- **RQ2:** How have grammatical morphology, case, agreement, mood, or word order been integrated into programming-language parsing, elaboration, typing, or semantics?
- **RQ3:** What Azerbaijani morphological and computational-linguistic resources can support language tooling?
- **RQ4:** What multilingual natural-language-to-code benchmarks include Turkish, Azerbaijani, or related language families?
- **RQ5:** Which candidate ANC contributions remain insufficiently evaluated after comparison with the identified prior art?

## 2. Information sources

### Primary bibliographic databases
1. OpenAlex Works API — broad scholarly discovery and metadata.
2. Crossref REST API — DOI and publisher-deposited metadata.
3. ACL Anthology — computational linguistics and NLP proceedings.
4. ACM Digital Library — programming languages, HCI, software engineering.
5. IEEE Xplore — language tooling and computing education.
6. Google Scholar — supplementary discovery and citation chasing, not sole evidence.
7. Institutional repositories and theses databases — METU AVESIS, Bursa Technical University repository, and relevant Azerbaijani university repositories.

### Primary artifact sources
- Official project repositories and tagged releases.
- Authors' papers, appendices, and project documentation.
- Dataset cards and benchmark evaluation code.
- Patent databases (Google Patents, WIPO PATENTSCOPE, Espacenet) for a separate novelty check.

OpenAlex and Crossref are metadata discovery sources; they are not substitutes for reading primary papers. OpenAlex can search works by title, abstract, and full text where available. Crossref exposes publisher-deposited metadata through a public REST API.

## 3. Search date and reproducibility

- Initial protocol and pilot search date: 2026-12-21.
- Record exact query string, database, endpoint/interface, date, result count, export filename, and screening decision.
- Save raw JSON/CSV exports where terms of service permit.
- Repeat the search before manuscript submission and report the final search date.
- Database counts are dynamic and must not be treated as permanent facts.

## 4. Search strings

Search each database with its own syntax. Do not assume Boolean operators or phrase matching behave identically across services.

### A. Programming languages with Turkic/Azerbaijani syntax
- `"Azerbaijani programming language"`
- `"Azerbaijani syntax" compiler OR programming language`
- `"Turkish programming language" syntax compiler`
- `"programming language" Turkish syntax`
- `"Turkic" programming language design`
- `"native language" programming language education`
- `"natural language programming" Turkish OR Azerbaijani`

### B. Morphology-aware programming language design
- `morphosyntactic programming`
- `morphology-aware programming language`
- `grammatical case type system programming language`
- `case marking type-directed elaboration`
- `morphology type checking compiler`
- `agglutinative language programming language syntax`
- `finite-state morphology compiler parser`

### C. Azerbaijani computational linguistics
- `Azerbaijani morphology analyzer`
- `Azerbaijani morphological disambiguation`
- `Azerbaijani finite-state transducer`
- `Azerbaijani NLP resources corpus tokenizer`
- `Azerbaijani grammatical case suffix computational`
- `Azerbaijani language model code generation`

### D. Multilingual code generation and benchmarks
- `multilingual code generation benchmark natural language prompts`
- `Turkish code generation benchmark`
- `Azerbaijani code generation`
- `cross-lingual code generation Turkic`
- `prompt language effects code LLM`
- `natural language to code agglutinative languages`
- `HumanEval multilingual benchmark Turkish`

### E. Localization and computing education
- `programming language localization framework`
- `localized programming languages non-English syntax`
- `Turkish programming language education compiler`
- `Azerbaijani programming education language`

## 5. Inclusion criteria

Include a record if it satisfies at least one:
1. Presents a programming language, compiler, interpreter, parser, or IDE using Azerbaijani/Turkic syntax.
2. Integrates morphology or grammatical structure into programming-language semantics, type checking, parsing, or elaboration.
3. Provides an Azerbaijani morphological analyzer, lexicon, corpus, tokenizer, or related resource relevant to AZERLANG.
4. Evaluates code generation from Turkish/Azerbaijani or other non-English prompts.
5. Proposes a programming-language localization framework or evaluates localized programming education.
6. Is a thesis, peer-reviewed paper, technical report, or reproducible software artifact with directly relevant evidence.

## 6. Exclusion criteria

Exclude from the core evidence set:
- General language-learning apps with no programming-language or compiler contribution.
- Ordinary code translation between programming languages with no natural-language prompt dimension.
- General NLP work unrelated to code, morphology, parsing, or language resources.
- Promotional pages without technical evidence.
- Duplicate versions of the same work (retain the most authoritative version and link preprints).
- Search snippets that cannot be verified against a primary source.

Keep potentially relevant but weakly evidenced projects in a separate “discovery leads” list rather than treating them as verified prior art.

## 7. Screening and evidence levels

For every candidate, record:
- Exact title, authors, year, venue/institution, DOI or stable URL.
- Work type: paper, thesis, software, dataset, patent, or documentation.
- Language(s) covered.
- Technical contribution and architecture.
- Source inspected: abstract, full text, source code, tests, dataset, or documentation.
- Limitations and unresolved claims.
- Relevance to RQ1–RQ5.

Evidence labels:
- **E0 — Discovery lead:** search result or mention only.
- **E1 — Metadata/abstract verified:** bibliographic record and abstract inspected.
- **E2 — Full text inspected:** primary paper or thesis content reviewed.
- **E3 — Artifact inspected:** source, dataset, or executable artifact inspected.
- **E4 — Reproduced:** build, tests, or experiment independently run and recorded.

Do not describe E0/E1 evidence as a full technical audit. Distinguish author-reported claims from independently reproduced results.

## 8. Deduplication and citation chasing

- Deduplicate first by DOI, then normalized title + first author + year.
- Link preprint, proceedings, thesis, and software versions when they represent the same work.
- Inspect references of high-relevance papers (backward citation chasing).
- Search for later papers citing key works (forward citation chasing).
- Track conference versions and journal extensions separately where technical content differs.

## 9. Pilot search findings (2026-12-21)

This is a pilot set, not a complete database export.

| Work | Initial evidence level | Relevance |
|---|---|---|
| Tutar (2004), TPD | E1 | Turkish-syntax educational language, Java target |
| Bingöl et al. (2018), Chameleon | E2 | Turkish syntax, lexer/parser/IR/interpreter pipeline |
| Özenç et al. (2018), MorAz | E2/E3 (source audit documented separately) | Azerbaijani morphology resource |
| Swidan & Hermans (2023), localization framework | E1 pending full-paper extraction | Localization dimensions |
| Peng et al. (2024), HumanEval-XL | E2 abstract/proceedings metadata; artifact identified | 23 natural languages, including Turkish; multilingual code benchmark |
| Hatipoğlu (2024), Turkish-to-Python thesis | E1 | Transformer-based Turkish NL-to-code |
| Korkut et al. (2026), Kip | E2/E3 (paper and source audits documented separately) | Turkish morphology in typing and elaboration |
| İncidelen et al. (2026), EN-TR CodeBench | E1; dataset card inspected | Controlled English/Turkish prompt-language comparison |

### Important coverage note
HumanEval-XL lists Turkish among its 23 natural languages but does not list Azerbaijani. EN-TR CodeBench directly compares English, Turkish, and Turkish-localized prompt conditions. These projects establish relevant multilingual and Turkic-language benchmark prior art; they do not settle whether a distinct Azerbaijani benchmark contribution exists.

## 10. OpenAlex and Crossref API query templates

OpenAlex public API:
- Base: `https://api.openalex.org/works`
- Example: `https://api.openalex.org/works?search=morphosyntactic%20programming&per_page=25`
- For exact field targeting, use documented title/abstract search filters where appropriate.
- Record `meta.count`, date, query, and selected result fields.

Crossref REST API:
- Base: `https://api.crossref.org/works`
- Example: `https://api.crossref.org/works?query.title=Turkish%20programming%20language&rows=25`
- Inspect DOI, title, author, published date, container title, type, and link/URL.
- Crossref records may be incomplete or duplicated; verify the publisher or proceedings page.

Official API documentation:
- OpenAlex API: https://help.openalex.org/api/
- OpenAlex search: https://help.openalex.org/api/searching/
- Crossref REST API: https://www.crossref.org/documentation/retrieve-metadata/rest-api/

## 11. Current limits and next steps

This protocol does not claim systematic-review completeness. The pilot search used web-indexed discovery and primary-source checks; no complete OpenAlex/Crossref result exports, database-wide counts, formal dual screening, or patent search have yet been completed.

Next:
1. Execute each query in OpenAlex and Crossref and save result exports.
2. Screen titles/abstracts against inclusion criteria.
3. Inspect full text for all high-relevance records.
4. Run backward/forward citation chasing for Kip, Chameleon, TPD, HumanEval-XL, EN-TR CodeBench, and the localization framework.
5. Search patents separately.
6. Update the research-gap report only after screening and deduplication.


## 12. Additional Azerbaijani morphology prior art discovered in pilot search

**Ehsani, Razieh; Özenç, Berke; Solak, Ercan (2017).** *A FST Description of Noun and Verb Morphology of Azarbaijani Turkish*. Proceedings of the 13th International Conference on Finite State Methods and Natural Language Processing (FSMNLP 2017), pp. 62–68. DOI: 10.18653/v1/W17-4008.  
Primary source: https://aclanthology.org/W17-4008/

The paper describes a finite-state transducer (FST) for nominal and finite-verb morphology of Azerbaijani Turkish. It uses a hybrid design: slot-based paradigms for nominal inflection and optional FST paths for major parts of verb inflection. The authors describe Azerbaijani Turkish as agglutinative, with vowel harmony and consonant alternations at morpheme boundaries, and note that differences in morphotactics and phonology prevent directly reusing Turkish analyzers without adaptation.

The paper states that, to the authors' knowledge, it was the first FST implementation of Azerbaijani Turkish noun and finite-verb inflections. Treat this as the authors' scoped historical claim, not as a claim that no Azerbaijani morphology resources existed in any form.

**ANC implication:** MorAz (2018) must be read in continuity with this 2017 FST work, not treated as the starting point of Azerbaijani computational morphology. For AZERLANG, the existence of Azerbaijani FST morphology is established prior art. A proposed morphology subsystem should therefore specify what it adds beyond an analyzer: e.g. grammar-aware parse constraints, code-oriented morphological disambiguation, typed elaboration, or a verified interface between morphology and compiler semantics. The 2017 paper is linguistic-resource prior art, not a programming-language compiler.

Evidence level: **E2** (full conference paper inspected via ACL Anthology PDF metadata/text). Independent reproduction of the FST was not performed.

### Additional reference
9. Ehsani, R., Özenç, B., & Solak, E. (2017). A FST Description of Noun and Verb Morphology of Azarbaijani Turkish. In *Proceedings of FSMNLP 2017*, 62–68. https://doi.org/10.18653/v1/W17-4008


## 13. Pilot search log

The first indexed-discovery pilot and evidence register are recorded in `PILOT_SEARCH_LOG.md`. This log explicitly distinguishes web-indexed discovery from direct OpenAlex/Crossref API execution. No database-wide result counts or complete exports are claimed until those APIs are queried directly.


## 14. Additional pilot finding: Azerbaijani foundation models

The indexed pilot search located Isbarov et al. (SIGTURK 2024), *Open foundation models for Azerbaijani language*, ACL Anthology ID `2024.sigturk-1.2`, DOI `10.18653/v1/2024.sigturk-1.2`, OpenAlex ID `W4402683392`. The full paper was inspected. It reports the DOLLMA corpus (651.1 million words), aLLMA encoder models, a 64k WordPiece tokenizer, and Azerbaijani NLU benchmarks. See `AZERBAIJANI_FOUNDATION_MODEL_PRIOR_ART.md`.

This finding narrows AZERLM's potential research contribution: Azerbaijani corpus/model/NLU work is already established. A code-generation contribution must be evaluated through executable tasks and compiler/test feedback rather than NLU metrics alone.
