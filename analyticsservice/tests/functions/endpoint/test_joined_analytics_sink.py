"""Behaviour tests for JoinedAnalyticsSink."""

import asyncio
from unittest.mock import AsyncMock
import pytest
from pyservicelib_gorundebug.runtime.context import Context
from analytics_service.models.analytics_result import AnalyticsResult
from analytics_service.internal.functions.endpoint.joined_analytics_sink import JoinedAnalyticsSink


def test_validates_business_result_and_rejects_wrong_value() -> None:
    async def run() -> None:
        function = JoinedAnalyticsSink()
        ctx = Context()
        stream, errors = AsyncMock(), AsyncMock()
        work, state = await function.begin_request(ctx, stream)
        assert work is ctx
        for accepted in (
            AnalyticsResult("high-value", 30, "join"),
            AnalyticsResult("standard", 3, "join"),
        ):
            await function.consume_message(work, stream, state, accepted, errors)
        for rejected in (
            AnalyticsResult("high-value", 31, "join"),
            AnalyticsResult("standard", 30, "join"),
            AnalyticsResult("other", 3, "join"),
            AnalyticsResult("standard", 3, "multi"),
        ):
            with pytest.raises(ValueError):
                await function.consume_message(work, stream, state, rejected, errors)
        await function.end_request(work, stream, None, state)

    asyncio.run(run())
