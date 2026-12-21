"""Declarative provisional morphology rules for the AZERLANG prototype.

These rules are hypotheses for testing, not a complete normative grammar.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class StemAlternationRule:
    """A provisional stem-final alternation before vowel-initial suffixes."""
    rule_id: str
    underlying_final: str
    surface_final: str
    vowel_class: str


STEM_ALTERNATION_RULES = (
    StemAlternationRule("STEM_Q_TO_GH", "q", "ğ", "BACK"),
    StemAlternationRule("STEM_K_TO_Y", "k", "y", "FRONT"),
)


# {V}: harmonic high vowel; {A}: harmonic low vowel.
# {N}/{Y}: vowel-final stem buffers.
POSSESSIVE_SUFFIX_PATTERNS = {
    "CONSONANT_FINAL": {
        "1SG": "{V}m",
        "2SG": "{V}n",
        "3SG": "{V}",
    },
    "VOWEL_FINAL": {
        "1SG": "m",
        "2SG": "n",
        "3SG": "s{V}",
    },
}

CASE_SUFFIX_PATTERNS = {
    "GEN": "{N}{V}n",
    "ACC": "{N}{V}",
    "DAT": "{Y}{A}",
    "LOC": "d{A}",
    "ABL": "d{A}n",
}
