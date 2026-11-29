"""Taxonomy mapping placeholder.

Responsibility: map provider-specific concepts (including issuer extensions)
onto the universal concept vocabulary only when a verified mapping exists.

TODO: design the mapping registry, version it, and record mapping provenance.
"""

from __future__ import annotations


class TaxonomyMapper:
    """Maps raw concept names to canonical concepts."""

    def map_concept(self, raw_concept: str) -> str | None:
        """Return a canonical concept name, or ``None`` when unverified.

        TODO: load a versioned mapping registry; never guess on similar names.
        """
        del raw_concept
        raise NotImplementedError("Taxonomy mapping is planned and not implemented.")
