# AZ-Eval and TurkicNLP: Focused Prior-Art Audit

**Review date:** 2026-12-21  
**Status:** Public primary artifacts inspected. No independent installation, model run, or dataset reproduction was performed.

## 1. AZ-Eval — Azerbaijani-English LLM evaluation

### 1.1 Identified versions and artifact discrepancy

AZ-Eval is a directly relevant Azerbaijani LLM evaluation project by Nihat Garibli (Baku State University).

The public artifacts expose at least two version states:

| Artifact | Version / size | DOI | What was verified |
|---|---:|---|---|
| Zenodo record 22050777 | v0.1.0, 356 items | 10.5281/zenodo.22050777 | Zenodo metadata and dataset description |
| Hugging Face `nihatgaribli/az-eval` | 356 items | links to v0.1.0 / concept DOI | Dataset card and schema |
| GitHub `nihatgaribli/AZ-Eval` main README | 356 items | concept DOI 10.5281/zenodo.22050776 | Raw README retrieved |
| Zenodo record 22695092 | v2.0.1, 1,006 items | 10.5281/zenodo.22695076 (concept DOI should be checked on record) | Zenodo metadata and description |
| AMD Developer Community announcement (2026-12-08) | 1,006 items | 10.5281/zenodo.22695092 | Author announcement, not the canonical dataset record |

**Important version-control issue:** the 356-item GitHub README/Hugging Face snapshot and the 1,006-item Zenodo v2.0.1 deposit are not the same dataset version. The 2026-12-08 announcement links DOI 10.5281/zenodo.22695092; the Zenodo record surfaced for the 1,006-item v2.0.1 release is record 22695092 and reports 1,006 items. Treat the announcement's DOI as a provisional link until the record's DOI metadata is checked. Before using or citing exact sample sizes, resolve the canonical v2.0.1 DOI and retrieve the release archive/manifest. Do not describe the GitHub main README as if it already documents all 1,006 items.

### 1.2 v0.1.0 design (356 items)

The v0.1.0 dataset is a parallel Azerbaijani-English short-answer factual QA benchmark:
- Each item has Azerbaijani and English questions, and corresponding gold answers.
- 356 items; one test split.
- 255 manually authored and 101 generated from Wikidata templates, with human verification.
- Includes answer aliases generated with Azerbaijani inflection rules.
- Four nested scoring normalizations separate strict matching, morphology, diacritics, and transliteration.
- Dataset card reports CC BY 4.0; accompanying GitHub code reports MIT. Verify licenses on the exact release before reuse.

It measures factual short-answer QA and orthographic/morphological effects. It is **not** a code-generation benchmark and does not evaluate executable programs, compiler diagnostics, or program semantics.

### 1.3 v2.0.1 deposit (1,006 items)

The Zenodo v2.0.1 description reports:
- 1,006 short-answer items in parallel Azerbaijani and English.
- 708-item control stratum described as universal facts.
- Human verification as a build gate for every item.
- Independent second-annotator review of a stratified sample of 200 items, with 93.5% agreement.
- Raw model responses, evaluation pipeline, and regenerated result tables.
- Results across 37 models.
- A reported Azerbaijani-English performance gap concentrated in open models up to 8B parameters.

These are author-reported results and metadata, not independently reproduced by this audit. The exact archive, schema, category counts, and version-specific license should be checked before detailed quantitative comparisons.

### 1.4 Implications for AZ-CodeBench

AZ-Eval establishes prior art for:
- parallel Azerbaijani-English evaluation;
- morphology-aware answer aliases;
- nested normalization to isolate diacritic and script effects;
- human verification gates;
- paired model comparisons and statistical testing.

ANC must not claim novelty for these ideas in isolation.

AZ-CodeBench remains distinguishable only if it evaluates programming-specific capabilities, for example:
1. executable code generation from Azerbaijani prompts;
2. compilation and runtime correctness;
3. semantic equivalence and hidden tests;
4. morphology-controlled prompt variants with identical intent;
5. error taxonomy across parsing, typing, runtime, and logic;
6. reproducible baselines and human-validated task specifications.

