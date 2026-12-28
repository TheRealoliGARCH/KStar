import unittest

from kstar.institutions import (
    InstitutionalArchitecture,
    architecture_summary,
    cartesian_classification_cardinality,
)


class InstitutionalArchitectureTests(unittest.TestCase):
    def test_four_institution_counts(self):
        model = InstitutionalArchitecture(("Mint", "Bank", "Hospital", "Network"))
        self.assertEqual(model.cardinality, 4)
        self.assertEqual(model.directed_links, 12)
        self.assertEqual(model.unordered_pairs, 6)
        self.assertEqual(model.matrix_entries, 16)
        self.assertEqual(len(model.directed_edges()), 12)

    def test_two_institution_counts(self):
        model = InstitutionalArchitecture(("A", "B"))
        self.assertEqual(model.directed_links, 2)
        self.assertEqual(model.unordered_pairs, 1)

    def test_cartesian_classification(self):
        self.assertEqual(cartesian_classification_cardinality((2, 2)), 4)
        self.assertEqual(cartesian_classification_cardinality((2, 3, 4)), 24)

    def test_summary(self):
        result = architecture_summary(("Mint", "Bank", "Hospital"))
        self.assertEqual(result["directed_links_without_self_loops"], 6)
        self.assertEqual(result["interaction_matrix_entries"], 9)

    def test_reject_empty_or_duplicate_labels(self):
        with self.assertRaises(ValueError):
            InstitutionalArchitecture(())
        with self.assertRaises(ValueError):
            InstitutionalArchitecture(("Bank", "Bank"))

    def test_reject_invalid_attribute_sizes(self):
        with self.assertRaises(ValueError):
            cartesian_classification_cardinality((2, 0))


if __name__ == "__main__":
    unittest.main()
