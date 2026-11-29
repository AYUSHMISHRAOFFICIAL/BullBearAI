"""Evidence retrieval placeholder.

Responsibility: retrieve verified facts, provenance, and validation flags relevant
to a research question, constrained by an as-of date.

TODO: define the evidence package schema and retrieval ranking rules.
"""

from __future__ import annotations


class EvidenceRetriever:
    """Retrieves point-in-time evidence for agent consumption."""

    def retrieve(self, question: str, as_of: str) -> object:
        """Return an evidence package containing citable fact references."""
        del question, as_of
        raise NotImplementedError("Evidence retrieval is planned and not implemented.")
