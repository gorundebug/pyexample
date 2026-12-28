"""Behaviour tests for JoinOrderPaymentAnalytics."""

import asyncio
from unittest.mock import AsyncMock, Mock
from analytics_service.models.analytics_event import AnalyticsEvent
from analytics_service.models.analytics_result import AnalyticsResult
from analytics_service.internal.functions.joinanalytics.join_order_payment_analytics import (
    JoinOrderPaymentAnalytics,
)


def test_waits_for_both_sides_and_combines_values() -> None:
    async def run() -> None:
        function = JoinOrderPaymentAnalytics(Mock())
        out = AsyncMock()
        orders = [AnalyticsEvent("order-1", 10, "order")]
        payments = [AnalyticsEvent("order-1", 20, "payment")]
        assert not await function.join(None, "order-1", orders, [], out, None)
        assert not await function.join(None, "order-1", [], payments, out, None)
        out.out.assert_not_awaited()
        assert await function.join(None, "order-1", orders, payments, out, None)
        out.out.assert_awaited_once_with(AnalyticsResult("order-1", 30, "join"))

    asyncio.run(run())


def test_storage_failure_is_logged_and_emits_nothing() -> None:
    async def run() -> None:
        logger, out = Mock(), AsyncMock()
        function = JoinOrderPaymentAnalytics(logger)
        failure = RuntimeError("join storage is unavailable")
        assert not await function.join(None, "order-1", [], [], out, failure)
        out.out.assert_not_awaited()
        logger.error.assert_called_once()
        assert logger.error.call_args.args[1].error_val() is failure

    asyncio.run(run())
