import unittest
try:  # Support both package-style invocation and unittest discovery in prototype/.
    from .nominal_feature_schema import (
        FeatureValidationError, migrate_legacy_features,
        validate_analysis_group, validate_feature_record,
    )
except ImportError:
    from nominal_feature_schema import (
        FeatureValidationError, migrate_legacy_features,
        validate_analysis_group, validate_feature_record,
    )


def record(**changes):
    value = {
        "schema_version": "2.0-draft", "possessed_number": "SG",
        "possessive_person": "NONE", "possessor_number": "UNKNOWN",
        "possessive_exponent": None, "case": "NOM",
        "construction_type": "BARE", "analysis_status": "SINGLE",
    }
    value.update(changes)
    return value


class FeatureSchemaTests(unittest.TestCase):
    def test_valid_bare_record(self):
        validate_feature_record(record())

    def test_valid_possessive_record(self):
        validate_feature_record(record(
            possessed_number="PL", possessive_person="1",
            possessive_exponent="-ımız", construction_type="POSSESSIVE_CASE",
            case="LOC"))

    def test_rejects_missing_field(self):
        value = record()
        del value["case"]
        with self.assertRaises(FeatureValidationError):
            validate_feature_record(value)

    def test_rejects_extra_field(self):
        with self.assertRaises(FeatureValidationError):
            validate_feature_record(record(unreviewed=True))

    def test_rejects_nonpossessive_features(self):
        for changes in ({"possessor_number": "PL"},
                        {"possessive_exponent": "-i"},
                        {"construction_type": "POSSESSIVE"}):
            with self.subTest(changes=changes), self.assertRaises(FeatureValidationError):
                validate_feature_record(record(**changes))

    def test_rejects_possessive_without_exponent(self):
        with self.assertRaises(FeatureValidationError):
            validate_feature_record(record(
                possessive_person="3", construction_type="POSSESSIVE"))

    def test_rejects_ambiguous_without_group(self):
        with self.assertRaises(FeatureValidationError):
            validate_feature_record(record(analysis_status="AMBIGUOUS"))

    def test_valid_ambiguity_group(self):
        a = record(analysis_status="AMBIGUOUS", analysis_group_id="evleri-01")
        b = record(possessed_number="PL", possessive_person="3",
                   possessor_number="UNKNOWN", possessive_exponent="-i",
                   construction_type="POSSESSIVE", analysis_status="AMBIGUOUS",
                   analysis_group_id="evleri-01")
        validate_analysis_group([a, b])

    def test_rejects_single_member_group(self):
        with self.assertRaises(FeatureValidationError):
            validate_analysis_group([record(
                analysis_status="AMBIGUOUS", analysis_group_id="g1")])

    def test_rejects_duplicate_analyses_in_group(self):
        a = record(analysis_status="AMBIGUOUS", analysis_group_id="dup-01")
        b = record(analysis_status="AMBIGUOUS", analysis_group_id="dup-01")
        with self.assertRaises(FeatureValidationError):
            validate_analysis_group([a, b])

    def test_accepts_distinct_case_and_possessive_analyses(self):
        possessive = record(
            possessed_number="PL", possessive_person="3",
            possessor_number="SG", possessive_exponent="-ı",
            construction_type="POSSESSIVE", analysis_status="AMBIGUOUS",
            analysis_group_id="kitablari-01")
        accusative = record(
            possessed_number="PL", possessive_person="NONE",
            possessor_number="UNKNOWN", possessive_exponent=None,
            case="ACC", construction_type="BARE",
            analysis_status="AMBIGUOUS", analysis_group_id="kitablari-01")
        validate_analysis_group([possessive, accusative])

    def test_legacy_migration_is_conservative(self):
        result = migrate_legacy_features(number="PL", case="LOC", possessive="1SG")
        self.assertEqual(result["possessed_number"], "PL")
        self.assertEqual(result["possessive_person"], "1")
        self.assertEqual(result["possessor_number"], "UNKNOWN")
        self.assertIsNone(result["possessive_exponent"])
        self.assertEqual(result["construction_type"], "UNRESOLVED")
        self.assertEqual(result["analysis_status"], "UNDERDETERMINED")
        validate_feature_record(result)

    def test_legacy_unknown_label_fails_closed(self):
        with self.assertRaises(FeatureValidationError):
            migrate_legacy_features(number="PL", case="NOM", possessive="3PL")


if __name__ == "__main__":
    unittest.main()
