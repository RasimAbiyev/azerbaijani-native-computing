# Azerbaijani Foundation-Model and Benchmark Prior Art

**Review date:** 2026-12-21  
**Status:** Primary ACL Anthology paper and associated dataset/model cards inspected. This is a focused prior-art note, not an independent reproduction.

## 1. Open foundation models for Azerbaijani language (SIGTURK 2024)

**Authors:** Jafar Isbarov, Kavsar Huseynova, Elvin Mammadov, Mammad Hajili, Duygu Ataman  
**Venue:** Proceedings of the First Workshop on Natural Language Processing for Turkic Languages (SIGTURK 2024), pp. 18–28  
**Primary paper:** https://aclanthology.org/2024.sigturk-1.2/  
**DOI:** 10.18653/v1/2024.sigturk-1.2  
**OpenAlex ID:** W4402683392

### Verified contributions
The paper presents an Azerbaijani foundation-model and evaluation ecosystem:
- DOLLMA corpus: 651.1 million Azerbaijani words.
- aLLMA: small, base, and large encoder-only/BERT-class models trained from scratch.
- A 64k WordPiece tokenizer trained on a weighted version of DOLLMA.
- Azerbaijani evaluation datasets and benchmarks, including AZE-SCI, AZE-NSP, and other NLU datasets.
- Evaluation of Azerbaijani-supporting multilingual and Azerbaijani-specific models.

The paper's reported benchmark includes text classification, paraphrase identification, named-entity recognition, extractive question answering, and next-sentence prediction. It is an NLU benchmark, not a code-generation benchmark.

### Research significance for AZERLM
This work is direct prior art for:
- Azerbaijani corpus construction for foundation-model training;
- training Azerbaijani-only encoder models from scratch;
- Azerbaijani tokenization and vocabulary design;
- Azerbaijani NLU datasets and systematic evaluation.

Therefore, ANC must not claim novelty merely for building an Azerbaijani corpus, training an Azerbaijani model from scratch, creating an Azerbaijani tokenizer, or benchmarking Azerbaijani NLU.

### Boundary and opportunity
The paper describes encoder-only models and NLU evaluation. It does not, based on the inspected paper, establish an Azerbaijani code-generation benchmark or an AZERLANG-aware code model. That distinction is a candidate research direction, not proof that no other code-generation work exists.

For a defensible AZERLM contribution, investigate:
1. decoder-only or instruction-tuned Azerbaijani code-generation capability;
2. executable code correctness rather than text-only NLU metrics;
3. code-mixed and morphology-controlled Azerbaijani prompts;
4. code generation targeting AZERLANG, with parser/type-checker/compiler feedback;
5. evaluation against multilingual code LLMs and Turkish prompt-language baselines.

## 2. Dataset and model artifacts

The paper and linked ecosystem identify:
- DOLLMA dataset: https://huggingface.co/datasets/allmalab/DOLLMA
- AZE-NSP dataset: https://huggingface.co/datasets/allmalab/AZE-NSP

The DOLLMA dataset card reports CC-BY-NC-SA-4.0. Review the exact dataset card and paper terms before reuse, redistribution, or commercial use. The dataset card is not a substitute for provenance and component-level license review.

## 3. OpenAlex record

OpenAlex indexes the work as:
- ID: W4402683392
- Year: 2024
- Type: conference paper
- DOI: 10.18653/v1/2024.sigturk-1.2
- Venue: Proceedings of the First Workshop on NLP for Turkic Languages.

OpenAlex citation counts are dynamic and were not copied into this report as fixed bibliometric facts.

## 4. ANC implications

The ANC project should separate its research claims into two tracks:

**AZERLM:** Azerbaijani language modeling and code generation. Prior art already includes large-scale Azerbaijani corpus/model/NLU benchmarking. The potential differentiator must be code-specific and executable.

**AZERLANG:** Azerbaijani-native programming-language design and semantics. The potential differentiator must be compiler/language-design-specific and must be compared against Kip, Chameleon, TPD, Nasimi, and AzLang.

The integrated ANC hypothesis—an Azerbaijani-native language plus a model that generates and validates that language—requires its own end-to-end evaluation. It cannot inherit novelty from combining two existing components without demonstrating a measurable benefit.

## Reference

Isbarov, J., Huseynova, K., Mammadov, E., Hajili, M., & Ataman, D. (2024). Open foundation models for Azerbaijani language. In *Proceedings of the First Workshop on Natural Language Processing for Turkic Languages*, 18–28. https://doi.org/10.18653/v1/2024.sigturk-1.2
