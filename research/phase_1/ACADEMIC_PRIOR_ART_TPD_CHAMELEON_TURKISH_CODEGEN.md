# Academic Prior-Art Review: TPD, Chameleon, and Turkish Natural-Language Code Generation

**Research phase:** Phase 1 — Prior Art & Literature Review  
**Status:** Primary-source metadata and article/thesis abstract reviewed; Chameleon full article inspected.  
**Review date:** 2026-12-21

## 1. TPD — A Programming Language for Beginners Based on Turkish Syntax

**Author:** Sercan Tutar  
**Institution:** Middle East Technical University (METU)  
**Degree:** M.S. thesis  
**Year:** 2004  
**Title:** *A Programming Language for Beginners Based on Turkish Syntax*  
**Record:** https://avesis.metu.edu.tr/yonetilen-tez/810ef78d-a785-4e1a-aa02-5569d53ae3cd/a-programming-language-for-beginners-based-on-turkish-syntax

### Verified contribution
The thesis presents TPD, an experimental programming language intended to reduce syntax- and semantics-related learning difficulty for high-school students and novice programmers whose native language is Turkish. The thesis abstract says TPD mimics Turkish syntax, supports imperative/procedural and functional paradigms, includes general lists as a built-in data type, emphasizes compiler diagnostics, generates Java target code, and is accompanied by a GUI and language-oriented editor.

### Research significance
TPD is an early academic precedent for designing a programming language around Turkish syntax and novice education. It predates the current wave of LLM-based code generation and is directly relevant to educational motivation and language design.

### Evidence limitations
The accessible institutional record exposes bibliographic metadata and abstract. The thesis full text was not inspected in this pass. Do not infer its exact grammar, lexer/parser design, type system, compiler implementation, or empirical results beyond what the abstract states.

## 2. Chameleon Turkish Programming Language

**Authors:** Okan Bingöl, Ecir Uğur Küçüksille, İbrahim Kuru  
**Publication:** *Avrupa Bilim ve Teknoloji Dergisi*, No. 14, pp. 77–82, 2018  
**DOI:** 10.31590/ejosat.442334  
**Primary article:** https://dergipark.org.tr/en/pub/ejosat/article/442334  
**Full issue PDF:** https://dergipark.org.tr/en/download/issue-full-file/40225

### Verified contribution and architecture
The article describes Chameleon as a Turkish-syntax language targeting Windows desktop/console and mobile platforms (iOS and Android). Its source examples use Turkish constructs such as `sınıf`, `fonksiyon`, `başla`, `yaz`, `eğer`, and `değilse`.

The implementation described in the article is a compiler/interpreter pipeline:
1. Word/token analysis (lexical analysis).
2. Syntactic analysis.
3. Intermediate-code generation.
4. Storage of intermediate instructions.
5. Platform-specific interpreters execute the intermediate representation.

The compiler is described as written in Delphi and named `bfd`. It generates an ordered instruction representation so the interpreter need not parse the original source again. The paper reports a Chameleon Framework Editor with code editing, debugging, compilation, execution, and output monitoring.

### Evaluation reported
The study reports a three-week educational application involving two high-school groups: 22 second-grade students and 34 third-grade students. The article reports student questionnaire responses about perceived helpfulness, ease, interest, and self-reported improvement. For example, 86% of the second-grade group and 100% of the third-grade group described Chameleon as easy; 86% and 79%, respectively, reported improved programming skills.

These are small-sample self-report results, not a randomized controlled study or objective pre/post assessment. They should be described as reported survey perceptions, not proof of causal learning gains.

### Research significance
Chameleon is not merely a keyword mapping wrapper: the paper explicitly describes lexical analysis, syntactic analysis, intermediate-code generation, and platform-specific interpretation. It is therefore stronger compiler-pipeline prior art than a simple localized syntax layer. It also demonstrates that Turkish syntax, intermediate representation, and multi-platform execution have already been combined in a published project.

### Evidence limitations
The article refers readers to a GitHub wiki for detailed language characteristics. The full source repository and current buildability have not been independently audited in this review. The article's claims about cross-platform operation are reported by the authors; no independent reproduction was performed.

