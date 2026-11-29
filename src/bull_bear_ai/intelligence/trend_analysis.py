"""Historical trend analysis placeholder.

Responsibility: compare like-for-like facts over time, respecting statement
type, units, dimensions, and period classification.

TODO: implement point-in-time comparisons and explicit treatment of restatements.
"""

from __future__ import annotations


class TrendAnalyzer:
    """Analyzes trends over verified historical facts."""

    def analyze(self, facts: object, as_of: str) -> list[object]:
        """Return trend observations with as-of discipline."""
        del facts, as_of
        raise NotImplementedError("Trend analysis is planned and not implemented.")
