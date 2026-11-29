"""Ingestion pipeline placeholder.

Responsibility: coordinate discovery -> fetch -> extract -> normalize -> validate
-> persist, while keeping raw and normalized data separate.

TODO: implement idempotent runs, checkpointing, and full provenance capture.
"""

from __future__ import annotations


class IngestionPipeline:
    """Orchestrates the planned filing ingestion workflow."""

    def run(self, symbol: str, as_of: str | None = None) -> None:
        """Run ingestion for one verified issuer.

        TODO: wire providers, extractors, normalization, validation, and storage.
        ``as_of`` must restrict ingestion to filings available by that date.
        """
        del symbol, as_of
        raise NotImplementedError("The ingestion pipeline is planned and not implemented.")
