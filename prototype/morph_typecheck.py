"""Experimental Azerbaijani morphology candidate analyser and semantic resolver.

This is a deliberately limited prototype, not a complete analyser/compiler.
"""
from __future__ import annotations

from dataclasses import dataclass
import unicodedata
from itertools import permutations, product
from typing import Iterable

from plural_rules import plural_suffix_for_stem

from morph_rules import (
    CASE_SUFFIX_PATTERNS,
    POSSESSIVE_SUFFIX_PATTERNS,
    STEM_ALTERNATION_RULES,
)


@dataclass(frozen=True)
class Binding:
    name: str
    value_type: str
    surface_stems: tuple[str, ...] = ()
    binding_id: str | None = None
    blocked_alternation_rules: tuple[str, ...] = ()


@dataclass(frozen=True)
class ArgumentReference:
    """A source argument plus an optional identity resolved by the name resolver."""
    surface: str
    binding_id: str | None = None


@dataclass(frozen=True)
class FunctionParameter:
    name: str
    value_type: str
    role: str
    case: str | None = None
    possessive: str | None = None
    number: str | None = None

    def __post_init__(self) -> None:
        if self.number not in (None, "SG", "PL"):
            raise ValueError("number must be None, 'SG', or 'PL'")
        if self.case not in (None, "NOM", "GEN", "ACC", "DAT", "LOC", "ABL"):
            raise ValueError(
                "case must be None, 'NOM', 'GEN', 'ACC', 'DAT', 'LOC', or 'ABL'"
            )
        if self.possessive not in (None, "NONE", "1SG", "2SG", "3SG"):
            raise ValueError(
                "possessive must be None, 'NONE', '1SG', '2SG', or '3SG'"
            )


@dataclass(frozen=True)
class FunctionSignature:
    name: str
    parameters: tuple[FunctionParameter, ...]


@dataclass(frozen=True)
class MorphFeatures:
    """Validated grammatical features for one nominal analysis."""
    number: str = "SG"
    case: str = "NOM"
    possessive: str = "NONE"

    def __post_init__(self) -> None:
        if self.number not in ("SG", "PL"):
            raise ValueError("number must be 'SG' or 'PL'")
        if self.case not in ("NOM", "GEN", "ACC", "DAT", "LOC", "ABL"):
            raise ValueError(
                "case must be 'NOM', 'GEN', 'ACC', 'DAT', 'LOC', or 'ABL'"
            )
        if self.possessive not in ("NONE", "1SG", "2SG", "3SG"):
            raise ValueError(
                "possessive must be 'NONE', '1SG', '2SG', or '3SG'"
            )


@dataclass(frozen=True)
class Analysis:
    surface: str
    stem: str
    case: str
    binding: Binding
    matched_stem: str
    possessive: str = "NONE"
    rule_id: str = "LEX_NOM"
    normalized_surface: str = ""
    binding_id: str = ""
    number: str = "SG"

    def __post_init__(self) -> None:
        # Keep the legacy scalar fields, but validate them through the
        # canonical feature value object at construction time.
        MorphFeatures(
            number=self.number,
            case=self.case,
            possessive=self.possessive,
        )

    @property
    def features(self) -> MorphFeatures:
        """Expose morphology as one immutable feature bundle."""
        return MorphFeatures(
            number=self.number,
            case=self.case,
            possessive=self.possessive,
        )


CASE_TO_ROLE = {
    "GEN": "GENITIVE",
    "ACC": "ACCUSATIVE",
    "DAT": "GOAL",
    "LOC": "LOCATION",
    "ABL": "SOURCE",
}
BACK_VOWELS = frozenset("aıou")
FRONT_VOWELS = frozenset("əeiöü")
ROUNDED_BACK = frozenset("ou")
ROUNDED_FRONT = frozenset("öü")

@dataclass(frozen=True)
class HarmonyFeatures:
    """Phonological features used to select Azerbaijani suffix allomorphs."""
    last_vowel: str
    back: bool
    rounded: bool
    stem_ends_in_vowel: bool
    high_vowel: str
    low_vowel: str
    nasal_buffer: str
    glide_buffer: str


