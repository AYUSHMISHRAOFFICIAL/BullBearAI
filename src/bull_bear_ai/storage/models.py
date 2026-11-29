"""Planned persistence models.

Intended tables: raw documents, raw facts and contexts, normalized facts,
provenance, validation/reconciliation outcomes, derived metrics, and agent runs.

Design rules:
- raw facts and normalized facts are stored separately;
- standalone and consolidated statements are distinct;
- revisions are appended, never overwritten;
- conflicts are first-class records.

TODO: define SQLAlchemy models after the fact schema is frozen.
"""
