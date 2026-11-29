"""Financial fact reconciliation placeholder.

Responsibility: compare facts only when entity, statement type, units,
dimensions, and period semantics match; record conflicts explicitly.

TODO: implement conflict records and explicit, auditable resolution rules.
"""

from __future__ import annotations


class Reconciler:
    """Reconciles competing facts without overwriting any of them."""

    def reconcile(self, facts: object) -> list[object]:
        """Return reconciliation outcomes and open conflicts."""
        del facts
        raise NotImplementedError("Reconciliation is planned and not implemented.")