def harmony_features(stem: str) -> HarmonyFeatures:
    normalized = canonical_identifier(stem)
    vowel = _last_vowel(normalized)
    back = vowel in BACK_VOWELS
    rounded = vowel in ROUNDED_BACK or vowel in ROUNDED_FRONT
    final_is_vowel = normalized[-1] in BACK_VOWELS | FRONT_VOWELS
    high_vowel = ("u" if back else "ü") if rounded else ("ı" if back else "i")
    low_vowel = "a" if back else "ə"
    return HarmonyFeatures(
        last_vowel=vowel,
        back=back,
        rounded=rounded,
        stem_ends_in_vowel=final_is_vowel,
        high_vowel=high_vowel,
        low_vowel=low_vowel,
        nasal_buffer="n" if final_is_vowel else "",
        glide_buffer="y" if final_is_vowel else "",
    )


def stem_surface_variants(
    stem: str, blocked_rule_ids: Iterable[str] = ()
) -> tuple[str, ...]:
    """Return the canonical stem and provisional alternants, minus lexical blocks."""
    normalized = canonical_identifier(stem)
    blocked = set(blocked_rule_ids)
    harmony = harmony_features(normalized)
    variants = [normalized]
    vowel_class = "BACK" if harmony.back else "FRONT"
    for rule in STEM_ALTERNATION_RULES:
        if (
            rule.rule_id not in blocked
            and rule.vowel_class == vowel_class
            and normalized.endswith(rule.underlying_final)
        ):
            variants.append(
                normalized[:-len(rule.underlying_final)] + rule.surface_final
            )
    return tuple(dict.fromkeys(variants))



class ResolutionError(Exception):
    def __init__(self, code: str, message: str, details: list | None = None):
        super().__init__(message)
        self.code = code
        self.details = details or []


def canonical_identifier(value: str) -> str:
    """NFC-normalize and apply the prototype's temporary casefold policy."""
    return unicodedata.normalize("NFC", value).casefold()


def _last_vowel(stem: str) -> str:
    for char in reversed(stem):
        if char in BACK_VOWELS or char in FRONT_VOWELS:
            return char
    raise ValueError(f"No Azerbaijani vowel found in stem: {stem!r}")


def suffixes_for_stem(stem: str) -> dict[str, str]:
    """Return provisional case suffixes; d/t assimilation is not implemented."""
    harmony = harmony_features(stem)
    features = {
        "V": harmony.high_vowel,
        "A": harmony.low_vowel,
        "N": harmony.nasal_buffer,
        "Y": harmony.glide_buffer,
    }
    return {
        case: pattern.format(**features)
        for case, pattern in CASE_SUFFIX_PATTERNS.items()
    }


def filter_candidates_by_binding(
    analyses: Iterable[Analysis], binding_id: str
) -> list[Analysis]:
    """Keep analyses belonging to one exact declared binding identity."""
    return [analysis for analysis in analyses if analysis.binding_id == binding_id]


def _plural_analysis_candidates(
    surface: str, normalized: str, binding: Binding, canonical: str,
    binding_id: str,
) -> list[Analysis]:
    """Generate plural analyses while preserving case/possessive homonymy."""
    plural_base = canonical + plural_suffix_for_stem(canonical).lstrip("-")
    results: list[Analysis] = []

    if normalized == plural_base:
        results.append(Analysis(
            surface, canonical, "NOM", binding, canonical,
            possessive="NONE", rule_id="PLURAL_NOM",
            normalized_surface=normalized, binding_id=binding_id,
            number="PL",
        ))

    for case, suffix in suffixes_for_stem(plural_base).items():
        if normalized == plural_base + suffix:
            results.append(Analysis(
                surface, canonical, case, binding, canonical,
                possessive="NONE", rule_id=f"PLURAL_CASE_{case}",
                normalized_surface=normalized, binding_id=binding_id,
                number="PL",
            ))

    features = harmony_features(plural_base)
    possessive_suffixes = {
        "1SG": features.high_vowel + "m",
        "2SG": features.high_vowel + "n",
        "3SG": features.high_vowel,
    }
    for person, possessive_suffix in possessive_suffixes.items():
        possessed = plural_base + possessive_suffix
        possessive_rule = f"PLURAL_POSS_{person}"

        if normalized == possessed:
            results.append(Analysis(
                surface, canonical, "NOM", binding, canonical,
                possessive=person, rule_id=possessive_rule,
                normalized_surface=normalized, binding_id=binding_id,
                number="PL",
            ))

        case_suffixes = suffixes_for_stem(possessed)
        if person == "3SG":
            case_features = harmony_features(possessed)
            case_suffixes["DAT"] = "n" + case_features.low_vowel
            case_suffixes["LOC"] = "n" + case_suffixes["LOC"]
            case_suffixes["ABL"] = "n" + case_suffixes["ABL"]

        for case, suffix in case_suffixes.items():
            if normalized == possessed + suffix:
                results.append(Analysis(
                    surface, canonical, case, binding, canonical,
                    possessive=person,
                    rule_id=f"{possessive_rule}_CASE_{case}",
                    normalized_surface=normalized, binding_id=binding_id,
                    number="PL",
                ))
    return results


