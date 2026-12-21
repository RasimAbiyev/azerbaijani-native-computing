"""Validator for the draft AZERLANG nominal morphology feature schema v2."""
from __future__ import annotations
from typing import Any

SCHEMA_VERSION = "2.0-draft"
NUMBERS = {"SG", "PL", "UNKNOWN"}
PERSONS = {"1", "2", "3", "NONE"}
CASES = {"NOM", "GEN", "ACC", "DAT", "LOC", "ABL"}
CONSTRUCTIONS = {"BARE", "POSSESSIVE", "POSSESSIVE_CASE", "UNRESOLVED"}
STATUSES = {"SINGLE", "AMBIGUOUS", "UNDERDETERMINED"}
REQUIRED = {"schema_version", "possessed_number", "possessive_person",
            "possessor_number", "possessive_exponent", "case",
            "construction_type", "analysis_status"}
ALLOWED = REQUIRED | {"analysis_group_id"}


class FeatureValidationError(ValueError):
    pass


def validate_feature_record(record: dict[str, Any]) -> None:
    if not isinstance(record, dict):
        raise FeatureValidationError("record must be a dictionary")
    missing, extra = REQUIRED - record.keys(), record.keys() - ALLOWED
    if missing:
        raise FeatureValidationError(f"missing fields: {sorted(missing)}")
    if extra:
        raise FeatureValidationError(f"unexpected fields: {sorted(extra)}")
    enums = {
        "schema_version": {SCHEMA_VERSION},
        "possessed_number": NUMBERS,
        "possessive_person": PERSONS,
        "possessor_number": NUMBERS,
        "case": CASES,
        "construction_type": CONSTRUCTIONS,
        "analysis_status": STATUSES,
    }
    for field, allowed in enums.items():
        if record[field] not in allowed:
            raise FeatureValidationError(f"invalid {field}")
    exponent = record["possessive_exponent"]
    if exponent is not None and (not isinstance(exponent, str) or not exponent):
        raise FeatureValidationError("possessive_exponent must be null or non-empty string")
    group_id = record.get("analysis_group_id")
    if group_id is not None and (not isinstance(group_id, str) or not group_id.strip()):
        raise FeatureValidationError("analysis_group_id must be non-empty string")
    if record["possessive_person"] == "NONE":
        if record["possessor_number"] != "UNKNOWN" or exponent is not None:
            raise FeatureValidationError("non-possessive record has possessive features")
        if record["construction_type"] != "BARE":
            raise FeatureValidationError("non-possessive record must be BARE")
    else:
        if exponent is None:
            if not (record["analysis_status"] == "UNDERDETERMINED"
                    and record["construction_type"] == "UNRESOLVED"):
                raise FeatureValidationError(
                    "missing exponent is allowed only for underdetermined unresolved records")
        elif record["construction_type"] not in {"POSSESSIVE", "POSSESSIVE_CASE"}:
            raise FeatureValidationError("possessive record requires possessive construction")
    if record["analysis_status"] == "AMBIGUOUS" and group_id is None:
        raise FeatureValidationError("ambiguous record requires analysis_group_id")
    if record["analysis_status"] != "AMBIGUOUS" and group_id is not None:
        raise FeatureValidationError("only ambiguous records may carry analysis_group_id")


def validate_analysis_group(records: list[dict[str, Any]]) -> None:
    """Validate feature-level consistency for one ambiguity group.

    Surface form and lemma are intentionally not checked here because this
    feature-record schema does not contain lexical identity fields. A corpus
    wrapper must ensure that all members refer to the same token/lemma.
    """
    if not isinstance(records, list) or len(records) < 2:
        raise FeatureValidationError("ambiguity group must contain at least two records")
    for item in records:
        validate_feature_record(item)
    ids = {item["analysis_group_id"] for item in records}
    if len(ids) != 1 or None in ids:
        raise FeatureValidationError("group members must share analysis_group_id")
    if any(item["analysis_status"] != "AMBIGUOUS" for item in records):
        raise FeatureValidationError("all group members must be AMBIGUOUS")

    # An ambiguity group must encode genuinely different feature analyses.
    # Ignore the group ID/status themselves when comparing candidate content.
    signatures = {
        tuple(item[field] for field in (
            "possessed_number", "possessive_person", "possessor_number",
            "possessive_exponent", "case", "construction_type"))
        for item in records
    }
    if len(signatures) != len(records):
        raise FeatureValidationError("ambiguity group contains duplicate analyses")


def migrate_legacy_features(*, number: str, case: str, possessive: str) -> dict[str, Any]:
    if number not in {"SG", "PL"} or case not in CASES:
        raise FeatureValidationError("legacy number or case is not mappable")
    mapping = {"NONE": "NONE", "1SG": "1", "2SG": "2", "3SG": "3"}
    if possessive not in mapping:
        raise FeatureValidationError("legacy possessive value is not mappable")
    person = mapping[possessive]
    return {
        "schema_version": SCHEMA_VERSION,
        "possessed_number": number,
        "possessive_person": person,
        "possessor_number": "UNKNOWN",
        "possessive_exponent": None,
        "case": case,
        "construction_type": "BARE" if person == "NONE" else "UNRESOLVED",
        "analysis_status": "UNDERDETERMINED",
    }
