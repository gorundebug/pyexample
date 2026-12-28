"""Behavior tests for the user-owned ProcessOrderSource handler."""

from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from typing import Any
from unittest.mock import Mock
from uuid import UUID

import pytest
from aiohttp import web
from order_service.internal.functions.endpoint.process_order_source import ProcessOrderSource
from order_service.models.order_state import OrderState

from pyservicelib_gorundebug.runtime.context.request import request_deadline

from model.models.order_item import OrderItem
from model.models.order_item_result import OrderItemResult


class Request:
    def __init__(self, body: object) -> None:
        self._body = body
        self.headers = {"X-Request-ID": "order-1", "X-Trace": "trace-1"}

    async def json(self) -> object:
        if isinstance(self._body, Exception):
            raise self._body
        return self._body


class Data:
    def __init__(self, body: object) -> None:
        self.request = Request(body)
        self.response: Any = None

    def set_response(self, response: Any) -> None:
        if self.response is None:
            self.response = response


class StreamContext:
    def __init__(self) -> None:
        self.values: list[Any] = []

    async def collect(self, value: Any) -> None:
        self.values.append(value)


class ResultContext:
    def __init__(self) -> None:
        self.callback: Any = None
        self.done_called = False

    def set_result_callback(self, message_id: str, callback: Any) -> None:
        assert message_id == "order-1"
        self.callback = callback

    def done(self) -> None:
        self.done_called = True


@pytest.mark.asyncio
async def test_process_order_source_aggregates_results_into_openapi_response() -> None:
    function = ProcessOrderSource(Mock())
    stream = StreamContext()
    data = Data(
        {
            "customer_id": "customer-1",
            "items": [
                {
                    "item_id": "item-1",
                    "sku": "SKU-001",
                    "quantity": 2,
                    "unit_price": 3.5,
                },
                {
                    "item_id": "item-2",
                    "sku": "UNKNOWN",
                    "quantity": 1,
                    "unit_price": 7.0,
                },
            ],
        }
    )
    result = ResultContext()
    _, state = await function.begin_request(stream, data)  # type: ignore[arg-type]

    await function.consume_message(  # type: ignore[arg-type]
        stream, state, data, result
    )

    assert len(stream.values) == 1
    order = stream.values[0]
    assert order.id == "order-1"
    assert order.total_amount == 14.0
    assert order.customer_id == "customer-1"
    assert order.trace_id == "trace-1"
    assert order.items == [
        OrderItem("order-1", "item-1", "SKU-001", 2, 3.5),
        OrderItem("order-1", "item-2", "UNKNOWN", 1, 7.0),
    ]
    assert result.callback is not None

    first_done = result.callback(
        stream,
        state,
        OrderState(
            order_id="order-1",
            status="CONFIRMED",
            confirmed_items=[
                OrderItemResult(
                    order_id="order-1",
                    item_id="item-1",
                    sku="SKU-001",
                    requested_qty=2,
                    available_qty=2,
                    reserved=True,
                    status="CONFIRMED",
                    unit_price=3.5,
                )
            ],
        ),
        data,
    )
    assert first_done is False
    assert result.done_called is False

    second_done = result.callback(
        stream,
        state,
        OrderState(
            order_id="order-1",
            status="PARTIALLY_CONFIRMED",
            confirmed_items=[
                OrderItemResult(
                    order_id="order-1",
                    item_id="item-2",
                    sku="UNKNOWN",
                    requested_qty=1,
                    available_qty=0,
                    reserved=False,
                    status="PROCESSING_ERROR",
                    unit_price=7.0,
                    error="private upstream host and credentials",
                )
            ],
        ),
        data,
    )

    assert second_done is True
    assert result.done_called is True
    payload = json.loads(data.response.text)
    assert payload == {
        "order_id": "order-1",
        "status": "PARTIALLY_CONFIRMED",
        "confirmed_items": [
            {
                "item_id": "item-1",
                "sku": "SKU-001",
                "available_qty": 2,
                "reserved": True,
                "status": "CONFIRMED",
            },
            {
                "item_id": "item-2",
                "sku": "UNKNOWN",
                "available_qty": 0,
                "reserved": False,
                "status": "PROCESSING_ERROR",
                "error": "Order item processing failed",
            },
        ],
        "total_amount": 14.0,
        "processed_at": payload["processed_at"],
    }

    await function.end_request(stream, None, state, data)  # type: ignore[arg-type]


