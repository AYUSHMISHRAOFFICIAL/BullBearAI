"""Period classification placeholder.

Responsibility: classify facts as quarterly flows, cumulative flows,
balance-sheet stocks, ratios, or per-share metrics.

TODO: implement documented rules; ambiguous periods must stay ``unverified``.
"""

from __future__ import annotations


class PeriodClassifier:
    """Classifies the reporting-period semantics of a normalized fact."""

    def classify(self, fact: object) -> str:
        """Return a period/flow category for ``fact``.

        TODO: use filing labels and context dates; never infer from duration alone.
        """
        del fact
        raise NotImplementedError("Period classification is planned and not implemented.")
