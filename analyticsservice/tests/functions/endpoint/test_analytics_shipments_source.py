"""Behaviour tests for AnalyticsShipmentsSource."""

import asyncio
from unittest.mock import AsyncMock
from unittest.mock import Mock
from pyservicelib_gorundebug.runtime.context import Context
from analytics_service.models.analytics_event import AnalyticsEvent
from analytics_service.internal.functions.endpoint.analytics_shipments_source import (
    AnalyticsShipmentsSource,
)


def test_source_produces_expected_values_and_finishes_after_delivery() -> None:
    async def run() -> None:
        function = AnalyticsShipmentsSource()
        ctx = Context()
        consumer = AsyncMock()
        await function.start(ctx, consumer)
        assert [call.args[0] for call in consumer.consume.await_args_list] == [
            AnalyticsEvent("high-value", 30, "shipment"),
            AnalyticsEvent("standard", 3, "shipment"),
        ]
        await function.stop(ctx)
        result = Mock()
        sc = AsyncMock()

        async def collect(value):
            result.done.assert_not_called()
            assert value is event

        sc.collect.side_effect = collect
        event = AnalyticsEvent("sample", 42, "event")
        work, state = await function.begin_request(ctx, sc)
        assert work is ctx and state is None
        await function.consume_message(work, sc, state, event, result)
        sc.collect.assert_awaited_once_with(event)
        result.done.assert_called_once_with()
        await function.end_request(work, sc, None, state)

    asyncio.run(run())
