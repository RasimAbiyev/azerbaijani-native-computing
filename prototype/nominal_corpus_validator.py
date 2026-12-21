"""Structural validator for the source-traceable nominal morphology JSONL corpus.

This tool validates annotation shape and provenance references. It deliberately
does not judge whether a linguistic analysis is correct.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any

REQUIRED_FIELDS = {
    "id", "group_id", "lemma", "surface", "segmentation", "features",
    "gloss", "variety", "register", "source_id", "source_locator",
    "attestation_type", "analysis_status", "notes",
}
FEATURE_FIELDS = {"pos", "number", "possessive", "case"}
OPTIONAL_FIELDS = {"ambiguity_group_id"}
ALLOWED_NUMBER = {"SG", "PL"}
ALLOWED_POSSESSIVE = {"NONE", "1SG", "2SG", "3SG", "1PL", "2PL", "3PL", "UNCERTAIN"}
ALLOWED_CASE = {"NOM", "GEN", "DAT", "ACC", "LOC", "ABL", "UNCERTAIN"}
ALLOWED_STATUS = {
    "provisional_reviewed",
    "candidate_needs_second_review",
    "out_of_scope_reference",
    "reviewed",
    "accepted",
    "rejected",
}
ALLOWED_ATTESTATION = {
    "explicit_example", "corpus_attestation", "dictionary_entry",
    "elicited", "derived_example", "constructed", "unknown",
}


def _source_ids_from_protocol(protocol_path: Path) -> set[str]:
    if not protocol_path.exists():
        return set()
    text = protocol_path.read_text(encoding="utf-8")
    return set(re.findall(r"`(SRC-\d{3})`\s*:", text))


def validate_records(
    records: list[dict[str, Any]],
    declared_source_ids: set[str] | None = None,
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    seen_ids: set[str] = set()
    status_counts: Counter[str] = Counter()
    variety_counts: Counter[str] = Counter()
    group_members: Counter[str] = Counter()

    for line_no, record in enumerate(records, start=1):
        prefix = f"line {line_no}"
        if not isinstance(record, dict):
            errors.append(f"{prefix}: record must be a JSON object")
            continue

        missing = REQUIRED_FIELDS - record.keys()
        extra = record.keys() - REQUIRED_FIELDS - OPTIONAL_FIELDS
        if missing:
            errors.append(f"{prefix}: missing fields: {', '.join(sorted(missing))}")
        if extra:
            errors.append(f"{prefix}: unexpected fields: {', '.join(sorted(extra))}")

        item_id = record.get("id")
        if not isinstance(item_id, str) or not item_id.strip():
            errors.append(f"{prefix}: id must be a non-empty string")
        elif item_id in seen_ids:
            errors.append(f"{prefix}: duplicate id {item_id}")
        else:
            seen_ids.add(item_id)

        for field in ("group_id", "lemma", "surface", "gloss", "variety",
                      "register", "source_id", "source_locator", "attestation_type",
                      "analysis_status", "notes"):
            value = record.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{prefix}: {field} must be a non-empty string")

        segmentation = record.get("segmentation")
        if (not isinstance(segmentation, list) or not segmentation
                or any(not isinstance(part, str) or not part for part in segmentation)):
            errors.append(f"{prefix}: segmentation must be a non-empty list of non-empty strings")

        features = record.get("features")
        if not isinstance(features, dict):
            errors.append(f"{prefix}: features must be an object")
        else:
            missing_features = FEATURE_FIELDS - features.keys()
            extra_features = features.keys() - FEATURE_FIELDS
            if missing_features:
                errors.append(f"{prefix}: missing feature keys: {', '.join(sorted(missing_features))}")
            if extra_features:
                errors.append(f"{prefix}: unexpected feature keys: {', '.join(sorted(extra_features))}")
            if features.get("pos") not in {"NOUN", "PRON", "PROPN"}:
                errors.append(f"{prefix}: unsupported or missing features.pos")
            if features.get("number") not in ALLOWED_NUMBER:
                errors.append(f"{prefix}: unsupported or missing features.number")
            if features.get("possessive") not in ALLOWED_POSSESSIVE:
                errors.append(f"{prefix}: unsupported or missing features.possessive")
            if features.get("case") not in ALLOWED_CASE:
                errors.append(f"{prefix}: unsupported or missing features.case")

        status = record.get("analysis_status")
        if isinstance(status, str):
            status_counts[status] += 1
            if status not in ALLOWED_STATUS:
                errors.append(f"{prefix}: unknown analysis_status {status!r}")
            if status in {"accepted", "reviewed"}:
                warnings.append(f"{prefix}: status {status!r} requires documented human-review evidence")
            if status == "out_of_scope_reference":
                warnings.append(f"{prefix}: excluded from Standard Azerbaijani evaluation")
        variety = record.get("variety")
        if isinstance(variety, str):
            variety_counts[variety] += 1
        group_id = record.get("group_id")
        if isinstance(group_id, str) and group_id:
            group_members[group_id] += 1

        source_id = record.get("source_id")
        if isinstance(source_id, str) and declared_source_ids is not None:
            if source_id not in declared_source_ids:
                warnings.append(f"{prefix}: source_id {source_id!r} is not declared in the protocol source register")

        attestation = record.get("attestation_type")
        if attestation not in ALLOWED_ATTESTATION:
            errors.append(f"{prefix}: unknown or missing attestation_type")

        # Attestation strength and review status are separate dimensions.
        # A derived or constructed example cannot become gold solely by
        # receiving a favourable analysis_status label.
        if attestation in {"derived_example", "constructed", "elicited", "unknown"}:
            if status in {"reviewed", "accepted"}:
                errors.append(
                    f"{prefix}: {attestation!r} records cannot be marked {status!r}; "
                    "keep them outside the attested gold set"
                )
            elif status == "provisional_reviewed":
                warnings.append(
                    f"{prefix}: {attestation!r} is not a source-attested token; "
                    "do not include it in attestation-based evaluation"
                )

        if attestation in {"explicit_example", "corpus_attestation", "dictionary_entry"}:
            if status == "accepted":
                warnings.append(
                    f"{prefix}: accepted status requires a recorded independent review decision"
                )

        if (record.get("variety") == "Standard Azerbaijani"
                and status == "out_of_scope_reference"):
            warnings.append(f"{prefix}: Standard Azerbaijani label conflicts with out_of_scope_reference status")

    # Ambiguity groups are distinct from the legacy surface group_id.
    # They link multiple analyses of the same attested token/context.
    ambiguity_groups: dict[str, list[tuple[int, dict[str, Any]]]] = {}
    for line_no, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            continue
        ambiguity_id = record.get("ambiguity_group_id")
        if ambiguity_id is None:
            continue
        if not isinstance(ambiguity_id, str) or not ambiguity_id.strip():
            errors.append(f"line {line_no}: ambiguity_group_id must be a non-empty string")
            continue
        ambiguity_groups.setdefault(ambiguity_id, []).append((line_no, record))

    for ambiguity_id, members in sorted(ambiguity_groups.items()):
        if len(members) < 2:
            errors.append(
                f"ambiguity group {ambiguity_id!r}: must contain at least two analyses"
            )
            continue
        identity_fields = ("surface", "lemma", "variety", "register",
                           "source_id", "source_locator", "attestation_type")
        for field in identity_fields:
            values = {member.get(field) for _, member in members}
            if len(values) != 1:
                errors.append(
                    f"ambiguity group {ambiguity_id!r}: members disagree on {field}"
                )
        signatures = set()
        for _, member in members:
            features = member.get("features")
            if isinstance(features, dict):
                signatures.add(tuple(features.get(key) for key in
                                      ("pos", "number", "possessive", "case")))
        if len(signatures) != len(members):
            errors.append(
                f"ambiguity group {ambiguity_id!r}: duplicate or invalid feature analyses"
            )
        if any(member.get("attestation_type") in
               {"derived_example", "constructed", "elicited", "unknown"}
               for _, member in members):
            warnings.append(
                f"ambiguity group {ambiguity_id!r}: contains non-source-attested or elicited material; "
                "exclude from attestation-based gold evaluation"
            )

    duplicate_group_ids = sorted(group_id for group_id, count in group_members.items() if count > 1)
    return {
        "record_count": len(records),
        "error_count": len(errors),
        "warning_count": len(warnings),
        "errors": errors,
        "warnings": warnings,
        "status_counts": dict(sorted(status_counts.items())),
        "variety_counts": dict(sorted(variety_counts.items())),
        "duplicate_group_ids": duplicate_group_ids,
    }


def load_jsonl(path: Path) -> tuple[list[dict[str, Any]], list[str]]:
    records: list[dict[str, Any]] = []
    errors: list[str] = []
    for line_no, raw_line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), start=1):
        if not raw_line.strip():
            continue
        try:
            value = json.loads(raw_line)
        except json.JSONDecodeError as exc:
            errors.append(f"line {line_no}: invalid JSON: {exc.msg} (column {exc.colno})")
            continue
        if not isinstance(value, dict):
            errors.append(f"line {line_no}: top-level JSON value must be an object")
            continue
        records.append(value)
    return records, errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=Path, default=Path("research/nominal_corpus_seed.jsonl"))
    parser.add_argument("--protocol", type=Path, default=Path("research/NOMINAL_CORPUS_PROTOCOL.md"))
    args = parser.parse_args()

    if not args.corpus.exists():
        print(f"ERROR: corpus file not found: {args.corpus}")
        return 2

    records, parse_errors = load_jsonl(args.corpus)
    declared = _source_ids_from_protocol(args.protocol)
    report = validate_records(records, declared_source_ids=declared)
    report["errors"] = parse_errors + report["errors"]
    report["error_count"] = len(report["errors"])

    print(f"Corpus: {args.corpus}")
    print(f"Records parsed: {report['record_count']}")
    print(f"Errors: {report['error_count']}")
    print(f"Warnings: {report['warning_count']}")
    print(f"Statuses: {report['status_counts']}")
    print(f"Varieties: {report['variety_counts']}")
    print(f"Repeated group IDs: {report['duplicate_group_ids']}")
    for issue in report["errors"]:
        print(f"ERROR: {issue}")
    for issue in report["warnings"]:
        print(f"WARNING: {issue}")
    return 1 if report["error_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
