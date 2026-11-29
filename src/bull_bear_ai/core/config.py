"""Configuration loading placeholder.

Responsibility: load YAML settings from ``config/``, overlay ``.env`` values,
and expose validated settings to the rest of the application.

TODO: define a settings schema, environment overrides, and caching.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

DEFAULT_CONFIG_PATH = Path("config/settings.yaml")


def load_settings(path: str | Path = DEFAULT_CONFIG_PATH) -> dict[str, Any]:
    """Load non-secret YAML settings from ``path``.

    TODO: implement YAML parsing, schema validation, and environment overlays.
    Secrets must come from the environment, never from versioned YAML files.
    """
    del path
    raise NotImplementedError("Settings loading is planned and not yet implemented.")
