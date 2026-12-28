"""User-owned tests for MapToOrderProcessed."""

import asyncio
from datetime import datetime, timezone
from typing import Any
from unittest.mock import AsyncMock

import pytest
from order_service.internal.functions.order.map_to_order_processed import MapToOrderProcessed
from order_service.models.order_state import OrderState

from model.models.order_item_result import OrderItemResult


def test_map_to_order_processed_converts_final_state() -> None:
    function = MapToOrderProcessed()
    collected: list[Any] = []

    class Collector:
        async def out(self, value: Any) -> None:
            collected.append(value)

    processed_at = datetime(2026, 8, 16, 12, 30, tzinfo=timezone.utc)
    value = OrderState(
        order_id="order-123",
        status="PARTIALLY_CONFIRMED",
        confirmed_items=[
            OrderItemResult("order-123", "item-1", "SKU-1", 1, 1, True, "CONFIRMED"),
            OrderItemResult("order-123", "item-2", "SKU-2", 1, 0, False, "OUT_OF_STOCK"),
        ],
        processed_at=processed_at,
    )

    asyncio.run(function.map(None, value, Collector()))  # type: ignore[arg-type]

    assert len(collected) == 1
    assert collected[0].order_id == "order-123"
    assert collected[0].event_id == "9:order-1235:items6:item-16:item-2"
    assert collected[0].status == "PARTIALLY_CONFIRMED"
    assert collected[0].processed_at == processed_at
    assert collected[0].total_items == 2
    assert collected[0].confirmed_items == 1
    assert collected[0].failure_reason == "PARTIALLY_CONFIRMED"


PROCESSED_AT = datetime(2026, 8, 16, 12, 30, tzinfo=timezone.utc)


def _event(value: OrderState) -> Any:
    out = AsyncMock()
    asyncio.run(MapToOrderProcessed().map(None, value, out))  # type: ignore[arg-type]
    out.out.assert_awaited_once()
    return out.out.await_args.args[0]


def test_confirmed_order_has_no_failure_reason_and_keeps_its_id_on_replay() -> None:
    items = [
        OrderItemResult("order-1", "item-2", "SKU-2", 1, 1, True, "CONFIRMED"),
        OrderItemResult("order-1", "item-1", "SKU-1", 1, 1, True, "CONFIRMED"),
    ]
    event = _event(OrderState("order-1", "CONFIRMED", items, processed_at=PROCESSED_AT))
    replay = _event(OrderState("order-1", "CONFIRMED", items[::-1], processed_at=PROCESSED_AT))
    assert event.event_id == replay.event_id == "7:order-15:items6:item-16:item-2"
    assert (event.total_items, event.confirmed_items, event.failure_reason) == (2, 2, "")


def test_timeout_is_a_different_result_of_the_same_order() -> None:
    event = _event(OrderState("order-1", "TIMED_OUT", processed_at=PROCESSED_AT))
    assert event.event_id == "7:order-17:timeout"
    assert event.processed_at == PROCESSED_AT
    assert (event.total_items, event.confirmed_items) == (0, 0)
    assert event.failure_reason == "TIMED_OUT"


def test_result_without_processing_time_is_rejected() -> None:
    out = AsyncMock()
    with pytest.raises(ValueError, match="order-1"):
        asyncio.run(
            MapToOrderProcessed().map(None, OrderState("order-1", "CONFIRMED"), out)  # type: ignore[arg-type]
        )
    out.out.assert_not_awaited()
