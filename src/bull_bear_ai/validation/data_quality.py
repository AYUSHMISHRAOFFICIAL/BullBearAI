"""Data-quality checks placeholder.

Responsibility: check normalized facts for missing required fields, invalid
units, impossible values, and incomplete provenance.

TODO: implement a rule registry with severities and structured issue records.
"""

from __future__ import annotations


class DataQualityChecker:
    """Runs data-quality rules over normalized facts."""

    def check(self, facts: object) -> list[object]:
        """Return detected issues; never mutate or remove facts."""
        del facts
        raise NotImplementedError("Data-quality checks are planned and not implemented.")
