"""Provenance management placeholder.

Responsibility: bind every fact to its source filing, reporting date, filing
date, extraction method, raw element reference, and document checksum.

TODO: define immutable provenance records and revision/supersession links.
"""

from __future__ import annotations


class ProvenanceRecorder:
    """Records and retrieves fact provenance."""

    def record(self, fact: object, source_metadata: object) -> None:
        """Attach provenance to a fact without modifying its original values."""
        del fact, source_metadata
        raise NotImplementedError("Provenance recording is planned and not implemented.")
