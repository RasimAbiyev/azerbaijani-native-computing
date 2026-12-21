# Nasimi Source Code Audit

**Research phase:** Phase 1 — Prior Art Review  
**Status:** Preliminary repository/source inspection  
**Project:** Nasimi 1.0  
**Repository:** https://github.com/arazgray/nasimi  
**License:** MIT (root LICENSE inspected)

## 1. Executive summary

Nasimi is directly relevant Azerbaijani-language programming prior art. The project describes itself as an experimental Azerbaijani language layer over Python, aimed particularly at helping Azerbaijani-speaking children learn programming. It supports two script modes:

- `azj`: Azerbaijani using the Latin alphabet.
- `azb`: Azerbaijani using an Arabic-based alphabet.

The inspected implementation translates Nasimi source to Python and executes the translated Python program. It is therefore a language layer/transpilation wrapper over Python, not an independent compiler, runtime, or static type system.

This project must be added to the ANC prior-art inventory. Its existence also means AZERLANG cannot be described as the first Azerbaijani-language programming syntax or language layer.

## 2. Repository and documentation inspected

Files inspected:

- `README.md`
- `DOCUMENTATION.md`
- `nasimi.py`
- `languages/azj.json`
- `languages/azb.json`
- Latin and Arabic-script calculator examples
- Root `LICENSE`

The repository also contains:
- CLI installer and command interface.
- Browser playground assets and local HTTP execution server.
- VS Code syntax support packages for both script variants.
- Example programs for both script modes.

## 3. Syntax and language features

The Latin-script vocabulary includes forms such as:

- `qoy` / `dəyişən` — variable marker
- `funksiya` / `işləmə` — function definition
- `qaytar` — return
- `əgər` — if
- `yoxsa` — elif
- `əks halda` — else
- `gəz` — for
- `olduqca` — while
- `yaz` — print
- `oxu` — input

The documentation includes alternative word orders for loops and conditional syntax using `əgər ... isə`. The Arabic-script language pack provides corresponding vocabulary and examples.

The language surface is not a complete natural-language grammar. It is a constrained set of keywords and regular-expression rewrites that map to Python constructs.

## 4. Translation and execution architecture

The current implementation in `nasimi.py` follows this pipeline:

1. Load a language vocabulary JSON file.
2. Apply configured regular-expression replacements for multi-token constructs.
3. Tokenize source with Python's `tokenize` module.
4. Replace Python NAME tokens found in the language dictionary.
5. Reassemble translated Python source.
6. Execute the result through Python's `runpy.run_path`.

The CLI supports running a file, printing translated Python, and starting a local browser playground. The playground server accepts source code and runs the translated Python process in the same Python interpreter process context.

This architecture preserves Python's execution semantics and available language features. It does not provide an independent AST, static type checker, compiler IR, or virtual machine in the inspected implementation.

## 5. Unicode and script support

The project maintains separate language dictionaries and editor syntax packages for Latin and Arabic-script modes. The examples demonstrate that identifiers and ordinary text can appear in the respective scripts.

However, the inspected implementation delegates lexical tokenization to Python's tokenizer. No separate formal identifier specification, NFC normalization policy, Unicode XID policy, or mixed-script/confusable policy was established by the inspected source.

The existence of two script packs is an important practical precedent, but it should not be confused with a full multilingual compiler architecture.

## 6. Security and execution boundary

The implementation executes translated source as Python using `runpy.run_path`. This means code has the authority of the Python process and user account running it. The playground's local HTTP endpoint also accepts code and executes it; the inspected code does not implement a sandbox, capability model, or process isolation.

Therefore:
- Treat Nasimi programs as executable Python code, not as sandboxed educational snippets.
- Do not expose the playground execution endpoint to untrusted networks.
- Do not reuse this execution architecture as a safe multi-tenant service without isolation and security controls.

This is an architectural observation, not a claim that the project is malicious.

## 7. License

The repository root contains an MIT License. Reuse of its source code is subject to the MIT notice and attribution requirements. This does not automatically cover external dependencies or third-party content.

## 8. Comparison with AZERLANG

| Dimension | Nasimi | AZERLANG target direction |
|---|---|---|
| Azerbaijani syntax | Yes, keyword and phrase layer | Yes, independently specified grammar |
| Script variants | Latin and Arabic-based mode | Unicode policy and script support to be explicitly decided |
| Parser | Python tokenizer plus regex rewrites | Dedicated lexer/parser and grammar |
| AST | Python AST after translation, not Nasimi-owned AST | AZERLANG-owned AST |
| Type system | Inherited from Python's dynamic semantics | Explicit static type system under design |
| Runtime | CPython | Independent deterministic VM/runtime or well-defined backend |
| Morphology-aware typing | Not established | Research hypothesis; must be distinguished from Kip |
| Backend | Python source translation | IR/compiler/backend under design |
| Execution sandbox | Not implemented in inspected code | Capability-based execution boundary planned |

## 9. Implications for ANC

1. Add Nasimi to all future Azerbaijani programming-language comparisons.
2. Acknowledge Nasimi as prior art for Azerbaijani keyword/phrase syntax and Latin/Arabic-script support.
3. Differentiate AZERLANG through verified compiler architecture, explicit grammar, AST, semantic analysis, static typing, and deterministic execution—not through the mere presence of Azerbaijani keywords.
4. Do not claim that AZERLANG is the first Azerbaijani programming language or first Azerbaijani programming syntax.
5. Consider a future interoperability study: Nasimi-to-AZERLANG translation could be a practical migration or teaching experiment, but is not a core requirement.

## 10. Conclusion

Nasimi is a meaningful Azerbaijani-language programming prior-art project. The inspected implementation is a Python translation layer with dual script vocabulary packs, CLI, playground, and editor syntax support. It is not an independent compiler or statically typed language in the inspected version. It must be included in ANC's prior-art matrix and any novelty assessment.

## References

- Nasimi repository: https://github.com/arazgray/nasimi
- Nasimi documentation: https://github.com/arazgray/nasimi/blob/main/DOCUMENTATION.md
