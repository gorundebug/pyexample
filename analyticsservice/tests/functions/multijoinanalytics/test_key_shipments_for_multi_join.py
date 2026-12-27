"""Behaviour tests for KeyShipmentsForMultiJoin."""

import asyncio
from unittest.mock import AsyncMock
from analytics_service.models.analytics_event import AnalyticsEvent
from pyservicelib_gorundebug.runtime.datastruct.key_value import KeyValue
from analytics_service.internal.functions.multijoinanalytics.key_shipments_for_multi_join import (
    KeyShipmentsForMultiJoin,
)


def test_projects_correlation_key_and_preserves_input() -> None:
    value = AnalyticsEvent("order-1", 12, "event")
    out = AsyncMock()
    asyncio.run(KeyShipmentsForMultiJoin().key_by(None, value, out))
    out.out.assert_awaited_once_with(KeyValue("order-1", value))
    assert out.out.await_args.args[0].value is value
