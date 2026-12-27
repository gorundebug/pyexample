"""Behaviour tests for CompleteCycleAnalytics."""

import asyncio
from analytics_service.models.analytics_event import AnalyticsEvent
from analytics_service.internal.functions.cycleanalytics.complete_cycle_analytics import (
    CompleteCycleAnalytics,
)


def test_cycle_boundary() -> None:
    function = CompleteCycleAnalytics()
    assert asyncio.run(function.filter(None, AnalyticsEvent("cycle", 2, "cycle"))) is False
    assert asyncio.run(function.filter(None, AnalyticsEvent("cycle", 3, "cycle"))) is True
