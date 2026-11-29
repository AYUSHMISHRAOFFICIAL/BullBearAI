"""Shared exception hierarchy for the application.

Keeping domain-specific exceptions separate makes it possible to fail visibly
for data-quality issues instead of silently dropping facts.
"""


class BullBearError(Exception):
    """Base exception for all Bull vs Bear AI errors."""


class ConfigurationError(BullBearError):
    """Raised when configuration is missing, invalid, or inconsistent."""


class IngestionError(BullBearError):
    """Raised when a source provider cannot discover or fetch a filing."""


class ExtractionError(BullBearError):
    """Raised when a document cannot be parsed without losing required context."""


class NormalizationError(BullBearError):
    """Raised when a raw fact cannot be normalized without guessing semantics."""


class ValidationError(BullBearError):
    """Raised when a fact or derived metric fails a data-quality rule."""


class DataConflictError(ValidationError):
    """Raised when conflicting facts require explicit reconciliation."""


class AnalysisError(BullBearError):
    """Raised when intelligence or agent analysis cannot be performed safely."""
