"""Behaviour tests for SoftDeadline."""

import asyncio
from unittest.mock import AsyncMock
from datetime import datetime, timedelta, timezone
from order_service.models.order import Order
from pyservicelib_gorundebug.runtime.context.request import request_deadline
from order_service.internal.functions.order.soft_deadline import SoftDeadline


def test_no_deadline_uses_margin_and_expired_deadline_returns_zero() -> None:
    async def run() -> None:
        function = SoftDeadline(250)
        value = Order("order-1")
        token = request_deadline.set(None)
        try:
            assert await function.duration(None, value) == timedelta(milliseconds=250)
        finally:
            request_deadline.reset(token)
        token = request_deadline.set(datetime(2000, 1, 1, tzinfo=timezone.utc))
        try:
            assert await function.duration(None, value) == timedelta()
        finally:
            request_deadline.reset(token)
        out = AsyncMock()
        await function.delay_error(None, value, RuntimeError("failed"), out)
        out.out.assert_not_awaited()

    asyncio.run(run())
