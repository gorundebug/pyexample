"""Behaviour tests for MapToOrderState."""

import asyncio
from unittest.mock import AsyncMock
from order_service.models.order import Order
from order_service.models.order_state import OrderState
from order_service.internal.functions.order.map_to_order_state import MapToOrderState


def test_timeout_preserves_order_identity_and_total() -> None:
    out = AsyncMock()
    asyncio.run(MapToOrderState().map(None, Order("order-1", total_amount=24.0), out))
    out.out.assert_awaited_once_with(OrderState("order-1", "TIMED_OUT", total_amount=24.0))
