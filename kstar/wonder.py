"""Identity-preserving data structures for the Wonder institution.

The model records distinct wonders without imposing a universal feature schema,
score, ranking, or claim that a record captures a wonder's full meaning.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Wonder:
    """A uniquely identified wonder with optional, non-exhaustive observations.

    wonder_id defines record identity. Names are descriptive labels and are
    deliberately not required to be unique. Facets are optional observations;
    different wonders may have entirely different facet sets.
    """

    wonder_id: str
    name: str
    description: str = ""
    facets: tuple[tuple[str, str], ...] = ()
    provenance: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not isinstance(self.wonder_id, str) or not self.wonder_id.strip():
            raise ValueError("wonder_id must be a non-empty string.")
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("name must be a non-empty string.")
        if not isinstance(self.description, str):
            raise ValueError("description must be a string.")

        facets = tuple(self.facets)
        for facet in facets:
            if (
                not isinstance(facet, tuple)
                or len(facet) != 2
                or not isinstance(facet[0], str)
                or not facet[0].strip()
                or not isinstance(facet[1], str)
            ):
                raise ValueError("Each facet must be a (non-empty name, string value) pair.")

        provenance = tuple(self.provenance)
        if any(not isinstance(source, str) or not source.strip() for source in provenance):
            raise ValueError("Every provenance entry must be a non-empty string.")

        object.__setattr__(self, "facets", facets)
        object.__setattr__(self, "provenance", provenance)


@dataclass(frozen=True)
class WonderRelation:
    """A directed, typed relation between two identified wonders."""

    source_id: str
    target_id: str
    relation_type: str
    description: str = ""
    evidence: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        for field_name in ("source_id", "target_id", "relation_type"):
            value = getattr(self, field_name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field_name} must be a non-empty string.")
        if not isinstance(self.description, str):
            raise ValueError("description must be a string.")
        evidence = tuple(self.evidence)
        if any(not isinstance(item, str) or not item.strip() for item in evidence):
            raise ValueError("Every evidence entry must be a non-empty string.")
        object.__setattr__(self, "evidence", evidence)


@dataclass(frozen=True)
class WonderRegistry:
    """An immutable registry that preserves wonder identities.

    Multiple wonders may share a name or descriptive facets. Records are never
    merged by name or similarity. The registry's cardinality counts recorded
    wonder identities; it does not change the institutional cardinality K.
    """

    wonders: tuple[Wonder, ...] = ()
    relations: tuple[WonderRelation, ...] = ()

    def __post_init__(self) -> None:
        wonders = tuple(self.wonders)
        relations = tuple(self.relations)

        if any(not isinstance(wonder, Wonder) for wonder in wonders):
            raise TypeError("wonders must contain Wonder instances.")
        if any(not isinstance(relation, WonderRelation) for relation in relations):
            raise TypeError("relations must contain WonderRelation instances.")

        identifiers = [wonder.wonder_id for wonder in wonders]
        if len(set(identifiers)) != len(identifiers):
            raise ValueError("Wonder identifiers must be unique within a registry.")

        known_ids = set(identifiers)
        for relation in relations:
            if relation.source_id not in known_ids or relation.target_id not in known_ids:
                raise ValueError("Every relation endpoint must identify a registered wonder.")

        object.__setattr__(self, "wonders", wonders)
        object.__setattr__(self, "relations", relations)

    @property
    def cardinality(self) -> int:
        """Number of distinct wonder records, not number of institution types."""
        return len(self.wonders)

    def get(self, wonder_id: str) -> Wonder:
        """Retrieve a wonder by identity, never by a potentially ambiguous name."""
        for wonder in self.wonders:
            if wonder.wonder_id == wonder_id:
                return wonder
        raise KeyError(wonder_id)

    def add_wonder(self, wonder: Wonder) -> WonderRegistry:
        """Return a new registry with one additional identity."""
        if not isinstance(wonder, Wonder):
            raise TypeError("wonder must be a Wonder instance.")
        if any(existing.wonder_id == wonder.wonder_id for existing in self.wonders):
            raise ValueError(f"Wonder identifier already registered: {wonder.wonder_id}")
        return WonderRegistry(self.wonders + (wonder,), self.relations)

    def add_relation(self, relation: WonderRelation) -> WonderRegistry:
        """Return a new registry with a directed relation between known wonders."""
        if not isinstance(relation, WonderRelation):
            raise TypeError("relation must be a WonderRelation instance.")
        return WonderRegistry(self.wonders, self.relations + (relation,))

    def relations_from(self, wonder_id: str) -> tuple[WonderRelation, ...]:
        """Return outgoing relations without inventing reciprocal edges."""
        self.get(wonder_id)
        return tuple(
            relation for relation in self.relations if relation.source_id == wonder_id
        )


def registry_from(wonders: Iterable[Wonder]) -> WonderRegistry:
    """Construct a registry while enforcing unique wonder identities."""
    return WonderRegistry(tuple(wonders))
