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


_ALLOWED_TEMPLATE_FIELDS = frozenset({"V", "A", "N", "Y"})


def validate_rule_tables() -> None:
    """Fail fast when declarative morphology tables contain invalid entries."""
    rule_ids = [rule.rule_id for rule in STEM_ALTERNATION_RULES]
    if len(rule_ids) != len(set(rule_ids)):
        raise ValueError("Duplicate stem-alternation rule_id.")

    for rule in STEM_ALTERNATION_RULES:
        if not all((rule.rule_id, rule.underlying_final, rule.surface_final)):
            raise ValueError("Stem-alternation fields must be non-empty.")
        if rule.vowel_class not in {"BACK", "FRONT"}:
            raise ValueError(
                f"Invalid vowel_class for {rule.rule_id}: {rule.vowel_class!r}"
            )

    for table_name, table in (
        ("CASE_SUFFIX_PATTERNS", CASE_SUFFIX_PATTERNS),
        ("POSSESSIVE_SUFFIX_PATTERNS", POSSESSIVE_SUFFIX_PATTERNS),
    ):
        for paradigm, patterns in table.items():
            for label, pattern in patterns.items():
                if not isinstance(pattern, str) or not pattern:
                    raise ValueError(
                        f"{table_name}[{paradigm!r}][{label!r}] must be non-empty text."
                    )
                import string
                fields = {
                    field for _, field, _, _ in string.Formatter().parse(pattern)
                    if field is not None
                }
                unknown = fields - _ALLOWED_TEMPLATE_FIELDS
                if unknown:
                    raise ValueError(
                        f"Unknown template fields in {table_name}"
                        f"[{paradigm!r}][{label!r}]: {sorted(unknown)}"
                    )


validate_rule_tables()
