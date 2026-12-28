"""Behaviour tests for CountOrderProcessed."""

import asyncio
from unittest.mock import AsyncMock, Mock, call
from datetime import datetime, timezone
from model.models.order_processed import OrderProcessed
from analytics_service.internal.functions.analytics.count_order_processed import CountOrderProcessed


def test_counts_confirmed_and_failed_orders_and_forwards_original_values() -> None:
    async def run() -> None:
        orders_total = Mock()
        function = CountOrderProcessed(orders_total)
        out, errors = AsyncMock(), AsyncMock()
        now = datetime(2026, 8, 24, tzinfo=timezone.utc)
        values = [
            OrderProcessed("a", "CONFIRMED", now, 1, 1, event_id="a-1"),
            OrderProcessed("a", "FAILED", now, 1, 0, event_id="a-2"),
            OrderProcessed("c", "CONFIRMED", now, 1, 1, event_id="c-1"),
        ]
        values.append(values[0])
        for value in values:
            await function.process(None, value, out, errors)
        assert [sent.args[0] for sent in out.out.await_args_list] == values
        assert all(sent.args[0] is value for sent, value in zip(out.out.await_args_list, values))
        # The redelivered first event is forwarded but not counted again.
        assert orders_total.with_.call_args_list == [
            call({"result": "successful"}),
            call({"result": "unsuccessful"}),
            call({"result": "successful"}),
        ]
        assert orders_total.with_.return_value.inc.call_count == 3
        errors.out.assert_not_awaited()

    asyncio.run(run())
