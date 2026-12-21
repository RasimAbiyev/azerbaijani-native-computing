import json
import tempfile
import unittest
from pathlib import Path

try:
    from .nominal_corpus_validator import load_jsonl, validate_records
except ImportError:
    from nominal_corpus_validator import load_jsonl, validate_records


def valid_record(item_id="AZNOM-TEST-0001"):
    return {
        "id": item_id,
        "group_id": "AZSURF-TEST-0001",
        "lemma": "ev",
        "surface": "evlər",
        "segmentation": ["ev", "-lər"],
        "features": {"pos": "NOUN", "number": "PL", "possessive": "NONE", "case": "NOM"},
        "gloss": "houses",
        "variety": "Standard Azerbaijani",
        "register": "neutral",
        "source_id": "SRC-001",
        "source_locator": "Example source, p. 1",
        "attestation_type": "explicit_example",
        "analysis_status": "candidate_needs_second_review",
        "notes": "Candidate record.",
    }


class NominalCorpusValidatorTests(unittest.TestCase):
    def test_valid_record_passes(self):
        report = validate_records([valid_record()], {"SRC-001"})
        self.assertEqual(report["error_count"], 0)

    def test_missing_required_field_fails(self):
        record = valid_record()
        del record["source_locator"]
        report = validate_records([record])
        self.assertTrue(any("source_locator" in item for item in report["errors"]))

    def test_unknown_feature_value_fails(self):
        record = valid_record()
        record["features"]["case"] = "COM"
        report = validate_records([record])
        self.assertTrue(any("features.case" in item for item in report["errors"]))

    def test_duplicate_ids_fail(self):
        report = validate_records([valid_record(), valid_record()])
        self.assertTrue(any("duplicate id" in item for item in report["errors"]))

    def test_undeclared_source_is_warning_not_linguistic_failure(self):
        report = validate_records([valid_record()], {"SRC-002"})
        self.assertEqual(report["error_count"], 0)
        self.assertTrue(any("not declared" in item for item in report["warnings"]))

    def test_out_of_scope_record_is_reported(self):
        record = valid_record()
        record["variety"] = "Iranian Azerbaijani"
        record["analysis_status"] = "out_of_scope_reference"
        report = validate_records([record])
        self.assertTrue(any("excluded from Standard Azerbaijani evaluation" in item
                            for item in report["warnings"]))

    def test_derived_example_cannot_be_accepted(self):
        record = valid_record()
        record["attestation_type"] = "derived_example"
        record["analysis_status"] = "accepted"
        report = validate_records([record])
        self.assertTrue(any("cannot be marked 'accepted'" in item for item in report["errors"]))

    def test_constructed_example_cannot_be_reviewed(self):
        record = valid_record()
        record["attestation_type"] = "constructed"
        record["analysis_status"] = "reviewed"
        report = validate_records([record])
        self.assertTrue(any("cannot be marked 'reviewed'" in item for item in report["errors"]))

    def test_derived_example_provisional_status_warns(self):
        record = valid_record()
        record["attestation_type"] = "derived_example"
        record["analysis_status"] = "provisional_reviewed"
        report = validate_records([record])
        self.assertTrue(any("not a source-attested token" in item for item in report["warnings"]))

    def test_source_attestation_accepted_requires_review_evidence_warning(self):
        record = valid_record()
        record["attestation_type"] = "explicit_example"
        record["analysis_status"] = "accepted"
        report = validate_records([record])
        self.assertTrue(any("independent review decision" in item for item in report["warnings"]))

    def test_valid_ambiguity_group_requires_same_token_context(self):
        first = valid_record("AZNOM-AMB-0001")
        second = valid_record("AZNOM-AMB-0002")
        first["ambiguity_group_id"] = "kitablari-context-01"
        second["ambiguity_group_id"] = "kitablari-context-01"
        first["surface"] = second["surface"] = "kitabları"
        first["lemma"] = second["lemma"] = "kitab"
        first["features"] = {
            "pos": "NOUN", "number": "PL", "possessive": "3SG", "case": "NOM"
        }
        second["features"] = {
            "pos": "NOUN", "number": "PL", "possessive": "NONE", "case": "ACC"
        }
        report = validate_records([first, second], {"SRC-001"})
        self.assertEqual(report["error_count"], 0, report["errors"])

    def test_ambiguity_group_rejects_surface_mismatch(self):
        first = valid_record("AZNOM-AMB-0001")
        second = valid_record("AZNOM-AMB-0002")
        first["ambiguity_group_id"] = second["ambiguity_group_id"] = "g-surface"
        second["surface"] = "dəftərləri"
        report = validate_records([first, second], {"SRC-001"})
        self.assertTrue(any("disagree on surface" in item for item in report["errors"]))

    def test_ambiguity_group_rejects_source_context_mismatch(self):
        first = valid_record("AZNOM-AMB-0001")
        second = valid_record("AZNOM-AMB-0002")
        first["ambiguity_group_id"] = second["ambiguity_group_id"] = "g-source"
        second["source_locator"] = "Different sentence, p. 2"
        report = validate_records([first, second], {"SRC-001"})
        self.assertTrue(any("disagree on source_locator" in item for item in report["errors"]))

    def test_ambiguity_group_rejects_duplicate_feature_analysis(self):
        first = valid_record("AZNOM-AMB-0001")
        second = valid_record("AZNOM-AMB-0002")
        first["ambiguity_group_id"] = second["ambiguity_group_id"] = "g-duplicate"
        report = validate_records([first, second], {"SRC-001"})
        self.assertTrue(any("duplicate or invalid feature analyses" in item
                            for item in report["errors"]))

    def test_ambiguity_group_requires_multiple_members(self):
        record = valid_record()
        record["ambiguity_group_id"] = "single-member"
        report = validate_records([record], {"SRC-001"})
        self.assertTrue(any("must contain at least two analyses" in item
                            for item in report["errors"]))

    def test_jsonl_loader_reports_malformed_line(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.jsonl"
            path.write_text(json.dumps(valid_record()) + "\n{bad json}\n", encoding="utf-8")
            records, errors = load_jsonl(path)
        self.assertEqual(len(records), 1)
        self.assertEqual(len(errors), 1)
        self.assertIn("invalid JSON", errors[0])


if ( __name__ == "__main__"):
    unittest.main()
