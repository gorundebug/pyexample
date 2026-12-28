"""Behaviour tests for MultiJoinAnalyticsEvents."""

import asyncio
from unittest.mock import AsyncMock, Mock
from analytics_service.models.analytics_event import AnalyticsEvent
from analytics_service.models.analytics_result import AnalyticsResult
from analytics_service.internal.functions.multijoinanalytics.multi_join_analytics_events import (
    MultiJoinAnalyticsEvents,
)


def test_waits_for_all_three_typed_sides_and_combines_values() -> None:
    async def run() -> None:
        function = MultiJoinAnalyticsEvents(Mock())
        out = AsyncMock()
        orders = [AnalyticsEvent("order-1", 10, "order")]
        payments = [AnalyticsEvent("order-1", 20, "payment")]
        shipments = [AnalyticsEvent("order-1", 30, "shipment")]
        assert not await function.multi_join(None, "order-1", [orders, payments], out, None)
        assert not await function.multi_join(
            None, "order-1", [orders, payments, ["invalid"]], out, None
        )
        out.out.assert_not_awaited()
        assert await function.multi_join(None, "order-1", [orders, payments, shipments], out, None)
        out.out.assert_awaited_once_with(AnalyticsResult("order-1", 60, "multi"))

    asyncio.run(run())


def test_storage_failure_is_logged_and_emits_nothing() -> None:
    async def run() -> None:
        logger, out = Mock(), AsyncMock()
        function = MultiJoinAnalyticsEvents(logger)
        failure = RuntimeError("join storage is unavailable")
        assert not await function.multi_join(None, "order-1", [], out, failure)
        out.out.assert_not_awaited()
        logger.error.assert_called_once()
        assert logger.error.call_args.args[1].error_val() is failure

    asyncio.run(run())
