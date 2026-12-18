"""Behaviour tests for SubstreamAnalyticsResultSink."""

import asyncio
from unittest.mock import AsyncMock
import pytest
from pyservicelib_gorundebug.runtime.context import Context
from analytics_service.models.analytics_result import AnalyticsResult
from analytics_service.internal.functions.endpoint.substream_analytics_result_sink import SubstreamAnalyticsResultSink


def test_validates_business_result_and_rejects_wrong_value() -> None:
    async def run() -> None:
        function = SubstreamAnalyticsResultSink()
        ctx = Context()
        stream, errors = AsyncMock(), AsyncMock()
        accepted = AnalyticsResult("substream", 14, "substream")
        assert function.get_stream_id(ctx, accepted) == ""
        work, state = await function.begin_request(ctx, stream)
        assert work is ctx
        await function.consume_message(work, stream, state, accepted, errors)
        with pytest.raises(ValueError):
            await function.consume_message(work, stream, state, AnalyticsResult("substream", 13, "substream"), errors)
        await function.end_request(work, stream, None, state)
    asyncio.run(run())
