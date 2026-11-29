"""Financial fact normalization placeholder.

Responsibility: convert raw extracted facts into the universal fact schema while
retaining the original representation and provenance pointers.

TODO: define the canonical fact record and deterministic mapping rules.
"""

from __future__ import annotations


class FactNormalizer:
    """Normalizes raw facts without discarding original context."""

    def normalize(self, fact: object) -> object:
        """Return a normalized fact for a single raw fact.

        TODO: implement mapping, validation of required fields, and an
        ``unverified`` status when semantics cannot be established safely.
        """
        del fact
        raise NotImplementedError("Fact normalization is planned and not implemented.")
