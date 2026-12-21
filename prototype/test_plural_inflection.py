import unittest

from plural_inflection import inflect_plural_noun


class PluralInflectionTests(unittest.TestCase):
    def test_plural_only_forms(self):
        self.assertEqual(inflect_plural_noun("ev"), "evlər")
        self.assertEqual(inflect_plural_noun("kitab"), "kitablar")

    def test_first_person_singular_possessive_with_locative(self):
        self.assertEqual(inflect_plural_noun("ev", "1SG", "LOC"), "evlərimdə")

    def test_second_person_singular_possessive_with_locative(self):
        self.assertEqual(inflect_plural_noun("ev", "2SG", "LOC"), "evlərində")

    def test_third_person_singular_possessive_with_dative(self):
        self.assertEqual(inflect_plural_noun("ev", "3SG", "DAT"), "evlərinə")

    def test_first_person_singular_possessive_with_dative(self):
        self.assertEqual(inflect_plural_noun("kitab", "1SG", "DAT"), "kitablarıma")

    def test_first_person_singular_possessive_with_ablative(self):
        self.assertEqual(
            inflect_plural_noun("universitet", "1SG", "ABL"),
            "universitetlərimdən",
        )

    def test_third_person_singular_possessive_with_locative_and_ablative(self):
        self.assertEqual(inflect_plural_noun("ev", "3SG", "LOC"), "evlərində")
        self.assertEqual(inflect_plural_noun("ev", "3SG", "ABL"), "evlərindən")

    def test_unsupported_plural_possessor_is_rejected(self):
        with self.assertRaises(ValueError):
            inflect_plural_noun("ev", "1PL", "ABL")

    def test_unknown_case_is_rejected(self):
        with self.assertRaises(ValueError):
            inflect_plural_noun("ev", "1SG", "INS")

    def test_nfc_normalization(self):
        import unicodedata
        decomposed = unicodedata.normalize("NFD", "gəmi")
        self.assertEqual(inflect_plural_noun(decomposed), "gəmilər")


if __name__ == "__main__":
    unittest.main()
