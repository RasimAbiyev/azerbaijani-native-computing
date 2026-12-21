import unittest
import unicodedata

from plural_rules import plural_suffix_for_stem


class PluralSuffixTests(unittest.TestCase):
    def test_back_vowel_examples(self):
        for stem in ("bazar", "kitab", "qapı", "qutu", "ordu"):
            with self.subTest(stem=stem):
                self.assertEqual(plural_suffix_for_stem(stem), "-lar")

    def test_front_vowel_examples(self):
        for stem in ("ev", "gəmi", "göz", "üz", "qələm"):
            with self.subTest(stem=stem):
                self.assertEqual(plural_suffix_for_stem(stem), "-lər")

    def test_last_vowel_controls_suffix_in_mixed_vowel_loanwords(self):
        self.assertEqual(plural_suffix_for_stem("kitab"), "-lar")
        self.assertEqual(plural_suffix_for_stem("müəllim"), "-lər")

    def test_all_nine_vowels_are_classified(self):
        expected = {
            "a": "-lar", "ı": "-lar", "o": "-lar", "u": "-lar",
            "ə": "-lər", "e": "-lər", "i": "-lər", "ö": "-lər", "ü": "-lər",
        }
        for vowel, suffix in expected.items():
            with self.subTest(vowel=vowel):
                self.assertEqual(plural_suffix_for_stem("x" + vowel), suffix)

    def test_nfc_normalization(self):
        decomposed = unicodedata.normalize("NFD", "gəmi")
        self.assertEqual(plural_suffix_for_stem(decomposed), "-lər")

    def test_stem_without_vowel_is_rejected(self):
        with self.assertRaises(ValueError):
            plural_suffix_for_stem("str")


if __name__ == "__main__":
    unittest.main()
