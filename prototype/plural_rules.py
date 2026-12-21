"""Experimental Azerbaijani nominal plural suffix selector.

This module models only the standard written -lar/-lər vowel-harmony choice.
It does not implement dialectal consonant assimilation or full noun parsing.
"""
import unicodedata


_BACK_VOWELS = frozenset("aı ou".replace(" ", ""))
_FRONT_VOWELS = frozenset("əeiöü")
_ALL_VOWELS = _BACK_VOWELS | _FRONT_VOWELS


def plural_suffix_for_stem(stem: str) -> str:
    """Return the written plural suffix (-lar or -lər) for a nominal stem."""
    normalized = unicodedata.normalize("NFC", stem).casefold()
    last_vowel = next(
        (char for char in reversed(normalized) if char in _ALL_VOWELS),
        None,
    )
    if last_vowel is None:
        raise ValueError("A nominal stem must contain a recognized vowel.")
    return "-lar" if last_vowel in _BACK_VOWELS else "-lər"
