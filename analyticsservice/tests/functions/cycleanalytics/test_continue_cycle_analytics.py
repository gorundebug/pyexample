"""Behaviour tests for ContinueCycleAnalytics."""

import asyncio
from analytics_service.models.analytics_event import AnalyticsEvent
from analytics_service.internal.functions.cycleanalytics.continue_cycle_analytics import (
    ContinueCycleAnalytics,
)


def test_cycle_boundary() -> None:
    function = ContinueCycleAnalytics()
    assert asyncio.run(function.filter(None, AnalyticsEvent("cycle", 2, "cycle"))) is True
    assert asyncio.run(function.filter(None, AnalyticsEvent("cycle", 3, "cycle"))) is False
