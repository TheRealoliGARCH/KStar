import unittest

from kstar.wonder import Wonder, WonderRegistry, WonderRelation, registry_from


class WonderIdentityTests(unittest.TestCase):
    def test_distinct_wonders_may_share_a_name(self):
        first = Wonder("wonder-001", "A unique wonder", facets=(("origin", "A"),))
        second = Wonder("wonder-002", "A unique wonder", facets=(("medium", "B"),))
        registry = registry_from((first, second))

        self.assertEqual(registry.cardinality, 2)
        self.assertEqual(registry.get("wonder-001").facets, (("origin", "A"),))
        self.assertEqual(registry.get("wonder-002").facets, (("medium", "B"),))

    def test_duplicate_identity_is_rejected(self):
        first = Wonder("wonder-001", "First")
        second = Wonder("wonder-001", "Second")
        with self.assertRaises(ValueError):
            registry_from((first, second))

    def test_registry_is_immutable_when_adding_wonder(self):
        original = WonderRegistry()
        updated = original.add_wonder(Wonder("wonder-001", "One"))

        self.assertEqual(original.cardinality, 0)
        self.assertEqual(updated.cardinality, 1)

    def test_relations_are_directed(self):
        first = Wonder("wonder-001", "One")
        second = Wonder("wonder-002", "Two")
        registry = registry_from((first, second))
        registry = registry.add_relation(
            WonderRelation("wonder-001", "wonder-002", "inspires")
        )

        self.assertEqual(len(registry.relations_from("wonder-001")), 1)
        self.assertEqual(registry.relations_from("wonder-002"), ())

    def test_relation_requires_known_endpoints(self):
        registry = WonderRegistry()
        with self.assertRaises(ValueError):
            registry.add_relation(
                WonderRelation("missing-a", "missing-b", "related-to")
            )

    def test_lookup_uses_identity_not_name(self):
        registry = registry_from((
            Wonder("wonder-001", "Repeated label"),
            Wonder("wonder-002", "Repeated label"),
        ))
        self.assertEqual(registry.get("wonder-002").wonder_id, "wonder-002")
        with self.assertRaises(KeyError):
            registry.get("Repeated label")

    def test_invalid_identity_and_facet_are_rejected(self):
        with self.assertRaises(ValueError):
            Wonder(" ", "Name")
        with self.assertRaises(ValueError):
            Wonder("wonder-001", "Name", facets=(("", "value"),))


if __name__ == "__main__":
    unittest.main()
