"""Planned NSE integrated filing provider (XBRL/XML).

Responsibility: discover and fetch NSE integrated filings for verified issuers.
Original documents must be preserved byte-for-byte with source metadata.

TODO: implement discovery, download, rate limiting, and checksum recording.
"""

from __future__ import annotations

from ..base import BaseProvider, FilingDescriptor


class NSEIntegratedProvider(BaseProvider):
    """Provider for NSE integrated (XBRL) filings. Not implemented yet."""

    source_name = "nse_integrated"

    def discover(self, symbol: str) -> list[FilingDescriptor]:
        """List integrated filings for ``symbol``.

        TODO: query the official source and map results to FilingDescriptor.
        """
        del symbol
        raise NotImplementedError("NSE integrated discovery is planned and not implemented.")

    def fetch(self, filing: FilingDescriptor) -> bytes:
        """Fetch one integrated filing as raw bytes.

        TODO: download with retries and record retrieval metadata.
        """
        del filing
        raise NotImplementedError("NSE integrated fetching is planned and not implemented.")
