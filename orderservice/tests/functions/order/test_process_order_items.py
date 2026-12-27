"""Behaviour tests for ProcessOrderItems."""

import asyncio
from unittest.mock import AsyncMock
from order_service.models.order import Order
from model.models.order_item import OrderItem
from order_service.internal.functions.order.process_order_items import ProcessOrderItems


def test_emits_each_item_with_parent_order_id_without_mutation() -> None:
    items = [OrderItem("old", "item-1", "SKU-1", 2), OrderItem("old", "item-2", "SKU-2", 3)]
    out = AsyncMock()
    asyncio.run(ProcessOrderItems().flatmap(None, Order("order-1", items=items), out))
    assert [call.args[0] for call in out.out.await_args_list] == [
        OrderItem("order-1", "item-1", "SKU-1", 2),
        OrderItem("order-1", "item-2", "SKU-2", 3),
    ]
    assert [item.order_id for item in items] == ["old", "old"]
