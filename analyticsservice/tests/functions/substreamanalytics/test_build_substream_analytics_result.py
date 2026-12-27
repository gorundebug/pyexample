"""Behaviour tests for BuildSubstreamAnalyticsResult."""

import asyncio
from unittest.mock import AsyncMock
from analytics_service.models.analytics_event import AnalyticsEvent
from analytics_service.models.analytics_result import AnalyticsResult
from analytics_service.internal.functions.substreamanalytics.build_substream_analytics_result import (
    BuildSubstreamAnalyticsResult,
)


def test_doubles_value_and_preserves_correlation_key() -> None:
    value = AnalyticsEvent("substream", 7, "input")
    out = AsyncMock()
    asyncio.run(BuildSubstreamAnalyticsResult().map(None, value, out))
    out.out.assert_awaited_once_with(AnalyticsResult("substream", 14, "substream"))
    assert value.value == 7
