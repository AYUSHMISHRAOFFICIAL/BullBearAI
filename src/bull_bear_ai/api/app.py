"""FastAPI application factory placeholder.

Responsibility: assemble routers, middleware, configuration, and error handling.

TODO: create the FastAPI app lazily once route schemas are defined; keep the
module importable when optional web dependencies are unavailable.
"""

from __future__ import annotations


def create_app() -> object:
    """Build and return the FastAPI application.

    TODO: register routers from ``bull_bear_ai.api.routes`` and add health checks.
    """
    raise NotImplementedError("The FastAPI service is planned and not implemented.")
