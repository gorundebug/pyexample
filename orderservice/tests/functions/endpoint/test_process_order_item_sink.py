"""User-owned tests for ProcessOrderItemSink."""

from unittest.mock import AsyncMock, Mock

import pytest
from inventory_service_api.generated.proto.inventoryserviceapi.processorderitem.processorderitem_pb2 import (
    ProcessOrderItemRequest,
    ProcessOrderItemResponse,
)
from model.models.order_item import OrderItem
from model.models.order_item_result import OrderItemResult
from order_service.internal.functions.endpoint.process_order_item_sink import ProcessOrderItemSink


@pytest.mark.asyncio
async def test_maps_inventory_request_and_preserves_identity_on_success() -> None:
    function = ProcessOrderItemSink(Mock())
    stream, sender = AsyncMock(), AsyncMock()
    state = await function.begin_request(stream)
    item = OrderItem("order-1", "item-1", "SKU-001", 3, 12.5)
    await function.consume_message(stream, state, item, sender, Mock())
    sender.send.assert_awaited_once_with(
        ProcessOrderItemRequest(
            order_id="order-1",
            item_id="item-1",
            sku="SKU-001",
            quantity=3,
        )
    )
    await function.handle_response(
        stream,
        state,
        ProcessOrderItemResponse(
            available_qty=3,
            reserved=True,
            status="CONFIRMED",
        ),
    )
    await function.end_request(stream, None, state)
    stream.collect.assert_awaited_once_with(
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
    )


@pytest.mark.asyncio
async def test_end_request_publishes_processing_error() -> None:
    class Stream:
        def __init__(self) -> None:
            self.values = []

        async def collect(self, value) -> None:
            self.values.append(value)

    logger = Mock()
    function = ProcessOrderItemSink(logger)
    stream = Stream()
    state = ProcessOrderItemSink.State(
        order_id="order-1",
        item_id="item-1",
        sku="SKU-001",
        requested_qty=3,
        unit_price=12.5,
    )

    failure = RuntimeError("inventory unavailable")
    await function.end_request(stream, failure, state)  # type: ignore[arg-type]

    assert len(stream.values) == 1
    result = stream.values[0]
    assert (result.order_id, result.item_id, result.sku) == ("order-1", "item-1", "SKU-001")
    assert result.requested_qty == 3
    assert result.unit_price == 12.5
    assert result.status == "PROCESSING_ERROR"
    assert result.error == "inventory unavailable"
    assert result.reserved is False
    assert result.available_qty == 0
    logger.error.assert_called_once()
    assert logger.error.call_args.args[1].error_val() is failure
