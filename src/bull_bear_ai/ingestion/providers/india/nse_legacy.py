"""Planned NSE legacy financial-results provider.

Responsibility: discover and fetch legacy (non-XBRL) financial-result disclosures.
These documents must retain their original table labels and filing metadata.

TODO: implement discovery, download, and source labeling for tabular results.
"""

from __future__ import annotations

from ..base import BaseProvider, FilingDescriptor


class NSELegacyProvider(BaseProvider):
    """Provider for NSE legacy financial results. Not implemented yet."""

    source_name = "nse_legacy"

    def discover(self, symbol: str) -> list[FilingDescriptor]:
        """List legacy result filings for ``symbol``.

        TODO: query the official source and map results to FilingDescriptor.
        """
        del symbol
        raise NotImplementedError("NSE legacy discovery is planned and not implemented.")

    def fetch(self, filing: FilingDescriptor) -> bytes:
        """Fetch one legacy filing as raw bytes.

        TODO: download with retries and preserve the original document.
        """
        del filing
        raise NotImplementedError("NSE legacy fetching is planned and not implemented.")