## 3. Turkish natural-language text to Python code generation

**Author:** Ayşegül Hatipoğlu  
**Institution:** Bursa Technical University  
**Degree:** M.S. thesis  
**Year:** 2024  
**Title:** *Türkçe doğal dil metinlerinden Python programlama dili kodu üretilmesi*  
**Institutional record:** https://acikerisim.btu.edu.tr/items/17cce53b-8eef-42d9-8e0b-4c7ddf6fd7ae

### Verified contribution
The thesis abstract describes a system that takes Turkish conversational natural-language text and generates Python code. It reports creating datasets from possible user requests, applying NLP preprocessing, and training a Transformer architecture to interpret input text and produce corresponding Python code.

### Research significance
This is adjacent to AZERLM and natural-language-to-code generation, but it is not evidence of a Turkish-native programming language/compiler. It should be categorized as natural-language code generation, not programming-language design.

It also means ANC's language-model work should be compared against existing Turkish natural-language-to-code research rather than assuming the area is unstudied in Turkic languages.

### Evidence limitations
The thesis abstract is available in the institutional repository. Detailed dataset size, split strategy, model architecture, evaluation metrics, exact benchmark tasks, and reproducibility were not inspected here. Do not quote performance numbers until the full thesis is examined.

## 4. Programming language localization framework

**Authors:** Alaaeddin Swidan and Felienne Hermans  
**Venue:** SPLASH-E 2023, pp. 13–25  
**DOI:** 10.1145/3622780.3623645  
**Institutional record:** https://research.vu.nl/en/publications/a-framework-for-the-localization-of-programming-languages/

This peer-reviewed conference contribution proposes a framework of 12 aspects of programming-language localization. It argues that localization is broader than replacing keywords and may include numerals, word order, and other language-facing design choices.

### Implication for ANC
AZERLANG's localization evaluation should be based on a structured dimension checklist rather than a binary “Azerbaijani keywords present” criterion. The 12 dimensions should be extracted from the full paper and mapped to AZERLANG design decisions in a later task.

## 5. Updated prior-art implications

The reviewed sources establish several distinct prior-art categories:

- TPD (2004): Turkish-syntax educational programming language; procedural and functional paradigms; Java code generation.
- Chameleon (2018): Turkish syntax, explicit lexer/parser/IR pipeline, platform-specific interpreters, educational survey.
- Turkish natural-language-to-Python thesis (2024): Transformer-based natural-language-to-code generation.
- Swidan & Hermans (2023): systematic framework for programming-language localization.
- Kip (2026): morphology- and type-directed Turkish-like programming language with formal metatheory.

Consequently, ANC must not claim novelty for:
- Turkish/Azerbaijani keywords alone;
- natural-language-like syntax alone;
- a lexer/parser/IR compiler pipeline alone;
- localization beyond keywords as a general concept;
- Turkish morphology used in programming syntax in general;
- natural-language-to-code generation for Turkic languages in general.

Potential ANC contributions must be narrower and experimentally demonstrated, for example:
- Azerbaijani-specific morphosyntactic constraints and their formal semantics;
- a well-defined mapping from Azerbaijani grammatical features to static typing or argument-role resolution, compared directly with Kip;
- a reproducible Azerbaijani-native code benchmark with semantic validation;
- controlled evaluation of Azerbaijani-specific diagnostics and usability;
- a carefully evaluated AZERLM–AZERLANG pipeline, compared with direct natural-language-to-code baselines.

These are candidate directions, not established research gaps. A systematic search across bibliographic databases and patent sources remains necessary.

## References

1. Tutar, S. (2004). *A Programming Language for Beginners Based on Turkish Syntax*. Master's thesis, Middle East Technical University. https://avesis.metu.edu.tr/yonetilen-tez/810ef78d-a785-4e1a-aa02-5569d53ae3cd/a-programming-language-for-beginners-based-on-turkish-syntax
2. Bingöl, O., Küçüksille, E. U., & Kuru, İ. (2018). Chameleon Turkish Programming Language. *Avrupa Bilim ve Teknoloji Dergisi*, 14, 77–82. https://doi.org/10.31590/ejosat.442334
3. Hatipoğlu, A. (2024). *Türkçe doğal dil metinlerinden Python programlama dili kodu üretilmesi*. Master's thesis, Bursa Technical University. https://acikerisim.btu.edu.tr/items/17cce53b-8eef-42d9-8e0b-4c7ddf6fd7ae
4. Swidan, A., & Hermans, F. (2023). A Framework for the Localization of Programming Languages. In *Proceedings of SPLASH-E 2023*, 13–25. https://doi.org/10.1145/3622780.3623645


