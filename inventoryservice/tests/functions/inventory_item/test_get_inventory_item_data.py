"""The business error branch carries data and must not consume stock."""

import asyncio
from typing import Any

import pytest
from inventory_service.internal.functions.inventory_item.get_inventory_item_data import (
    GetInventoryItemData,
)
from inventory_service.models.inventory_failure import InventoryFailure

from model.models.order_item import OrderItem
from model.models.order_item_result import OrderItemResult


class Collector:
    def __init__(self) -> None:
        self.values: list[Any] = []

    async def out(self, value: Any) -> None:
        self.values.append(value)


def test_reservation_and_shortage_preserve_data() -> None:
    async def run() -> None:
        function = GetInventoryItemData({"SKU-001": 2})
        success, failure = Collector(), Collector()
        item = OrderItem(
            order_id="order-1", item_id="item-1", sku="SKU-001", quantity=3, unit_price=12.5
        )
        await function.process(None, item, success, failure)
        assert success.values == []
        assert len(failure.values) == 1
        rejected = failure.values[0]
        assert isinstance(rejected, InventoryFailure)
        assert rejected.item is item
        assert rejected.available_qty == 2
        accepted = OrderItem(
            order_id="order-1", item_id="item-2", sku="SKU-001", quantity=2, unit_price=12.5
        )
        await function.process(None, accepted, success, failure)
        assert len(failure.values) == 1
        assert len(success.values) == 1
        assert success.values[0].reserved
        assert success.values[0].available_qty == 2
        assert success.values[0].unit_price == 12.5

    asyncio.run(run())


def _item(sku: str, quantity: int, item_id: str = "item-1") -> OrderItem:
    return OrderItem(
        order_id="order-1", item_id=item_id, sku=sku, quantity=quantity, unit_price=12.5
    )


def test_success_preserves_identity_and_reports_the_reserved_quantity() -> None:
    success, failure = Collector(), Collector()
    asyncio.run(GetInventoryItemData().process(None, _item("SKU-001", 3), success, failure))
    assert failure.values == []
    assert success.values == [
        OrderItemResult(
            order_id="order-1",
            item_id="item-1",
            sku="SKU-001",
            requested_qty=3,
            available_qty=3,
            reserved=True,
            status="CONFIRMED",
            unit_price=12.5,
        )
    ]


@pytest.mark.parametrize(
    ("sku", "stock"), [("SKU-001", 100), ("SKU-002", 50), ("SKU-003", 25), ("UNKNOWN", 0)]
)
def test_initial_stock(sku: str, stock: int) -> None:
    success, failure = Collector(), Collector()
    asyncio.run(GetInventoryItemData().process(None, _item(sku, stock + 1), success, failure))
    assert success.values == []
    assert [rejected.available_qty for rejected in failure.values] == [stock]


def test_concurrent_orders_do_not_overdraw_stock() -> None:
    async def run() -> None:
        function = GetInventoryItemData({"SKU-001": 25})
        success, failure = Collector(), Collector()
        await asyncio.gather(
            *(
                function.process(None, _item("SKU-001", 1, f"item-{index}"), success, failure)
                for index in range(40)
            )
        )
        assert len(success.values) == 25
        assert len(failure.values) == 15
        assert all(rejected.available_qty == 0 for rejected in failure.values)

    asyncio.run(run())
