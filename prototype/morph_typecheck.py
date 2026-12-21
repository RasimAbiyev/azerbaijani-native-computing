"""Experimental Azerbaijani morphology candidate analyser and call resolver.

This is a deliberately limited prototype, not a complete analyser/compiler.
"""
from __future__ import annotations

from dataclasses import dataclass
import unicodedata
from itertools import permutations
from typing import Iterable


@dataclass(frozen=True)
class Binding:
    name: str
    value_type: str
    surface_stems: tuple[str, ...] = ()
    # Stable declaration identity; defaults to the canonical registry key.
    binding_id: str | None = None


@dataclass(frozen=True)
class FunctionParameter:
    name: str
    value_type: str
    role: str


@dataclass(frozen=True)
class FunctionSignature:
    name: str
    parameters: tuple[FunctionParameter, ...]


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
    normalized = canonical_identifier(stem)
    vowel = _last_vowel(normalized)
    back = vowel in BACK_VOWELS
    rounded = vowel in ROUNDED_BACK or vowel in ROUNDED_FRONT
    case_vowel = ("u" if back else "ü") if rounded else ("ı" if back else "i")
    dative_vowel = "a" if back else "ə"
    buffer = normalized[-1] in BACK_VOWELS | FRONT_VOWELS
    return {
        "GEN": ("n" if buffer else "") + case_vowel + "n",
        "ACC": ("n" if buffer else "") + case_vowel,
        "DAT": ("y" if buffer else "") + dative_vowel,
        "LOC": "d" + dative_vowel,
        "ABL": "d" + dative_vowel + "n",
    }


def filter_candidates_by_binding(
    analyses: Iterable[Analysis], binding_id: str
) -> list[Analysis]:
    """Keep analyses belonging to one exact declared binding identity."""
    return [analysis for analysis in analyses if analysis.binding_id == binding_id]


def analyse_identifier(surface: str, bindings: dict[str, Binding]) -> list[Analysis]:
    normalized = canonical_identifier(surface)
    found: list[Analysis] = []

    for key, binding in bindings.items():
        canonical = canonical_identifier(key)
        stems = (canonical,) + tuple(canonical_identifier(x) for x in binding.surface_stems)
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
                if normalized == matched_stem + suffix:
                    candidate = Analysis(
                        surface, canonical, case, binding, matched_stem,
                        possessive="NONE", rule_id=f"CASE_{case}",
                        normalized_surface=normalized, binding_id=binding_id,
                    )
                    if candidate not in found:
                        found.append(candidate)

            # 0.3.1: narrow consonant-final 2SG possessive rule.
            # Its surface suffix is identical to GEN in forms such as ev-in.
            # Keep both analyses instead of preferring one.
            if (matched_stem == canonical and matched_stem
                    and matched_stem[-1] not in BACK_VOWELS | FRONT_VOWELS):
                gen_suffix = suffixes["GEN"]
                if normalized == matched_stem + gen_suffix:
                    candidate = Analysis(
                        surface, canonical, "NOM", binding, matched_stem,
                        possessive="2SG", rule_id="POSS_2SG_CONSONANT_FINAL",
                        normalized_surface=normalized, binding_id=binding_id,
                    )
                    if candidate not in found:
                        found.append(candidate)
    return found


def resolve_call(
    signature: FunctionSignature,
    arguments: Iterable[str],
    bindings: dict[str, Binding],
) -> tuple[tuple[str, Analysis], ...]:
    args = tuple(arguments)
    params = signature.parameters
    if len(args) != len(params):
        raise ResolutionError(
            "ARITY_MISMATCH",
            f"{signature.name} expects {len(params)} arguments, received {len(args)}.",
        )

    candidates = [analyse_identifier(arg, bindings) for arg in args]
    for arg, analyses in zip(args, candidates):
        if not analyses:
            raise ResolutionError(
                "UNRESOLVED_ARGUMENT",
                f"No registered binding/case analysis for argument: {arg}",
            )

    solutions = []
    for param_order in permutations(range(len(params))):
        assignment = []
        valid = True
        for analyses, param_index in zip(candidates, param_order):
            parameter = params[param_index]
            matches = [
                a for a in analyses
                if a.case != "NOM"
                and a.possessive == "NONE"
                and CASE_TO_ROLE[a.case] == parameter.role
                and a.binding.value_type == parameter.value_type
            ]
            if len(matches) != 1:
                valid = False
                break
            assignment.append((parameter.name, matches[0]))
        if valid:
            solutions.append(tuple(assignment))

    unique = list(dict.fromkeys(solutions))
    if not unique:
        raise ResolutionError(
            "NO_VALID_ASSIGNMENT",
            "Arguments do not satisfy the function's role and type signature.",
            [{"argument": arg, "analyses": [a.__dict__ for a in found]}
             for arg, found in zip(args, candidates)],
        )
    if len(unique) > 1:
        raise ResolutionError(
            "AMBIGUOUS_CALL",
            "More than one complete argument-to-parameter assignment is valid.",
        )
    return unique[0]


def demo() -> None:
    bindings = {
        "qovluq": Binding("qovluq", "Mətn", surface_stems=("qovluğ",)),
        "arxiv": Binding("arxiv", "Mətn"),
        "ev": Binding("ev", "Mətn"),
    }
    signature = FunctionSignature(
        "köçür",
        (
            FunctionParameter("source", "Mətn", "SOURCE"),
            FunctionParameter("destination", "Mətn", "GOAL"),
        ),
    )
    print(resolve_call(signature, ("arxivə", "qovluqdan"), bindings))
    print("evin:", [(a.case, a.possessive, a.rule_id)
                    for a in analyse_identifier("evin", bindings)])


if __name__ == "__main__":
    demo()