## 6. New 2026 prior art: EN-TR CodeBench and Turkish prompt-language effects

**Authors:** Mert İncidelen, Melike Kaya, Elif İşbilir, Yunus Santur  
**Title:** *The Cost of Asking in Turkish: Prompt Language Effects on Code LLMs*  
**Venue:** Findings of the Association for Computational Linguistics: Machine Reading, 2026  
**ACL Anthology:** https://aclanthology.org/2026.mrl-1.39/

### Verified contribution
The paper introduces EN-TR CodeBench, a parallel English–Turkish code-generation benchmark with:
- 60 Python programming problems (15 easy, 20 medium, 25 hard);
- 811 unit tests;
- English, Turkish, and Turkish-localized prompt conditions;
- pass@1 evaluation of five open-source code LLMs across three model families (one family tested at three scales).

The abstract reports that Turkish prompts reduce performance for all five models. Within the Qwen2.5-Coder family, the gap narrows with model scale. For most models, the language-related performance loss increases with task difficulty. The authors attribute much of the gap to runtime and logic errors rather than syntax errors.

### Research significance for ANC
This is a particularly relevant and recent baseline for AZERLM and AZ-CodeBench. It means that a benchmark comparing English and Azerbaijani prompts, or simply demonstrating lower performance for Azerbaijani prompts, would not by itself be a novel contribution. ANC would need a distinct Azerbaijani dataset, transparent annotation and validation, stronger semantic coverage, and/or a controlled study of Azerbaijani-specific linguistic phenomena.

Potential comparison dimensions:
1. Parallel English–Azerbaijani prompts for identical programming tasks.
2. Azerbaijani prompts with English identifiers versus Azerbaijani-localized identifiers.
3. Azerbaijani morphology and orthographic variation as controlled factors.
4. Pass@1 plus unit-test pass rate, compilation/runtime success, and categorized semantic errors.
5. Difficulty-stratified analysis and model-size controls.

These are proposed experiment dimensions, not results.

### Evidence limitations
The ACL Anthology abstract and bibliographic record were inspected. Full paper methods, model versions, statistical tests, benchmark release status, and data licensing should be checked before reproducing or directly comparing results.

## 7. Multilingual benchmark context: MCoNaLa and HumanEval-XL

MCoNaLa (Wang et al., Findings of EACL 2023) contains 896 natural-language/code pairs in Spanish, Japanese, and Russian. Its language list does not include Turkish or Azerbaijani. It demonstrates a multilingual code-generation benchmark methodology, but it is not a Turkic-language benchmark.

HumanEval-XL (LREC-COLING 2024) evaluates cross-lingual natural-language generalization across multiple language families, including a Turkic category. This is relevant background for model evaluation, but a family-level result should not be treated as Azerbaijani-specific benchmark coverage without checking the exact language prompts and task construction.

## 8. Revised candidate research directions

The newly identified EN-TR CodeBench makes the following distinction important:

- **Weak novelty claim:** “We create a non-English code-generation benchmark.” Multilingual and Turkish benchmarks already exist.
- **More defensible candidate:** “We construct and validate an Azerbaijani-specific code-generation benchmark with parallel prompts, controlled orthographic/morphological variants, executable tests, and semantic error taxonomy.”
- **Potential language-design contribution:** “We evaluate whether Azerbaijani grammatical morphology can systematically encode argument roles or type constraints in AZERLANG, with formal semantics and a direct comparison against Kip.”
- **Potential integrated contribution:** “We measure whether an Azerbaijani-native language plus an Azerbaijani-oriented code model improves task correctness and developer experience compared with direct Python generation.”

None of these is yet an established gap. A full search and empirical comparison are still required.
