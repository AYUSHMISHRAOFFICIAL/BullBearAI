"""Financial ratio computation placeholder.

Responsibility: compute ratios from verified facts, retaining input fact IDs,
formula version, period semantics, and as-of date.

TODO: implement a ratio registry with unit and period guards.
"""

from __future__ import annotations


class RatioEngine:
    """Computes traceable financial ratios."""

    def compute(self, fact_set: object, as_of: str) -> list[object]:
        """Compute ratios supported by evidence available at ``as_of``."""
        del fact_set, as_of
        raise NotImplementedError("Ratio computation is planned and not implemented.")
