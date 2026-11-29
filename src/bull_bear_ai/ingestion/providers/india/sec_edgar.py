"""Future SEC EDGAR adapter stub (US market expansion).

Responsibility: when implemented, discover and fetch public SEC filings using the
same provider contract, proving that the normalized schema is country-agnostic.

This is **not** an India data source and is disabled in configuration. It lives
here temporarily as a visible extension point; move it to ``providers/us/`` when
US support is built.

TODO: implement honest user-agent identification and official API access.
"""

from __future__ import annotations

from ..base import BaseProvider, FilingDescriptor


class SECEdgarProvider(BaseProvider):
    """Placeholder for the future SEC EDGAR provider. Not implemented."""

    source_name = "sec_edgar_future"

    def discover(self, symbol: str) -> list[FilingDescriptor]:
        """List SEC filings for a verified US issuer.

        TODO: implement after the US provider package is introduced.
        """
        del symbol
        raise NotImplementedError("SEC EDGAR support is planned and not implemented.")

    def fetch(self, filing: FilingDescriptor) -> bytes:
        """Fetch one SEC filing as raw bytes.

        TODO: implement official access with a truthful user agent.
        """
        del filing
        raise NotImplementedError("SEC EDGAR support is planned and not implemented.")
