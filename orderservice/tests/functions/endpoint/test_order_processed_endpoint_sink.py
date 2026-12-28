"""Behaviour tests for OrderProcessedEndpointSink."""

import asyncio
import json
from datetime import datetime, timezone
from unittest.mock import Mock
from model.models.order_processed import OrderProcessed
from order_service.internal.functions.endpoint.order_processed_endpoint_sink import (
    OrderProcessedEndpointSink,
)


def test_serializes_order_with_stable_kafka_key() -> None:
    async def run() -> None:
        function = OrderProcessedEndpointSink()
        now = datetime(2026, 8, 24, tzinfo=timezone.utc)
        value = OrderProcessed("order-1", "CONFIRMED", now, 2, 2, event_id="event-1")
        message = Mock()
        state = function.begin_request(None)
        await function.consume_message(None, state, value, message)
        assert message.key == b"order-1"
        assert json.loads(message.value) == dict(
            order_id="order-1",
            event_id="event-1",
            status="CONFIRMED",
            processed_at=now.isoformat(),
            total_items=2,
            confirmed_items=2,
            failure_reason="",
        )
        message.send.assert_called_once()
        on_delivery = message.send.call_args.args[0]
        failure = RuntimeError("broker unavailable")
        assert on_delivery(0, 1, failure) is failure
        assert on_delivery(0, 1, None) is None
        await function.end_request(None, None, state)

    asyncio.run(run())
