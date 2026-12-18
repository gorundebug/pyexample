"""Behaviour tests for CycleAnalyticsResultSink."""

import asyncio
from unittest.mock import AsyncMock
import pytest
from pyservicelib_gorundebug.runtime.context import Context
from analytics_service.models.analytics_event import AnalyticsEvent
from analytics_service.internal.functions.endpoint.cycle_analytics_result_sink import CycleAnalyticsResultSink


def test_validates_business_result_and_rejects_wrong_value() -> None:
    async def run() -> None:
        function = CycleAnalyticsResultSink()
        ctx = Context()
        stream, errors = AsyncMock(), AsyncMock()
        accepted = AnalyticsEvent("cycle", 3, "cycle")
        assert function.get_stream_id(ctx, accepted) == ""
        work, state = await function.begin_request(ctx, stream)
        assert work is ctx
        await function.consume_message(work, stream, state, accepted, errors)
        with pytest.raises(ValueError):
            await function.consume_message(work, stream, state, AnalyticsEvent("cycle", 2, "cycle"), errors)
        await function.end_request(work, stream, None, state)
    asyncio.run(run())
