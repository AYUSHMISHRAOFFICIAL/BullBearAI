"""XML/XBRL document extraction placeholder.

Responsibility: parse filing documents into structured records while preserving
raw elements, context IDs, unit references, dimensions, and filing metadata.

TODO: implement namespace-aware parsing and explicit handling of malformed docs.
"""

from __future__ import annotations


class XMLExtractor:
    """Extracts raw facts from XML documents. Not implemented yet."""

    def extract(self, document: bytes) -> dict[str, object]:
        """Return structured raw facts keyed by stable local identifiers.

        TODO: preserve original fact elements and context definitions verbatim.
        """
        del document
        raise NotImplementedError("XML extraction is planned and not implemented.")