Do not duplicate AZ-Eval's QA dataset or imply that it evaluates code.

## 2. TurkicNLP — relevant infrastructure, not a programming-language compiler

**Repository:** https://github.com/turkic-nlp/turkicnlp  
**Documentation:** https://turkic-nlp.github.io/toolkit/  
**Paper:** https://arxiv.org/abs/2602.19174  
**License:** repository README identifies Apache-2.0 for the library; separately downloaded Apertium data are GPL-3.0.

The repository README and roadmap were inspected.

### 2.1 Azerbaijani coverage stated by the project

The toolkit documents:
- Azerbaijani Latin and Cyrillic script support;
- rule-based tokenization;
- Apertium finite-state morphology;
- custom Stanza/Glot500 neural POS, morphology, lemma, and dependency components;
- script transliteration;
- a morpheme tokenizer combining FST and neural analysis.

The README/roadmap explicitly lists limitations:
- Azerbaijani Apertium coverage is low; common verbs such as `getdi` and `gəldi` are missing.
- Some Azerbaijani tagging/disambiguation errors remain.
- The morpheme segmentation headline figure is based on a small multilingual test set; the roadmap itself warns that the numbers are optimistic, some gold data are unverified, and a held-out/native-speaker evaluation is needed.
- NER is not listed as an available Azerbaijani neural processor in the language matrix inspected.

These are project-maintainer statements in its current README/roadmap, not independent test findings.

### 2.2 Compatibility and integration constraints

The inspected README states Python 3.10–3.12 as the supported range. Its current compatibility table does not list Windows support for the HFST extra or the full `[all]` extra. This is material for ANC's Windows 11 / Python 3.13 development environment.

Therefore:
- Do not make TurkicNLP a mandatory AZERLANG compiler dependency.
- Do not assume it will install cleanly in the existing Python 3.13 Windows environment.
- Treat it as an optional linguistic adapter/reference implementation.
- If later testing is needed, use an isolated compatible environment and verify each processor separately.
- Keep compiler lexing/parsing independent from NLP morphology. A natural-language morphological analyzer must not silently redefine source-code token boundaries or grammar.

## 3. Updated ANC prior-art boundary

The combined evidence now includes:
- MorAz and the 2017 Azerbaijani FST work: Azerbaijani computational morphology.
- TurkicNLP: contemporary Turkic-wide NLP pipeline with Azerbaijani components.
- AZ-Eval: Azerbaijani-English LLM evaluation, morphology-aware scoring, script normalization.
- aLLMA/DOLLMA: Azerbaijani foundation models, corpora, and NLU evaluation.
- Kip, Chameleon, TPD, Nasimi, AzLang, and other localized/Turkic language projects: programming-language prior art.

This makes a broad claim such as “the first Azerbaijani AI language ecosystem” indefensible without a much narrower, evidence-backed definition.

A plausible research question remains: **Can a compiler-aware Azerbaijani code-generation model, evaluated on executable tasks with morphology-controlled prompts, improve semantic correctness and reduce language-induced errors compared with multilingual code models?**

This is a research hypothesis, not a novelty conclusion.

## References

1. Garibli, N. (2026). *AZ-Eval: a parallel Azerbaijani-English benchmark*, v0.1.0. Zenodo record 22050777. https://zenodo.org/records/22050777
2. Garibli, N. (2026). *AZ-Eval: a parallel Azerbaijani-English benchmark, and what fine-tuning on a neighbouring language costs Azerbaijani*, v2.0.1. Zenodo record 22695092. https://zenodo.org/records/22695092
3. AZ-Eval GitHub repository: https://github.com/nihatgaribli/AZ-Eval
4. AZ-Eval Hugging Face dataset: https://huggingface.co/datasets/nihatgaribli/az-eval
5. Hakimov, S. (2026). *TurkicNLP: An NLP Toolkit for Turkic Languages*. arXiv:2602.19174. https://arxiv.org/abs/2602.19174
6. TurkicNLP source repository and roadmap: https://github.com/turkic-nlp/turkicnlp