def analyse_identifier(surface: str, bindings: dict[str, Binding]) -> list[Analysis]:
    normalized = canonical_identifier(surface)
    found: list[Analysis] = []

    for key, binding in bindings.items():
        canonical = canonical_identifier(key)
        derived_stems = stem_surface_variants(
            canonical, binding.blocked_alternation_rules
        )
        explicit_stems = tuple(
            canonical_identifier(x) for x in binding.surface_stems
        )
        stems = tuple(dict.fromkeys(derived_stems + explicit_stems))
        binding_id = binding.binding_id or canonical
        if normalized == canonical:
            found.append(Analysis(
                surface, canonical, "NOM", binding, canonical,
                possessive="NONE", rule_id="LEX_NOM",
                normalized_surface=normalized, binding_id=binding_id,
            ))

        for matched_stem in stems:
            suffixes = suffixes_for_stem(canonical)
            for case, suffix in suffixes.items():
                # Stem-final alternation is licensed only before a
                # vowel-initial suffix. Consonant-initial suffixes retain
                # the underlying final consonant (for example, qovluq-da).
                is_derived_alternant = matched_stem != canonical
                suffix_is_vowel_initial = bool(suffix) and suffix[0] in BACK_VOWELS | FRONT_VOWELS
                if is_derived_alternant and not suffix_is_vowel_initial:
                    continue
                if normalized == matched_stem + suffix:
                    candidate = Analysis(
                        surface, canonical, case, binding, matched_stem,
                        possessive="NONE", rule_id=f"CASE_{case}",
                        normalized_surface=normalized, binding_id=binding_id,
                    )
                    if candidate not in found:
                        found.append(candidate)

            # Possessive composition is currently limited to canonical
            # stems. Consonant-final and vowel-final paradigms are kept
            # separate because their possessive allomorphs differ.
            if matched_stem == canonical and matched_stem:
                harmony = harmony_features(matched_stem)
                final_is_vowel = harmony.stem_ends_in_vowel
                possessive_vowel = harmony.high_vowel

                paradigm = (
                    "VOWEL_FINAL" if final_is_vowel else "CONSONANT_FINAL"
                )
                possessive_suffixes = {
                    person: pattern.replace("{V}", possessive_vowel)
                    for person, pattern in POSSESSIVE_SUFFIX_PATTERNS[paradigm].items()
                }

                for person, possessive_suffix in possessive_suffixes.items():
                    possessed_stem = matched_stem + possessive_suffix
                    possessive_rule = f"POSS_{person}_{paradigm}"
                    if normalized == possessed_stem:
                        candidate = Analysis(
                            surface, canonical, "NOM", binding, matched_stem,
                            possessive=person, rule_id=possessive_rule,
                            normalized_surface=normalized, binding_id=binding_id,
                        )
                        if candidate not in found:
                            found.append(candidate)

                    case_suffixes = suffixes_for_stem(possessed_stem)
                    if person == "3SG":
                        # The 3SG possessed stem takes linker n before
                        # DAT/LOC/ABL: evi-nə, evi-ndə, evi-ndən;
                        # anası-na, anası-nda, anası-ndan.
                        # GEN/ACC already receive the regular vowel-final
                        # buffer n from suffixes_for_stem.
                        case_suffixes["DAT"] = "n" + harmony.low_vowel
                        case_suffixes["LOC"] = "n" + case_suffixes["LOC"]
                        case_suffixes["ABL"] = "n" + case_suffixes["ABL"]
                    for case, case_suffix in case_suffixes.items():
                        if normalized == possessed_stem + case_suffix:
                            candidate = Analysis(
                                surface, canonical, case, binding, matched_stem,
                                possessive=person,
                                rule_id=f"{possessive_rule}_CASE_{case}",
                                normalized_surface=normalized,
                                binding_id=binding_id,
                            )
                            if candidate not in found:
                                found.append(candidate)
        for plural_candidate in _plural_analysis_candidates(
            surface, normalized, binding, canonical, binding_id
        ):
            if plural_candidate not in found:
                found.append(plural_candidate)
    return found


