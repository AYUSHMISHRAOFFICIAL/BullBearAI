"""Financial forecasting placeholder.

Responsibility: project financial variables with explicit uncertainty ranges and
point-in-time inputs.

TODO: implement models, validation windows, and avoidance of look-ahead bias.
"""

from __future__ import annotations


class ForecastingModel:
    """Produces financial forecasts from verified inputs."""

    def forecast(self, facts: object, horizon: int, as_of: str) -> object:
        """Return forecasts with uncertainty and cited inputs."""
        del facts, horizon, as_of
        raise NotImplementedError("Forecasting is planned and not implemented.")
