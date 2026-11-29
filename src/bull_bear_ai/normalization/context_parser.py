"""XBRL context parsing placeholder.

Responsibility: parse entity, period, segment/scenario dimensions, and typed
members from a raw context definition.

TODO: implement namespace-aware parsing and preserve untouched raw context XML.
"""

from __future__ import annotations


class ContextParser:
    """Parses XBRL contexts into context metadata."""

    def parse(self, raw_context: object) -> dict[str, object]:
        """Return parsed context attributes.

        TODO: distinguish instant from duration periods and keep all dimensions.
        """
        del raw_context
        raise NotImplementedError("Context parsing is planned and not implemented.")
