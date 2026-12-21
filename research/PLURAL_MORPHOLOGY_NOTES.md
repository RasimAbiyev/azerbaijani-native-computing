# Azerbaijani Nominal Plural: Research Note

**Status:** Limited implementation note; not a complete plural morphology specification.

## Evidence-backed baseline

The standard written Azerbaijani nominal plural marker is described as **-lar/-lər**. The choice follows the front/back quality of the final vowel in the stem:

- Back vowels `a, ı, o, u` select `-lar`.
- Front vowels `ə, e, i, ö, ü` select `-lər`.

Illustrative forms include `bazarlar`, `kitablar`, `evlər`, and `gözlər`. The final vowel, rather than the first vowel in a mixed-vowel loanword, is the relevant selector in the prototype.

## Current prototype boundary

`prototype/plural_rules.py` implements only the written suffix selector. It does not yet:
- parse plural-marked identifiers into lexical bindings;
- parse plural-marked identifiers into lexical bindings;
- model dialectal or colloquial consonant assimilation;
- encode lexical exceptions or proper-name orthography.

The selector returns a suffix string, not a complete inflected word. It rejects stems without a recognized Azerbaijani vowel. A separate experimental composer, `prototype/plural_inflection.py`, combines the plural marker with the currently supported 1SG/2SG/3SG possessive suffixes and nominal case suffixes. The analyser in `prototype/morph_typecheck.py` also generates plural candidate analyses; generation and analysis are separate operations.

## Suffix order and limited composition

The working order used by the prototype is:

`lexical stem + plural + possessive + case`.

The composer and analyser currently cover `NONE`, `1SG`, `2SG`, and `3SG` possessive values, followed by `NOM`, `GEN`, `ACC`, `DAT`, `LOC`, or `ABL`. Generator fixtures include `evlərimdə`, `evlərində`, `evlərinə`, `kitablarıma`, and `universitetlərimdən`. Analyser fixtures preserve homonymy, including `evlərin` as plural GEN with no possessor or plural NOM with 2SG possession. These are limited prototype paths, not a complete inflection engine. The 1PL/2PL possessor paradigms remain unsupported.\n\n## Consonant assimilation: deliberately deferred

A 2023 study of Northern Azeri (Shaki dialect) documents dialectal alternation of the plural suffix onset between `l-`, `d-`, and `n-` in specific phonological environments. These are dialect observations and must not be generalized into standard written AZERLANG morphology without separate evidence. The current implementation therefore keeps the written `-lar/-lər` baseline separate from dialectal phonetic processes.

## Sources

1. George L. Campbell and Gareth King, *Compendium of the World's Languages*, 3rd ed. (Routledge, 2013), Azerbaijani entry. The entry lists the plural marker as `lar/lər` and gives `evlər` as an example.
2. Payam Ghaffarvand Mokari and Stefan Werner, “Azerbaijani,” *Journal of the International Phonetic Association* (2017), DOI-linked Cambridge Core article. The description discusses Azerbaijani phonology and stem alternations.
3. Birsel Karakoç and Aytan Abbasova, “The Sheki dialect of Northern Azeri,” *Journal of Endangered Languages / Tehlikedeki Diller Dergisi* 13(23) (2023). The study documents dialect-specific suffix-initial variation, including plural `+LAr`.

## Next validation work

1. Build a manually reviewed noun list with final-vowel class labels and source references.
2. Test plural + possessive + case composition independently from the current selector.
3. Keep standard orthography, phonetic realization, and dialectal variation as separate layers.