def _matches_parameter(analysis: Analysis, parameter: FunctionParameter) -> bool:
    if analysis.binding.value_type != parameter.value_type:
        return False
    if parameter.number is not None and analysis.number != parameter.number:
        return False
    if parameter.case is not None and analysis.case != parameter.case:
        return False
    if parameter.possessive is not None and analysis.possessive != parameter.possessive:
        return False

    if parameter.role == "VALUE":
        return analysis.case == "NOM"
    if analysis.case == "NOM":
        return False
    return CASE_TO_ROLE.get(analysis.case) == parameter.role


def resolve_call(
    signature: FunctionSignature,
    arguments: Iterable[str | ArgumentReference],
    bindings: dict[str, Binding],
) -> tuple[tuple[str, Analysis], ...]:
    args = tuple(arguments)
    params = signature.parameters
    if len(args) != len(params):
        raise ResolutionError(
            "ARITY_MISMATCH",
            f"{signature.name} expects {len(params)} arguments, received {len(args)}.",
        )

    surfaces = [arg.surface if isinstance(arg, ArgumentReference) else arg for arg in args]
    candidates = [analyse_identifier(surface, bindings) for surface in surfaces]

    for index, (arg, analyses) in enumerate(zip(args, candidates)):
        if isinstance(arg, ArgumentReference) and arg.binding_id is not None:
            candidates[index] = filter_candidates_by_binding(analyses, arg.binding_id)
        if not candidates[index]:
            raise ResolutionError(
                "UNRESOLVED_ARGUMENT",
                f"No analysis for argument: {surfaces[index]}",
                [{"surface": surfaces[index],
                  "requested_binding_id": getattr(arg, "binding_id", None)}],
            )

    solutions = []
    for param_order in permutations(range(len(params))):
        per_argument_matches = []
        for analyses, param_index in zip(candidates, param_order):
            parameter = params[param_index]
            matches = [a for a in analyses if _matches_parameter(a, parameter)]
            if not matches:
                per_argument_matches = []
                break
            per_argument_matches.append(matches)

        if not per_argument_matches:
            continue

        for selected in product(*per_argument_matches):
            assignment = tuple(
                (params[param_index].name, analysis)
                for param_index, analysis in zip(param_order, selected)
            )
            solutions.append(assignment)

    unique = list(dict.fromkeys(solutions))
    if not unique:
        raise ResolutionError(
            "AZMORPH_TYPE_MISMATCH",
            "No candidate satisfies the function's binding, role, and type constraints.",
            [{"argument": surface, "analyses": [a.__dict__ for a in found]}
             for surface, found in zip(surfaces, candidates)],
        )
    if len(unique) > 1:
        raise ResolutionError(
            "AZMORPH_AMBIGUOUS",
            "More than one morphological/parameter assignment remains valid.",
            [{"parameter_assignment": [
                {"parameter": name, "binding_id": analysis.binding_id,
                 "number": analysis.number, "case": analysis.case,
                 "possessive": analysis.possessive, "rule_id": analysis.rule_id}
                for name, analysis in solution
            ]} for solution in unique],
        )
    return unique[0]


def demo() -> None:
    bindings = {
        "qovluq": Binding("qovluq", "Mətn", surface_stems=("qovluğ",)),
        "arxiv": Binding("arxiv", "Mətn"),
        "ev": Binding("ev", "Mətn", binding_id="decl:ev:001"),
        "evin": Binding("evin", "Mətn", binding_id="decl:evin:002"),
    }
    signature = FunctionSignature(
        "köçür",
        (
            FunctionParameter("source", "Mətn", "SOURCE"),
            FunctionParameter("destination", "Mətn", "GOAL"),
        ),
    )
    print(resolve_call(signature, ("arxivə", "qovluqdan"), bindings))
    print("evin:", [(a.binding_id, a.case, a.possessive)
                    for a in analyse_identifier("evin", bindings)])


if __name__ == "__main__":
    demo()
