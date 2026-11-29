"""Scenario simulation placeholder.

Responsibility: define what-if scenarios over verified historical facts without
changing source data.

TODO: implement scenario definitions, assumptions, and explicit result provenance.
"""

from __future__ import annotations


class ScenarioEngine:
    """Runs financial what-if scenarios."""

    def run(self, scenario: object, as_of: str) -> object:
        """Return scenario outcomes with stated assumptions."""
        del scenario, as_of
        raise NotImplementedError("Scenario simulation is planned and not implemented.")
