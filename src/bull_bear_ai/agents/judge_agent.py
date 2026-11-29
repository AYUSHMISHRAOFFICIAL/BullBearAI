"""Judge Agent placeholder.

Responsibility: evaluate bull and bear claims against the same evidence set and
produce an explainable conclusion with open questions.

TODO: implement citation verification and verdict reporting.
"""

from __future__ import annotations

from .base_agent import BaseAgent


class JudgeAgent(BaseAgent):
    """Evidence-based judging agent. Not implemented yet."""

    role = "judge"
    name = "judge-agent"
