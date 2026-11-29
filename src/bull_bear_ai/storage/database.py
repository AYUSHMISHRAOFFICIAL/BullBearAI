"""Database bootstrap placeholder.

Responsibility: create PostgreSQL-compatible connections and session factories
from environment-provided settings.

TODO: implement engine creation, migrations, and connection-health checks.
"""

from __future__ import annotations


def init_database(database_url: str) -> object:
    """Initialize the database engine/session factory.

    TODO: use SQLAlchemy lazily; credentials must never be logged or committed.
    """
    del database_url
    raise NotImplementedError("Database setup is planned and not implemented.")
