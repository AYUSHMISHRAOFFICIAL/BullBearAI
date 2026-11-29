"""Anomaly detection placeholder.

Responsibility: flag unusual values or changes for review, including sign
flips, implausible growth, and mismatches between related disclosures.

TODO: implement explainable rules; detections are flags, not automatic deletions.
"""

from __future__ import annotations


class AnomalyDetector:
    """Flags suspicious facts for human or agent review."""

    def detect(self, facts: object) -> list[object]:
        """Return anomalies with reasons and references to the involved facts."""
        del facts
        raise NotImplementedError("Anomaly detection is planned and not implemented.")
