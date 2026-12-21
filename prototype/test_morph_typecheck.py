import unittest

from morph_typecheck import (
    Binding, FunctionParameter, FunctionSignature, ResolutionError,
    analyse_identifier, resolve_call,
)


class MorphTypecheckTests(unittest.TestCase):
    def setUp(self):
        self.bindings = {
            "qovluq": Binding("qovluq", "Mətn"),
            "arxiv": Binding("arxiv", "Mətn"),
            "məkan": Binding("məkan", "Mətn"),
            "say": Binding("say", "Tam"),
        }
        self.move = FunctionSignature(
            "köçür",
            (
                FunctionParameter("source", "Mətn", "SOURCE"),
                FunctionParameter("destination", "Mətn", "GOAL"),
            ),
        )

    def test_ablative_candidate(self):
        a = analyse_identifier("qovluqdan", self.bindings)
        self.assertEqual([(x.stem, x.case) for x in a], [("qovluq", "ABL")])

    def test_dative_candidate(self):
        a = analyse_identifier("arxivə", self.bindings)
        self.assertEqual([(x.stem, x.case) for x in a], [("arxiv", "DAT")])

    def test_reordered_arguments_resolve(self):
        result = resolve_call(self.move, ("arxivə", "qovluqdan"), self.bindings)
        self.assertEqual(
            [(name, a.stem, a.case) for name, a in result],
            [("destination", "arxiv", "DAT"), ("source", "qovluq", "ABL")],
        )

    def test_wrong_role_rejected(self):
        with self.assertRaises(ResolutionError) as ctx:
            resolve_call(self.move, ("qovluqda", "arxivdən"), self.bindings)
        self.assertEqual(ctx.exception.code, "NO_VALID_ASSIGNMENT")

    def test_unbound_identifier_rejected(self):
        with self.assertRaises(ResolutionError) as ctx:
            resolve_call(self.move, ("namelum", "arxivə"), self.bindings)
        self.assertEqual(ctx.exception.code, "UNRESOLVED_ARGUMENT")

    def test_type_mismatch_rejected(self):
        sig = FunctionSignature(
            "move_count",
            (
                FunctionParameter("source", "Mətn", "SOURCE"),
                FunctionParameter("destination", "Mətn", "GOAL"),
            ),
        )
        local = dict(self.bindings)
        local["say"] = Binding("say", "Tam")
        with self.assertRaises(ResolutionError) as ctx:
            resolve_call(sig, ("saydan", "arxivə"), local)
        self.assertEqual(ctx.exception.code, "NO_VALID_ASSIGNMENT")

    def test_arity_mismatch(self):
        with self.assertRaises(ResolutionError) as ctx:
            resolve_call(self.move, ("qovluqdan",), self.bindings)
        self.assertEqual(ctx.exception.code, "ARITY_MISMATCH")

    def test_case_sensitive_registry_is_not_assumed(self):
        # This prototype case-folds for candidate matching; production policy
        # must be decided separately and must not silently inherit this choice.
        a = analyse_identifier("QOVLUQDAN", self.bindings)
        self.assertEqual(a[0].stem, "qovluq")

    def test_all_case_classes_have_inventory(self):
        from morph_typecheck import SUFFIXES
        self.assertEqual(set(SUFFIXES), {"GEN", "ACC", "DAT", "LOC", "ABL"})


if __name__ == "__main__":
    unittest.main()
