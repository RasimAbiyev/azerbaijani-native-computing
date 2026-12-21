import unittest
import unicodedata

from morph_rules import validate_rule_tables

from morph_typecheck import (
    Analysis, ArgumentReference, Binding, FunctionParameter, FunctionSignature, HarmonyFeatures, MorphFeatures, ResolutionError,
    analyse_identifier, canonical_identifier, filter_candidates_by_binding,
    harmony_features, resolve_call, stem_surface_variants, suffixes_for_stem,
)


class MorphTypecheckTests(unittest.TestCase):
    def setUp(self):
        self.bindings = {
            "qovluq": Binding("qovluq", "Mətn", surface_stems=("qovluğ",)),
            "arxiv": Binding("arxiv", "Mətn"),
            "məkan": Binding("məkan", "Mətn"),
            "say": Binding("say", "Tam"),
            "ana": Binding("ana", "Mətn"),
            "gəmi": Binding("gəmi", "Mətn"),
            "ordu": Binding("ordu", "Mətn"),
            "gül": Binding("gül", "Mətn"),
            "ev": Binding("ev", "Mətn"),
        }
        self.move = FunctionSignature(
            "köçür",
            (
                FunctionParameter("source", "Mətn", "SOURCE"),
                FunctionParameter("destination", "Mətn", "GOAL"),
            ),
        )


    def test_declarative_morphology_rule_tables_validate(self):
        validate_rule_tables()

    def test_back_vowel_ablative(self):
        a = analyse_identifier("qovluqdan", self.bindings)
        self.assertEqual([(x.stem, x.case) for x in a], [("qovluq", "ABL")])

    def test_front_vowel_dative(self):
        a = analyse_identifier("arxivə", self.bindings)
        self.assertEqual([(x.stem, x.case) for x in a], [("arxiv", "DAT")])

    def test_vowel_final_buffer_y(self):
        a = analyse_identifier("anaya", self.bindings)
        self.assertEqual([(x.stem, x.case) for x in a], [("ana", "DAT")])

    def test_vowel_final_buffer_n_accusative_preserves_possessive_ambiguity(self):
        analyses = analyse_identifier("ananı", self.bindings)
        self.assertEqual(
            {(a.stem, a.case, a.possessive) for a in analyses},
            {
                ("ana", "ACC", "NONE"),
                ("ana", "ACC", "2SG"),
            },
        )

    def test_vowel_final_possessive_nominative_paradigm(self):
        expected = {
            "anam": ("1SG", "POSS_1SG_VOWEL_FINAL"),
            "anan": ("2SG", "POSS_2SG_VOWEL_FINAL"),
            "anası": ("3SG", "POSS_3SG_VOWEL_FINAL"),
        }
        for surface, (person, rule_id) in expected.items():
            with self.subTest(surface=surface):
                analyses = analyse_identifier(surface, self.bindings)
                self.assertIn(
                    ("NOM", person, rule_id),
                    {(a.case, a.possessive, a.rule_id) for a in analyses},
                )

    def test_vowel_final_first_and_second_person_possessive_cases(self):
        # 1SG and 2SG possessive suffixes attach directly to ana;
        # their resulting consonant-final stems take ordinary case suffixes.
        cases = {
            "anamın": ("GEN", "1SG"),
            "anamı": ("ACC", "1SG"),
            "anama": ("DAT", "1SG"),
            "anamda": ("LOC", "1SG"),
            "anamdan": ("ABL", "1SG"),
            "ananın": ("GEN", "2SG"),
            "ananı": ("ACC", "2SG"),
            "anana": ("DAT", "2SG"),
            "ananda": ("LOC", "2SG"),
            "anandan": ("ABL", "2SG"),
        }
        for surface, expected_analysis in cases.items():
            with self.subTest(surface=surface):
                analyses = analyse_identifier(surface, self.bindings)
                self.assertIn(
                    expected_analysis,
                    {(a.case, a.possessive) for a in analyses},
                )

    def test_vowel_final_third_person_possessive_cases(self):
        cases = {
            "anasının": ("GEN", "3SG"),
            "anasını": ("ACC", "3SG"),
            "anasına": ("DAT", "3SG"),
            "anasında": ("LOC", "3SG"),
            "anasından": ("ABL", "3SG"),
        }
        for surface, expected_analysis in cases.items():
            with self.subTest(surface=surface):
                analyses = analyse_identifier(surface, self.bindings)
                self.assertIn(
                    expected_analysis,
                    {(a.case, a.possessive) for a in analyses},
                )

    def test_vowel_final_front_unrounded_possessive_harmony(self):
        cases = {
            "gəmim": ("NOM", "1SG"),
            "gəmin": ("NOM", "2SG"),
            "gəmisi": ("NOM", "3SG"),
            "gəmimin": ("GEN", "1SG"),
            "gəminin": ("GEN", "2SG"),
            "gəmisinin": ("GEN", "3SG"),
            "gəmisinə": ("DAT", "3SG"),
        }
        for surface, expected in cases.items():
            with self.subTest(surface=surface):
                analyses = analyse_identifier(surface, self.bindings)
                self.assertIn(
                    expected, {(a.case, a.possessive) for a in analyses}
                )

    def test_vowel_final_back_rounded_possessive_harmony(self):
        cases = {
            "ordum": ("NOM", "1SG"),
            "ordun": ("NOM", "2SG"),
            "ordusu": ("NOM", "3SG"),
            "ordumun": ("GEN", "1SG"),
            "ordunun": ("GEN", "2SG"),
            "ordusunun": ("GEN", "3SG"),
            "ordusuna": ("DAT", "3SG"),
        }
        for surface, expected in cases.items():
            with self.subTest(surface=surface):
                analyses = analyse_identifier(surface, self.bindings)
                self.assertIn(
                    expected, {(a.case, a.possessive) for a in analyses}
                )

    def test_harmony_features_back_rounded_consonant_final(self):
        features = harmony_features("qovluq")
        self.assertEqual(
            features,
            HarmonyFeatures(
                last_vowel="u",
                back=True,
                rounded=True,
                stem_ends_in_vowel=False,
                high_vowel="u",
                low_vowel="a",
                nasal_buffer="",
                glide_buffer="",
            ),
        )

    def test_harmony_features_front_rounded_consonant_final(self):
        features = harmony_features("gül")
        self.assertEqual(
            (
                features.last_vowel, features.back, features.rounded,
                features.stem_ends_in_vowel, features.high_vowel,
                features.low_vowel,
            ),
            ("ü", False, True, False, "ü", "ə"),
        )

    def test_harmony_features_front_unrounded_vowel_final(self):
        features = harmony_features("gəmi")
        self.assertEqual(
            (
                features.last_vowel, features.back, features.rounded,
                features.stem_ends_in_vowel, features.high_vowel,
                features.low_vowel, features.nasal_buffer,
                features.glide_buffer,
            ),
            ("i", False, False, True, "i", "ə", "n", "y"),
        )

    def test_harmony_features_back_unrounded_vowel_final(self):
        features = harmony_features("ana")
        self.assertEqual(
            (
                features.last_vowel, features.back, features.rounded,
                features.stem_ends_in_vowel, features.high_vowel,
                features.low_vowel, features.nasal_buffer,
                features.glide_buffer,
            ),
            ("a", True, False, True, "ı", "a", "n", "y"),
        )

    def test_harmony_features_covers_all_nine_vowels(self):
        expected = {
            "a": (True, False, "ı", "a"),
            "ı": (True, False, "ı", "a"),
            "o": (True, True, "u", "a"),
            "u": (True, True, "u", "a"),
            "e": (False, False, "i", "ə"),
            "ə": (False, False, "i", "ə"),
            "i": (False, False, "i", "ə"),
            "ö": (False, True, "ü", "ə"),
            "ü": (False, True, "ü", "ə"),
        }
        stems = {
            "a": "at", "ı": "qır", "o": "ot", "u": "qum",
            "e": "bel", "ə": "sət", "i": "it", "ö": "göl",
            "ü": "gül",
        }
        for vowel, stem in stems.items():
            with self.subTest(vowel=vowel):
                features = harmony_features(stem)
                self.assertEqual(
                    (
                        features.back, features.rounded,
                        features.high_vowel, features.low_vowel,
                    ),
                    expected[vowel],
                )

    def test_harmony_features_rejects_stem_without_vowel(self):
        with self.assertRaises(ValueError):
            harmony_features("str")

    def test_rounded_back_harmony(self):
        self.assertEqual(suffixes_for_stem("qovluq")["GEN"], "un")
        self.assertEqual(suffixes_for_stem("qovluq")["ACC"], "u")

    def test_rounded_front_harmony(self):
        self.assertEqual(suffixes_for_stem("gül")["GEN"], "ün")
        self.assertEqual(suffixes_for_stem("gül")["ACC"], "ü")

    def test_q_to_gh_stem_variant_is_derived(self):
        self.assertEqual(stem_surface_variants("qovluq"), ("qovluq", "qovluğ"))

    def test_k_to_y_stem_variant_is_derived(self):
        self.assertEqual(stem_surface_variants("ürək"), ("ürək", "ürəy"))

    def test_k_to_y_variant_supports_genitive_analysis(self):
        bindings = {"ürək": Binding("ürək", "Mətn")}
        analyses = analyse_identifier("ürəyin", bindings)
        self.assertEqual(
            [(a.stem, a.case, a.matched_stem, a.rule_id) for a in analyses],
            [("ürək", "GEN", "ürəy", "CASE_GEN")],
        )

    def test_lexical_binding_can_block_derived_stem_alternation(self):
        bindings = {
            "qovluq": Binding(
                "qovluq", "Mətn",
                blocked_alternation_rules=("STEM_Q_TO_GH",),
            )
        }
        self.assertEqual(
            analyse_identifier("qovluğun", bindings),
            [],
        )
        self.assertEqual(
            [(a.stem, a.case) for a in analyse_identifier("qovluqdan", bindings)],
            [("qovluq", "ABL")],
        )

    def test_blocking_one_alternation_does_not_disable_other_rules(self):
        bindings = {
            "ürək": Binding(
                "ürək", "Mətn",
                blocked_alternation_rules=("STEM_Q_TO_GH",),
            )
        }
        self.assertEqual(
            [(a.stem, a.case, a.matched_stem)
             for a in analyse_identifier("ürəyin", bindings)],
            [("ürək", "GEN", "ürəy")],
        )

    def test_derived_alternants_do_not_accept_consonant_initial_suffixes(self):
        qovluq = {"qovluq": Binding("qovluq", "Mətn")}
        urek = {"ürək": Binding("ürək", "Mətn")}
        self.assertEqual(analyse_identifier("qovluğda", qovluq), [])
        self.assertEqual(analyse_identifier("ürəy də".replace(" ", ""), urek), [])

    def test_explicit_q_to_gh_stem_variant(self):
        a = analyse_identifier("qovluğun", self.bindings)
        self.assertEqual([(x.stem, x.case, x.matched_stem) for x in a],
                         [("qovluq", "GEN", "qovluğ")])

    def test_evin_preserves_genitive_and_possessive_candidates(self):
        analyses = analyse_identifier("evin", self.bindings)
        self.assertEqual(
            {(a.case, a.possessive, a.rule_id) for a in analyses},
            {
                ("GEN", "NONE", "CASE_GEN"),
                ("NOM", "2SG", "POSS_2SG_CONSONANT_FINAL"),
            },
        )

    def test_first_person_possessive_nominative(self):
        analyses = analyse_identifier("evim", self.bindings)
        self.assertEqual(
            [(a.case, a.possessive, a.rule_id) for a in analyses],
            [("NOM", "1SG", "POSS_1SG_CONSONANT_FINAL")],
        )

    def test_first_person_possessive_ablative_composition(self):
        analyses = analyse_identifier("evimdən", self.bindings)
        self.assertEqual(
            [(a.stem, a.case, a.possessive, a.rule_id) for a in analyses],
            [("ev", "ABL", "1SG",
              "POSS_1SG_CONSONANT_FINAL_CASE_ABL")],
        )

    def test_second_person_possessive_ablative_composition(self):
        analyses = analyse_identifier("evindən", self.bindings)
        candidates = {
            (a.stem, a.case, a.possessive, a.rule_id) for a in analyses
        }
        # "evindən" is homonymous: 2SG possessed stem "evin" + "dən"
        # and 3SG possessed stem "evi" + "ndən".
        self.assertIn(
            ("ev", "ABL", "2SG",
             "POSS_2SG_CONSONANT_FINAL_CASE_ABL"),
            candidates,
        )

    def test_third_person_possessive_nominative_preserves_accusative_ambiguity(self):
        analyses = analyse_identifier("evi", self.bindings)
        self.assertEqual(
            {(a.case, a.possessive, a.rule_id) for a in analyses},
            {
                ("ACC", "NONE", "CASE_ACC"),
                ("NOM", "3SG", "POSS_3SG_CONSONANT_FINAL"),
            },
        )

    def test_third_person_possessive_genitive_composition(self):
        analyses = analyse_identifier("evinin", self.bindings)
        self.assertEqual(
            {(a.case, a.possessive) for a in analyses},
            {("GEN", "2SG"), ("GEN", "3SG")},
        )

    def test_third_person_possessive_accusative_composition(self):
        analyses = analyse_identifier("evini", self.bindings)
        self.assertEqual(
            {(a.case, a.possessive) for a in analyses},
            {("ACC", "2SG"), ("ACC", "3SG")},
        )

    def test_third_person_possessive_dative_composition(self):
        analyses = analyse_identifier("evinə", self.bindings)
        self.assertEqual(
            {(a.stem, a.case, a.possessive, a.rule_id) for a in analyses},
            {
                ("ev", "DAT", "2SG",
                 "POSS_2SG_CONSONANT_FINAL_CASE_DAT"),
                ("ev", "DAT", "3SG",
                 "POSS_3SG_CONSONANT_FINAL_CASE_DAT"),
            },
        )

    def test_third_person_possessive_locative_composition(self):
        analyses = analyse_identifier("evində", self.bindings)
        self.assertEqual(
            {(a.case, a.possessive) for a in analyses},
            {("LOC", "2SG"), ("LOC", "3SG")},
        )

    def test_third_person_possessive_ablative_composition(self):
        analyses = analyse_identifier("evindən", self.bindings)
        self.assertEqual(
            {(a.stem, a.case, a.possessive, a.rule_id) for a in analyses},
            {
                ("ev", "ABL", "2SG",
                 "POSS_2SG_CONSONANT_FINAL_CASE_ABL"),
                ("ev", "ABL", "3SG",
                 "POSS_3SG_CONSONANT_FINAL_CASE_ABL"),
            },
        )

    def test_possessive_case_composition_keeps_case_and_person_separate(self):
        analyses = analyse_identifier("evimə", self.bindings)
        self.assertEqual(
            {(a.case, a.possessive) for a in analyses},
            {("DAT", "1SG")},
        )

    def test_evin_candidates_share_binding_identity(self):
        analyses = analyse_identifier("evin", self.bindings)
        self.assertEqual({a.binding_id for a in analyses}, {"ev"})
        self.assertEqual({a.normalized_surface for a in analyses}, {"evin"})

    def test_related_surface_name_keeps_distinct_binding_identities(self):
        bindings = {
            "ev": Binding("ev", "Mətn", binding_id="decl:ev:001"),
            "evin": Binding("evin", "Mətn", binding_id="decl:evin:002"),
        }
        analyses = analyse_identifier("evin", bindings)
        self.assertEqual(
            {(a.binding_id, a.case, a.possessive) for a in analyses},
            {
                ("decl:ev:001", "GEN", "NONE"),
                ("decl:ev:001", "NOM", "2SG"),
                ("decl:evin:002", "NOM", "NONE"),
            },
        )
        selected = filter_candidates_by_binding(analyses, "decl:evin:002")
        self.assertEqual(
            [(a.binding_id, a.stem, a.case, a.possessive) for a in selected],
            [("decl:evin:002", "evin", "NOM", "NONE")],
        )

    def test_unknown_binding_id_does_not_fall_back_to_stem(self):
        analyses = analyse_identifier("evin", self.bindings)
        self.assertEqual(filter_candidates_by_binding(analyses, "missing:id"), [])

    def test_argument_reference_restricts_exact_binding_before_typecheck(self):
        bindings = {
            "ev": Binding("ev", "Mətn", binding_id="decl:ev:001"),
            "evin": Binding("evin", "Mətn", binding_id="decl:evin:002"),
        }
        signature = FunctionSignature(
            "goster",
            (FunctionParameter("value", "Mətn", "VALUE"),),
        )
        result = resolve_call(
            signature,
            (ArgumentReference("evin", binding_id="decl:evin:002"),),
            bindings,
        )
        self.assertEqual(
            [(name, analysis.binding_id, analysis.case, analysis.possessive)
             for name, analysis in result],
            [("value", "decl:evin:002", "NOM", "NONE")],
        )

    def test_semantic_constraints_select_genitive_candidate(self):
        signature = FunctionSignature(
            "sahibini_tap",
            (FunctionParameter("owner", "Mətn", "GENITIVE",
                               case="GEN", possessive="NONE"),),
        )
        result = resolve_call(
            signature,
            (ArgumentReference("evin", binding_id="ev"),),
            self.bindings,
        )
        self.assertEqual(
            [(name, analysis.case, analysis.possessive) for name, analysis in result],
            [("owner", "GEN", "NONE")],
        )

    def test_unresolved_nominal_ambiguity_emits_stable_diagnostic(self):
        bindings = {
            "ev": Binding("ev", "Mətn", binding_id="decl:ev:001"),
            "evin": Binding("evin", "Mətn", binding_id="decl:evin:002"),
        }
        signature = FunctionSignature(
            "goster",
            (FunctionParameter("value", "Mətn", "VALUE"),),
        )
        with self.assertRaises(ResolutionError) as ctx:
            resolve_call(signature, ("evin",), bindings)
        self.assertEqual(ctx.exception.code, "AZMORPH_AMBIGUOUS")
        self.assertEqual(len(ctx.exception.details), 2)

    def test_reordered_arguments_resolve(self):
        result = resolve_call(self.move, ("arxivə", "qovluqdan"), self.bindings)
        self.assertEqual(
            [(name, a.stem, a.case) for name, a in result],
            [("destination", "arxiv", "DAT"), ("source", "qovluq", "ABL")],
        )

    def test_wrong_role_rejected(self):
        with self.assertRaises(ResolutionError) as ctx:
            resolve_call(self.move, ("qovluqda", "arxivdən"), self.bindings)
        self.assertEqual(ctx.exception.code, "AZMORPH_TYPE_MISMATCH")

    def test_unbound_identifier_rejected(self):
        with self.assertRaises(ResolutionError) as ctx:
            resolve_call(self.move, ("namelum", "arxivə"), self.bindings)
        self.assertEqual(ctx.exception.code, "UNRESOLVED_ARGUMENT")

    def test_type_mismatch_rejected(self):
        with self.assertRaises(ResolutionError) as ctx:
            resolve_call(self.move, ("saydan", "arxivə"), self.bindings)
        self.assertEqual(ctx.exception.code, "AZMORPH_TYPE_MISMATCH")

    def test_arity_mismatch(self):
        with self.assertRaises(ResolutionError) as ctx:
            resolve_call(self.move, ("qovluqdan",), self.bindings)
        self.assertEqual(ctx.exception.code, "ARITY_MISMATCH")

    def test_nfc_normalization(self):
        decomposed = unicodedata.normalize("NFD", "məkan")
        self.assertEqual(canonical_identifier(decomposed), canonical_identifier("məkan"))
        self.assertEqual(analyse_identifier(decomposed + "a", self.bindings)[0].case, "DAT")

    def test_casefold_is_still_prototype_policy(self):
        self.assertEqual(analyse_identifier("QOVLUQDAN", self.bindings)[0].stem, "qovluq")


    def test_plural_nominative_analysis_has_plural_number(self):
        analyses = analyse_identifier("evlər", self.bindings)
        self.assertIn(
            ("ev", "NOM", "NONE", "PL"),
            {(a.stem, a.case, a.possessive, a.number) for a in analyses},
        )

    def test_plural_case_analysis(self):
        analyses = analyse_identifier("evlərdə", self.bindings)
        self.assertIn(
            ("ev", "LOC", "NONE", "PL"),
            {(a.stem, a.case, a.possessive, a.number) for a in analyses},
        )

    def test_plural_first_person_possessive_case(self):
        analyses = analyse_identifier("evlərimdə", self.bindings)
        self.assertIn(
            ("LOC", "1SG", "PL"),
            {(a.case, a.possessive, a.number) for a in analyses},
        )

    def test_plural_second_and_third_person_locative_ambiguity(self):
        analyses = analyse_identifier("evlərində", self.bindings)
        self.assertEqual(
            {(a.case, a.possessive, a.number) for a in analyses},
            {("LOC", "2SG", "PL"), ("LOC", "3SG", "PL")},
        )

    def test_plural_second_and_third_person_dative_ambiguity(self):
        analyses = analyse_identifier("evlərinə", self.bindings)
        self.assertEqual(
            {(a.case, a.possessive, a.number) for a in analyses},
            {("DAT", "2SG", "PL"), ("DAT", "3SG", "PL")},
        )

    def test_plural_accusative_and_third_person_nominative_ambiguity(self):
        analyses = analyse_identifier("evləri", self.bindings)
        self.assertEqual(
            {(a.case, a.possessive, a.number) for a in analyses},
            {("ACC", "NONE", "PL"), ("NOM", "3SG", "PL")},
        )

    def test_plural_genitive_and_second_person_nominative_ambiguity(self):
        analyses = analyse_identifier("evlərin", self.bindings)
        self.assertEqual(
            {(a.case, a.possessive, a.number) for a in analyses},
            {("GEN", "NONE", "PL"), ("NOM", "2SG", "PL")},
        )

    def test_parameter_number_constraint_selects_singular(self):
        signature = FunctionSignature(
            "qebul_et",
            (FunctionParameter("value", "Mətn", "VALUE", number="SG"),),
        )
        result = resolve_call(signature, ("ev",), self.bindings)
        self.assertEqual([(name, analysis.number) for name, analysis in result],
                         [("value", "SG")])

    def test_parameter_number_constraint_selects_plural(self):
        signature = FunctionSignature(
            "qebul_et",
            (FunctionParameter("value", "Mətn", "VALUE", number="PL"),),
        )
        result = resolve_call(signature, ("evlər",), self.bindings)
        self.assertEqual([(name, analysis.number) for name, analysis in result],
                         [("value", "PL")])

    def test_singular_parameter_rejects_plural_argument(self):
        signature = FunctionSignature(
            "yalniz_tek",
            (FunctionParameter("value", "Mətn", "VALUE", number="SG"),),
        )
        with self.assertRaises(ResolutionError) as ctx:
            resolve_call(signature, ("evlər",), self.bindings)
        self.assertEqual(ctx.exception.code, "AZMORPH_TYPE_MISMATCH")

    def test_plural_parameter_rejects_singular_argument(self):
        signature = FunctionSignature(
            "yalniz_cem",
            (FunctionParameter("value", "Mətn", "VALUE", number="PL"),),
        )
        with self.assertRaises(ResolutionError) as ctx:
            resolve_call(signature, ("ev",), self.bindings)
        self.assertEqual(ctx.exception.code, "AZMORPH_TYPE_MISMATCH")

    def test_unconstrained_number_accepts_singular_and_plural(self):
        signature = FunctionSignature(
            "qebul_et",
            (FunctionParameter("value", "Mətn", "VALUE"),),
        )
        for surface, expected in (("ev", "SG"), ("evlər", "PL")):
            with self.subTest(surface=surface):
                result = resolve_call(signature, (surface,), self.bindings)
                self.assertEqual(result[0][1].number, expected)

    def test_parameter_number_must_be_supported_value(self):
        with self.assertRaises(ValueError):
            FunctionParameter("value", "Mətn", "VALUE", number="DUAL")

    def test_parameter_case_must_be_supported_value(self):
        with self.assertRaises(ValueError):
            FunctionParameter("value", "Mətn", "VALUE", case="INS")

    def test_parameter_possessive_must_be_supported_value(self):
        with self.assertRaises(ValueError):
            FunctionParameter("value", "Mətn", "VALUE", possessive="1PL")

    def test_parameter_accepts_supported_case_and_possessive_values(self):
        parameter = FunctionParameter(
            "owner", "Mətn", "GENITIVE", case="GEN", possessive="NONE"
        )
        self.assertEqual(parameter.case, "GEN")
        self.assertEqual(parameter.possessive, "NONE")

    def test_parameter_none_case_and_possessive_remain_unconstrained(self):
        parameter = FunctionParameter("value", "Mətn", "VALUE")
        self.assertIsNone(parameter.case)
        self.assertIsNone(parameter.possessive)

    def test_ambiguity_diagnostic_includes_number(self):
        bindings = {
            "ev": Binding("ev", "Mətn"),
            "evin": Binding("evin", "Mətn"),
        }
        signature = FunctionSignature(
            "goster",
            (FunctionParameter("value", "Mətn", "VALUE"),),
        )
        with self.assertRaises(ResolutionError) as ctx:
            resolve_call(signature, ("evin",), bindings)
        self.assertEqual(ctx.exception.code, "AZMORPH_AMBIGUOUS")
        reported = {
            item["number"]
            for detail in ctx.exception.details
            for item in detail["parameter_assignment"]
        }
        self.assertEqual(reported, {"SG"})

    def test_analysis_rejects_unsupported_number_at_construction(self):
        with self.assertRaises(ValueError):
            Analysis("ev", "ev", "NOM", self.bindings["ev"], "ev", number="DUAL")

    def test_analysis_rejects_unsupported_case_at_construction(self):
        with self.assertRaises(ValueError):
            Analysis("ev", "ev", "INS", self.bindings["ev"], "ev")

    def test_analysis_rejects_unsupported_possessive_at_construction(self):
        with self.assertRaises(ValueError):
            Analysis("ev", "ev", "NOM", self.bindings["ev"], "ev",
                     possessive="1PL")

    def test_analysis_exposes_structured_morph_features(self):
        analyses = analyse_identifier("evlərimdə", self.bindings)
        selected = next(
            analysis for analysis in analyses
            if analysis.case == "LOC" and analysis.possessive == "1SG"
        )
        self.assertEqual(
            selected.features,
            MorphFeatures(number="PL", case="LOC", possessive="1SG"),
        )

    def test_morph_features_default_to_unmarked_singular(self):
        self.assertEqual(
            MorphFeatures(),
            MorphFeatures(number="SG", case="NOM", possessive="NONE"),
        )

    def test_morph_features_accept_supported_values(self):
        features = MorphFeatures(number="PL", case="ABL", possessive="3SG")
        self.assertEqual((features.number, features.case, features.possessive),
                         ("PL", "ABL", "3SG"))

    def test_morph_features_reject_unsupported_number(self):
        with self.assertRaises(ValueError):
            MorphFeatures(number="DUAL")

    def test_morph_features_reject_unsupported_case(self):
        with self.assertRaises(ValueError):
            MorphFeatures(case="INS")

    def test_morph_features_reject_unsupported_possessive(self):
        with self.assertRaises(ValueError):
            MorphFeatures(possessive="1PL")

    def test_singular_analysis_retains_singular_number(self):
        analyses = analyse_identifier("evim", self.bindings)
        self.assertTrue(analyses)
        self.assertEqual({a.number for a in analyses}, {"SG"})



if __name__ == "__main__":
    unittest.main()
