"""Experimental composer for plural + possessive + case noun forms.

This module is intentionally limited to plural nouns with NONE/1SG/2SG/3SG
possessive marking and the currently implemented nominal cases. It is a
surface-form generator, not a parser or a complete Azerbaijani inflector.
"""
from __future__ import annotations

from morph_typecheck import canonical_identifier, harmony_features, suffixes_for_stem
from plural_rules import plural_suffix_for_stem


SUPPORTED_POSSESSIVES = frozenset({"NONE", "1SG", "2SG", "3SG"})
SUPPORTED_CASES = frozenset({"NOM", "GEN", "ACC", "DAT", "LOC", "ABL"})


def inflect_plural_noun(
    stem: str, possessive: str = "NONE", case: str = "NOM"
) -> str:
    """Compose a plural noun form using the prototype's current suffix rules.

    Suffix order: lexical stem + plural + possessive + case.
    """
    normalized_stem = canonical_identifier(stem)
    possessive = possessive.upper()
    case = case.upper()

    if possessive not in SUPPORTED_POSSESSIVES:
        raise ValueError(f"Unsupported possessive value: {possessive!r}")
    if case not in SUPPORTED_CASES:
        raise ValueError(f"Unsupported case value: {case!r}")

    plural_suffix = plural_suffix_for_stem(normalized_stem).lstrip("-")
    pluralized = normalized_stem + plural_suffix
    possessed = pluralized

    if possessive != "NONE":
        features = harmony_features(pluralized)
        possessive_suffix = {
            "1SG": features.high_vowel + "m",
            "2SG": features.high_vowel + "n",
            "3SG": features.high_vowel,
        }[possessive]
        possessed += possessive_suffix

    if case == "NOM":
        return possessed

    case_suffixes = suffixes_for_stem(possessed)
    if possessive == "3SG":
        features = harmony_features(possessed)
        case_suffixes["DAT"] = "n" + features.low_vowel
        case_suffixes["LOC"] = "n" + case_suffixes["LOC"]
        case_suffixes["ABL"] = "n" + case_suffixes["ABL"]

    return possessed + case_suffixes[case]