@pytest.mark.asyncio
async def test_process_order_source_rejects_empty_items() -> None:
    function = ProcessOrderSource(Mock())
    stream = StreamContext()
    data = Data({"items": []})
    result = ResultContext()
    _, state = await function.begin_request(stream, data)  # type: ignore[arg-type]

    with pytest.raises(web.HTTPBadRequest) as error:
        await function.consume_message(  # type: ignore[arg-type]
            stream, state, data, result
        )
    assert error.value.text == "items must not be empty\n"

    await function.end_request(stream, None, state, data)  # type: ignore[arg-type]


@pytest.mark.asyncio
async def test_end_request_reports_unexpected_error_and_cancels_request() -> None:
    logger = Mock()
    function = ProcessOrderSource(logger)
    stream = StreamContext()
    data = Data({})
    _, state = await function.begin_request(stream, data)  # type: ignore[arg-type]
    failure = RuntimeError("unavailable")
    await function.end_request(stream, failure, state, data)  # type: ignore[arg-type]
    assert state.cancellation.is_set()
    assert data.response.status == 500
    assert json.loads(data.response.text) == {"error": "internal server error"}
    logger.error.assert_called_once()
    assert logger.error.call_args.args[1].error_val() is failure


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "body",
    [
        ValueError("invalid JSON"),
        [],
        {"items": ["item-1"]},
        {"items": [{"item_id": "item-1", "sku": "SKU-1", "quantity": 0}]},
        {"items": [{"item_id": "item-1", "sku": "SKU-1", "quantity": "many"}]},
        {"items": [{"item_id": "item-1", "sku": "SKU-1", "quantity": 1, "unit_price": "free"}]},
        {"items": [{"item_id": "", "sku": "SKU-1", "quantity": 1}]},
        {"items": [{"item_id": "item-1", "sku": "SKU-1", "quantity": 1}] * 2},
        {"items": [{"item_id": "item-1", "quantity": 1}]},
    ],
)
async def test_malformed_order_is_a_client_error(body: object) -> None:
    logger = Mock()
    function = ProcessOrderSource(logger)
    stream, data, result = StreamContext(), Data(body), ResultContext()
    _, state = await function.begin_request(stream, data)  # type: ignore[arg-type]
    with pytest.raises(web.HTTPBadRequest) as error:
        await function.consume_message(  # type: ignore[arg-type]
            stream, state, data, result
        )
    await function.end_request(stream, error.value, state, data)  # type: ignore[arg-type]
    assert stream.values == []
    logger.error.assert_not_called()


@pytest.mark.asyncio
@pytest.mark.parametrize("received", [0, 1])
async def test_timeout_returns_the_results_received_so_far(received: int) -> None:
    function = ProcessOrderSource(Mock())
    stream, result = StreamContext(), ResultContext()
    data = Data(
        {
            "items": [
                {"item_id": "item-1", "sku": "SKU-001", "quantity": 2, "unit_price": 3.5},
                {"item_id": "item-2", "sku": "SKU-002", "quantity": 1, "unit_price": 7.0},
            ]
        }
    )
    _, state = await function.begin_request(stream, data)  # type: ignore[arg-type]
    await function.consume_message(stream, state, data, result)  # type: ignore[arg-type]
    item = OrderItemResult("order-1", "item-1", "SKU-001", 2, 2, True, "CONFIRMED", 3.5)
    arrived = OrderState("order-1", "CONFIRMED", [item])
    if received:
        assert result.callback(stream, state, arrived, data) is False
    assert result.callback(stream, state, OrderState("order-1", "TIMED_OUT"), data) is True

    response = data.response
    payload = json.loads(response.text)
    assert payload["status"] == "TIMED_OUT"
    assert payload["total_amount"] == (7.0 if received else 14.0)
    items = payload.get("confirmed_items", [])
    assert [value["item_id"] for value in items] == ["item-1"][:received]

    # A result that arrives after the response does not change it.
    assert result.callback(stream, state, arrived, data) is True
    assert data.response is response
    await function.end_request(stream, None, state, data)  # type: ignore[arg-type]


@pytest.mark.asyncio
async def test_order_id_is_generated_and_the_deadline_is_five_seconds() -> None:
    function = ProcessOrderSource(Mock())
    stream, result = StreamContext(), Mock()
    data = Data({"items": [{"item_id": "item-1", "sku": "SKU-001", "quantity": 1}]})
    data.request.headers = {}
    before = datetime.now(timezone.utc)
    _, state = await function.begin_request(stream, data)  # type: ignore[arg-type]
    deadline = request_deadline.get()
    assert deadline is not None
    assert timedelta(seconds=5) <= deadline - before < timedelta(seconds=10)
    await function.consume_message(stream, state, data, result)  # type: ignore[arg-type]
    order = stream.values[0]
    assert UUID(order.id)
    assert order.items[0].order_id == order.id
    await function.end_request(stream, None, state, data)  # type: ignore[arg-type]
