"""Behaviour tests for ProcessOrderItemSource."""

import asyncio
from unittest.mock import AsyncMock
from unittest.mock import Mock

import pytest

from inventory_service_api.generated.proto.inventoryserviceapi.processorderitem.processorderitem_pb2 import (
    ProcessOrderItemRequest,
    ProcessOrderItemResponse,
)
from model.models.order_item import OrderItem
from model.models.order_item_result import OrderItemResult
from inventory_service.internal.functions.endpoint.process_order_item_source import (
    ProcessOrderItemSource,
)


def test_maps_request_and_sends_correlated_reservation_result() -> None:
    async def run() -> None:
        function = ProcessOrderItemSource()
        sc, result, sender = AsyncMock(), Mock(), AsyncMock()
        request = ProcessOrderItemRequest(
            order_id="order-1", item_id="item-1", sku="SKU-1", quantity=2
        )
        state = await function.begin_request(sc)
        await function.consume_message(sc, state, request, result, sender)
        sc.collect.assert_awaited_once_with(OrderItem("order-1", "item-1", "SKU-1", 2))
        sender.send.assert_not_awaited()
        key, callback = result.set_result_callback.call_args.args
        value = OrderItemResult("order-1", "item-1", "SKU-1", 2, 3, True, "CONFIRMED")
        assert key == function.get_message_id(sc, state, value) == "item-1"
        assert await callback(sc, state, value, sender)
        sender.send.assert_awaited_once_with(
            ProcessOrderItemResponse(available_qty=3, reserved=True, status="CONFIRMED")
        )
        function.eof(sc, state)
        await function.end_request(sc, None, state)
        with pytest.raises(RuntimeError, match="request failed"):
            await function.end_request(sc, RuntimeError("request failed"), state)
        sender.send.assert_awaited_once()

    asyncio.run(run())
