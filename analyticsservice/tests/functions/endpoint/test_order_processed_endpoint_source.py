"""Behaviour tests for OrderProcessedEndpointSource."""

import asyncio

import pytest
from unittest.mock import AsyncMock
import json
from datetime import datetime, timezone
from unittest.mock import Mock
from model.models.order_processed import OrderProcessed
from analytics_service.internal.functions.endpoint.order_processed_endpoint_source import (
    OrderProcessedEndpointSource,
)


def test_decodes_and_commits_only_after_pipeline_result() -> None:
    async def run() -> None:
        function = OrderProcessedEndpointSource()
        sc, message, result = AsyncMock(), Mock(), Mock()
        now = datetime(2026, 8, 24, tzinfo=timezone.utc)
        message.value = json.dumps(
            dict(
                order_id="order-1",
                event_id="event-1",
                status="CONFIRMED",
                processed_at=now.isoformat(),
                total_items=2,
                confirmed_items=2,
            )
        ).encode()
        state = await function.begin_request(sc)
        await function.consume_message(sc, state, message, result)
        value = OrderProcessed("order-1", "CONFIRMED", now, 2, 2, event_id="event-1")
        sc.collect.assert_awaited_once_with(value)
        message.mark_message.assert_not_called()
        result.done.assert_not_called()
        key, callback = result.set_result_callback.call_args.args
        assert key == function.get_message_id(sc, state, value) == "event-1"
        assert callback(sc, state, value)
        message.mark_message.assert_called_once_with("processed")
        result.done.assert_called_once_with()
        await function.end_request(sc, None, state)

    asyncio.run(run())


@pytest.mark.parametrize("payload", [b"not json", b"{}", None, b""])
def test_malformed_event_is_not_marked_processed(payload: bytes | None) -> None:
    sc, message, result = AsyncMock(), Mock(value=payload), Mock()
    with pytest.raises((ValueError, KeyError)):
        asyncio.run(OrderProcessedEndpointSource().consume_message(sc, None, message, result))
    sc.collect.assert_not_awaited()
    message.mark_message.assert_not_called()


def test_event_without_id_is_rejected() -> None:
    event = dict(
        order_id="order-1",
        event_id="",
        status="CONFIRMED",
        processed_at="2026-08-24T00:00:00+00:00",
        total_items=1,
        confirmed_items=1,
    )
    sc, message, result = AsyncMock(), Mock(value=json.dumps(event).encode()), Mock()
    with pytest.raises(ValueError, match="event ID is required"):
        asyncio.run(OrderProcessedEndpointSource().consume_message(sc, None, message, result))
    sc.collect.assert_not_awaited()
    message.mark_message.assert_not_called()


def test_transport_error_reaches_the_error_stream() -> None:
    sc, failure = AsyncMock(), RuntimeError("broker unavailable")
    asyncio.run(OrderProcessedEndpointSource().on_error(sc, failure))
    sc.error_collect.assert_awaited_once_with(failure)
