"""Behaviour tests for MapOrderItemResultToOrderState."""

import asyncio
from unittest.mock import AsyncMock
from model.models.order_item_result import OrderItemResult
from order_service.internal.functions.order.map_order_item_result_to_order_state import (
    MapOrderItemResultToOrderState,
)


def test_maps_success_and_shortage_to_their_order_states() -> None:
    async def run() -> None:
        function = MapOrderItemResultToOrderState()
        for reserved, expected in ((True, "CONFIRMED"), (False, "PARTIALLY_CONFIRMED")):
            value = OrderItemResult(
                "order-1", "item-1", "SKU", 2, 2 if reserved else 0, reserved, expected
            )
            out = AsyncMock()
            await function.map(None, value, out)
            out.out.assert_awaited_once()
            state = out.out.await_args.args[0]
            assert state.order_id == value.order_id and state.status == expected
            assert state.confirmed_items == [value]
            assert state.processed_at is not None

    asyncio.run(run())
