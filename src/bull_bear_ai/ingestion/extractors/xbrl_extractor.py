"""XBRL-specific extraction placeholder.

Responsibility: resolve ``contextRef`` and ``unitRef`` for each fact, keep
segment/scenario dimensions, and separate standalone from consolidated facts.

TODO: implement taxonomy-aware extraction with issuer extension support.
"""

from __future__ import annotations


class XBRLExtractor:
    """Extracts XBRL facts with their contexts. Not implemented yet."""

    def extract(self, document: bytes) -> dict[str, object]:
        """Return raw XBRL facts and contexts without interpreting them.

        TODO: preserve QNames, scales, decimals, dimensions, and periods.
        """
        del document
        raise NotImplementedError("XBRL extraction is planned and not implemented.")
