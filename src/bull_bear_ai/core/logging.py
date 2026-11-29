"""Logging bootstrap placeholder.

Responsibility: configure application loggers from ``config/logging.yaml`` with
console and optional file handlers.

TODO: implement dictionary-based configuration and a shared logger factory.
"""

from __future__ import annotations


def configure_logging(config_path: str | None = None) -> None:
    """Configure structured application logging.

    TODO: load and apply logging.yaml; ensure log directories are created and
    secrets are never logged.
    """
    del config_path
    raise NotImplementedError("Logging configuration is planned and not yet implemented.")
