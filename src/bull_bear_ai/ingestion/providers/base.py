"""Source-provider contract.

Responsibility: describe the minimal operations a filing provider must support:
discover documents and fetch their raw bytes. Providers must never normalize or
judge the data they fetch.

TODO: add metadata for rate limits, source terms, and retrieval timestamps.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class FilingDescriptor:
    """Identity and source metadata for one filing (no financial data)."""

    source: str
    filing_id: str
    document_url: str | None = None
    filed_at: datetime | None = None


class BaseProvider(ABC):
    """Abstract base class for filing source providers."""

    source_name: str = "base"

    @abstractmethod
    def discover(self, symbol: str) -> list[FilingDescriptor]:
        """List filings available for a verified issuer symbol.

        TODO: implement source-specific discovery with pagination.
        """

    @abstractmethod
    def fetch(self, filing: FilingDescriptor) -> bytes:
        """Retrieve the raw document bytes for ``filing``.

        TODO: implement respectful downloading, retries, and checksum capture.
        """
