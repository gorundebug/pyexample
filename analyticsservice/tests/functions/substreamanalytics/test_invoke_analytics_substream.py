"""Behaviour tests for InvokeAnalyticsSubstream."""

import asyncio
import pytest
from unittest.mock import AsyncMock
from analytics_service.models.analytics_event import AnalyticsEvent
from analytics_service.models.analytics_result import AnalyticsResult
from analytics_service.internal.functions.substreamanalytics.invoke_analytics_substream import (
    InvokeAnalyticsSubstreamDependencies,
    make_invoke_analytics_substream,
)


def test_emits_substream_result_and_signals_completion() -> None:
    value = AnalyticsEvent("substream", 7, "input")
    result = AnalyticsResult("substream", 14, "substream")
    out = AsyncMock()

    class Substream:
        async def consume(self, actual, collector) -> None:
            assert actual is value
            assert await collector.out(result)

    async def run() -> None:
        with pytest.raises(ValueError):
            await make_invoke_analytics_substream(None, None, None, None)
        function = await make_invoke_analytics_substream(
            None, None, None, InvokeAnalyticsSubstreamDependencies(Substream())
        )
        await function.map(None, value, out)

    asyncio.run(run())
    out.out.assert_awaited_once_with(result)
