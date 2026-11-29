"""Base agent contract.

Responsibility: define the common interface for Bull, Bear, and Judge agents.
Agents must cite evidence and respect an as-of date; none are implemented yet.

TODO: define evidence and claim/verdict data structures once the schema is fixed.
"""

from __future__ import annotations


class BaseAgent:
    """Common interface for research agents."""

    role: str = "base"
    name: str = "base-agent"

    def run(self, question: str, evidence: object, as_of: str) -> object:
        """Produce a role-specific response grounded in ``evidence``.

        TODO: implement prompt construction, citation validation, and logging.
        """
        del question, evidence, as_of
        raise NotImplementedError("Agent execution is planned and not implemented.")
