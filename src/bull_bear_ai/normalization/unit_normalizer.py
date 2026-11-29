"""Unit normalization placeholder.

Responsibility: canonicalize units and scaling (e.g. INR, INR crore, shares,
percent, ratio) while preserving the original unit and scale for auditability.

TODO: implement explicit, recorded conversions only; refuse ambiguous cases.
"""

from __future__ import annotations


class UnitNormalizer:
    """Normalizes measurement units and scaling."""

    def normalize(self, value: object, raw_unit: str, scale: int | None = None) -> object:
        """Return a value expressed in a canonical unit.

        TODO: implement conversions with recorded factors and rounding policy.
        """
        del value, raw_unit, scale
        raise NotImplementedError("Unit normalization is planned and not implemented.")
