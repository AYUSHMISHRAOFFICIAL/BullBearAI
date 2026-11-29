"""Financial contradiction detection placeholder.

Responsibility: identify inconsistencies between disclosures, such as
conflicting period semantics, unexplained revisions, or metrics that disagree
with their inputs.

TODO: implement explainable contradiction records linked to source facts.
"""

from __future__ import annotations


class ContradictionDetector:
    """Detects contradictions across verified disclosures."""

    def detect(self, facts: object, as_of: str) -> list[object]:
        """Return contradictions that were publicly knowable by ``as_of``."""
        del facts, as_of
        raise NotImplementedError("Contradiction detection is planned and not implemented.")
