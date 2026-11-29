"""Repository layer placeholder.

Responsibility: isolate database queries for filings, facts, provenance, and
research runs from the rest of the application.

TODO: implement typed repositories with point-in-time query helpers.
"""

from __future__ import annotations


class FactRepository:
    """Provides access to persisted raw and normalized facts."""

    def get_as_of(self, symbol: str, as_of: str) -> list[object]:
        """Return facts for ``symbol`` known by ``as_of``."""
        del symbol, as_of
        raise NotImplementedError("Fact persistence is planned and not implemented.")
