"""Behaviour tests for MapToOrderState."""

import asyncio
from datetime import datetime, timedelta, timezone
from unittest.mock import AsyncMock
from order_service.models.order import Order
from order_service.models.order_state import OrderState
from order_service.internal.functions.order.map_to_order_state import MapToOrderState


def test_timeout_preserves_order_identity_and_total() -> None:
    out = AsyncMock()
    asyncio.run(MapToOrderState().map(None, Order("order-1", total_amount=24.0), out))
    out.out.assert_awaited_once()
    state = out.out.await_args.args[0]
    assert datetime.now(timezone.utc) - state.processed_at < timedelta(minutes=1)
    assert state == OrderState(
        "order-1", "TIMED_OUT", total_amount=24.0, processed_at=state.processed_at
    )
