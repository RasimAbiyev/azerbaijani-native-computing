# MorAz Source Code Audit

**Project:** Azerbaijani Native Computing (ANC)  
**Component:** AZERLANG  
**Research phase:** Phase 1 — Prior Art Review  
**Status:** Preliminary source-code audit  
**Repository:** https://github.com/berkeozenc/MorAz  
**Inspected branch:** master

## 1. Scope and evidence

This audit separates the MorAz academic publication from the contents of its public source repository. The repository was inspected for its build file, lexical and phonological source files, README, and root-level license file.

The repository's README contains only minimal project information. The inspected root does not contain a LICENSE file. Public visibility alone does not establish permission to reuse or redistribute the source code.

## 2. Source layout

The inspected repository includes:

- `makefile`
- Lexicon sources: `words.lexc`, `ninfl.lexc`, `vinfl.lexc`, `deriv.lexc`, `num.lexc`, `nounPred.lexc`
- Two-level rule sources: `changeA.twol`, `changeI.twol`, `changeN.twol`, `changeQ.twol`, `changeD.twol`, `dropLetter.twol`, `penult.twol`, `rdevoc.twol`

## 3. Build architecture

The Makefile invokes HFST utilities, including:

- `hfst-lexc`
- `hfst-twolc`
- `hfst-compose-intersect`
- `hfst-invert`
- `hfst-fst2fst`

The build process compiles lexical/morphotactic sources, compiles phonological rules, composes the transducers, and creates analyzer/generator artifacts. This is a finite-state, two-level morphology architecture rather than a general-purpose programming-language parser.

## 4. Linguistic observations

The inspected TWOL files encode Azerbaijani-specific alternations, including harmony-conditioned archiphoneme realization and consonant/segment changes. The Makefile keeps lexical sources and phonological rule sources separate.

This is relevant to ANC because it demonstrates a practical separation between lexical/morphotactic descriptions and surface-form phonological rules.

## 5. Publication versus repository

The MorAz paper describes a broader research system, including an analyzer exposed through a web interface/REST service. The inspected repository contents do not independently establish that the described web/API layer is present in this source snapshot.

The paper's reported capabilities and the repository's verified contents must therefore be documented separately.

## 6. Limitations and reuse status

- README documentation is minimal.
- A root-level source-code license was not found during this inspection.
- HFST is an external build/runtime dependency.
- Lexical coverage and ambiguity remain relevant constraints for any downstream use.
- The presence of a public repository is not a substitute for an explicit source-code license.

**Reuse decision:** Do not copy, vendor, or redistribute MorAz source code in ANC unless the repository license and all relevant dependency terms are established. MorAz may be used as a research reference and, subject to lawful access and reproducible setup, as an external comparison target.

## 7. Implications for AZERLANG

1. Keep the AZERLANG compiler core independent of MorAz and HFST.
2. Define an analyzer-neutral morphology-provider interface if morphology is later needed.
3. Preserve multiple candidate analyses rather than silently selecting one.
4. Keep source spelling and source offsets available for diagnostics.
5. Treat morphology as an optional linguistic subsystem, not as a replacement for the compiler lexer or parser.

## 8. Conclusion

MorAz is relevant Azerbaijani NLP prior art for finite-state morphology. Its source layout provides a useful example of lexicon/rule separation and HFST-based transducer composition. It is not an AZERLANG compiler component, and its source code must not be reused until licensing is clarified.

## References

- MorAz repository: https://github.com/berkeozenc/MorAz
- Özenç, B., Ehsani, R., & Solak, E. (2018). *MorAz: an Open-source Morphological Analyzer for Azerbaijani Turkish*. EMNLP System Demonstrations. https://aclanthology.org/D18-2005/
