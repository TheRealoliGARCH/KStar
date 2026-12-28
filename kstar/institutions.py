"""Core utilities for explicit institutional-cardinality models.

The module computes combinatorial properties of a *specified* institutional
set. It deliberately does not infer a universally correct K*.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import permutations
from typing import Iterable, Sequence


@dataclass(frozen=True)
class InstitutionalArchitecture:
    """A labelled collection of distinct institution types."""

    institutions: tuple[str, ...]

    def __init__(self, institutions: Iterable[str]) -> None:
        labels = tuple(institutions)
        if not labels:
            raise ValueError("An architecture must contain at least one institution.")
        if any(not isinstance(x, str) or not x.strip() for x in labels):
            raise ValueError("Institution labels must be non-empty strings.")
        if len(set(labels)) != len(labels):
            raise ValueError("Institution labels must be unique.")
        object.__setattr__(self, "institutions", labels)

    @property
    def cardinality(self) -> int:
        """Number of institution types in this specified architecture."""
        return len(self.institutions)

    @property
    def directed_links(self) -> int:
        """Complete directed inter-institutional links, excluding self-loops."""
        n = self.cardinality
        return n * (n - 1)

    @property
    def unordered_pairs(self) -> int:
        """Number of unordered institution pairs."""
        n = self.cardinality
        return n * (n - 1) // 2

    @property
    def matrix_entries(self) -> int:
        """Entries in a square interaction matrix, including its diagonal."""
        n = self.cardinality
        return n * n

    def directed_edges(self) -> tuple[tuple[str, str], ...]:
        """Enumerate all directed edges without self-loops."""
        return tuple(permutations(self.institutions, 2))


FIVE_INSTITUTION_ARCHITECTURE = InstitutionalArchitecture(
    ("Mint", "Bank", "Hospital", "Network", "Wonder")
)


def cartesian_classification_cardinality(attribute_sizes: Sequence[int]) -> int:
    """Return the number of cells in a finite Cartesian classification.

    This is a classification count, not an institutional or equilibrium theorem.
    Boolean values are rejected even though bool is a subclass of int in Python.
    """
    if not attribute_sizes:
        raise ValueError("At least one attribute is required.")
    if any(type(size) is not int or size < 1 for size in attribute_sizes):
        raise ValueError("Every attribute size must be a positive integer.")
    result = 1
    for size in attribute_sizes:
        result *= size
    return result


def architecture_summary(labels: Iterable[str]) -> dict[str, int]:
    """Return transparent combinatorial statistics for an architecture."""
    architecture = InstitutionalArchitecture(labels)
    return {
        "institution_cardinality": architecture.cardinality,
        "directed_links_without_self_loops": architecture.directed_links,
        "unordered_pairs": architecture.unordered_pairs,
        "interaction_matrix_entries": architecture.matrix_entries,
    }
