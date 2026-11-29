"""Agent orchestration placeholder.

Responsibility: run the evidence -> bull -> bear -> judge workflow with a fixed
as-of date and a reproducible run record.

TODO: implement deterministic execution order, logging, and failure handling.
"""

from __future__ import annotations


class Orchestrator:
    """Coordinates planned multi-agent research runs."""

    def run(self, question: str, as_of: str) -> object:
        """Run the full workflow and return an explainable report."""
        del question, as_of
        raise NotImplementedError("Agent orchestration is planned and not implemented.")
