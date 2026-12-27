"""Behaviour tests for AdvanceCycleAnalytics."""

import asyncio
from unittest.mock import AsyncMock
from analytics_service.models.analytics_event import AnalyticsEvent
from analytics_service.internal.functions.cycleanalytics.advance_cycle_analytics import (
    AdvanceCycleAnalytics,
)


def test_increments_without_mutating_input() -> None:
    value = AnalyticsEvent("cycle", 1, "cycle")
    out = AsyncMock()
    asyncio.run(AdvanceCycleAnalytics().map(None, value, out))
    out.out.assert_awaited_once_with(AnalyticsEvent("cycle", 2, "cycle"))
    assert value.value == 1
