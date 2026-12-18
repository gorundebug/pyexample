"""Behaviour tests for HighValueAnalyticsSink."""

import asyncio
from unittest.mock import AsyncMock
import pytest
from pyservicelib_gorundebug.runtime.context import Context
from analytics_service.models.analytics_result import AnalyticsResult
from analytics_service.internal.functions.endpoint.high_value_analytics_sink import HighValueAnalyticsSink


def test_validates_business_result_and_rejects_wrong_value() -> None:
    async def run() -> None:
        function = HighValueAnalyticsSink()
        ctx = Context()
        stream, errors = AsyncMock(), AsyncMock()
        accepted = AnalyticsResult("high-value", 60, "multi")
        assert function.get_stream_id(ctx, accepted) == ""
        work, state = await function.begin_request(ctx, stream)
        assert work is ctx
        await function.consume_message(work, stream, state, accepted, errors)
        with pytest.raises(ValueError):
            await function.consume_message(work, stream, state, AnalyticsResult("high-value", 59, "multi"), errors)
        await function.end_request(work, stream, None, state)
    asyncio.run(run())
