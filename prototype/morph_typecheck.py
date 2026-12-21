"""Deterministic morphology/type-checking research prototype.

This is a deliberately small candidate analyser, not a complete Azerbaijani
morphological analyser. Suffix inventory and lexical bindings are explicit.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import permutations
from typing import Iterable


@dataclass(frozen=True)
class Binding:
    name: str
    value_type: str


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


# Prototype allomorph inventory only. It is not a complete morphophonological
# implementation; no automatic harmony or consonant alternation is inferred.
SUFFIXES: dict[str, tuple[str, ...]] = {
    "GEN": ("nın", "nin", "nun", "nün", "ın", "in", "un", "ün"),
    "ACC": ("nı", "ni", "nu", "nü", "ı", "i", "u", "ü"),
    "DAT": ("ya", "yə", "a", "ə"),
    "LOC": ("da", "də", "ta", "tə"),
    "ABL": ("dan", "dən", "tan", "tən"),
}
CASE_TO_ROLE = {
    "GEN": "GENITIVE",
    "ACC": "ACCUSATIVE",
    "DAT": "GOAL",
    "LOC": "LOCATION",
    "ABL": "SOURCE",
}


class ResolutionError(Exception):
    def __init__(self, code: str, message: str, details: list | None = None):
        super().__init__(message)
        self.code = code
        self.details = details or []


def analyse_identifier(surface: str, bindings: dict[str, Binding]) -> list[Analysis]:
    """Return all exact lexical/case candidates; never guess between them."""
    s = surface.casefold()
    found: list[Analysis] = []

    # Bare identifiers are nominative arguments. They have no case role.
    if s in bindings:
        found.append(Analysis(surface, s, "NOM", bindings[s]))

    for case, forms in SUFFIXES.items():
        for suffix in sorted(forms, key=len, reverse=True):
            if not s.endswith(suffix) or len(s) <= len(suffix):
                continue
            stem = s[:-len(suffix)]
            binding = bindings.get(stem)
            if binding is not None:
                candidate = Analysis(surface, stem, case, binding)
                if candidate not in found:
                    found.append(candidate)
    return found


def resolve_call(
    signature: FunctionSignature,
    arguments: Iterable[str],
    bindings: dict[str, Binding],
) -> tuple[tuple[str, Analysis], ...]:
    """Find exactly one global assignment of arguments to parameters."""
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

    solutions: list[tuple[tuple[str, Analysis], ...]] = []
    for param_order in permutations(range(len(params))):
        assignment: list[tuple[str, Analysis]] = []
        used_params: set[int] = set()
        valid = True
        for arg, analyses, param_index in zip(args, candidates, param_order):
            p = params[param_index]
            matches = [
                a for a in analyses
                if a.case != "NOM"
                and CASE_TO_ROLE[a.case] == p.role
                and a.binding.value_type == p.value_type
            ]
            if len(matches) != 1:
                valid = False
                break
            assignment.append((p.name, matches[0]))
            used_params.add(param_index)
        if valid and len(used_params) == len(params):
            solutions.append(tuple(assignment))

    # Deduplicate identical semantic assignments.
    unique = list(dict.fromkeys(solutions))
    if not unique:
        raise ResolutionError(
            "NO_VALID_ASSIGNMENT",
            "Arguments do not satisfy the function's role and type signature.",
            [{"argument": a, "analyses": [x.__dict__ for x in c]}
             for a, c in zip(args, candidates)],
        )
    if len(unique) > 1:
        raise ResolutionError(
            "AMBIGUOUS_CALL",
            "More than one complete argument-to-parameter assignment is valid.",
        )
    return unique[0]


def demo() -> None:
    bindings = {
        "qovluq": Binding("qovluq", "Mətn"),
        "arxiv": Binding("arxiv", "Mətn"),
        "məkan": Binding("məkan", "Mətn"),
    }
    move = FunctionSignature(
        "köçür",
        (
            FunctionParameter("source", "Mətn", "SOURCE"),
            FunctionParameter("destination", "Mətn", "GOAL"),
        ),
    )
    print(resolve_call(move, ("arxivə", "qovluqdan"), bindings))


if __name__ == "__main__":
    demo()
