"""Behaviour tests for SoftDeadline."""

import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock
from pyservicelib_gorundebug.api.models.transformation_type import TransformationType
from pyservicelib_gorundebug.runtime.config.stream_types import DelayStreamConfig
from datetime import datetime, timedelta, timezone
from order_service.models.order import Order
from pyservicelib_gorundebug.runtime.context.request import request_deadline
from order_service.internal.functions.order.soft_deadline import (
    SoftDeadline,
    make_soft_deadline,
)


def test_no_deadline_uses_margin_and_expired_deadline_returns_zero() -> None:
    async def run() -> None:
        logger = Mock()
        function = SoftDeadline(250, logger)
        value = Order("order-1")
        token = request_deadline.set(None)
        try:
            assert await function.duration(None, value) == timedelta(milliseconds=250)
        finally:
            request_deadline.reset(token)
        token = request_deadline.set(datetime(2000, 1, 1, tzinfo=timezone.utc))
        try:
            assert await function.duration(None, value) == timedelta()
        finally:
            request_deadline.reset(token)
        out = AsyncMock()
        failure = RuntimeError("failed")
        await function.delay_error(None, value, failure, out)
        out.out.assert_not_awaited()
        logger.error.assert_called_once()
        assert logger.error.call_args.args[1].error_val() is failure

    asyncio.run(run())


def test_configuration_reload_changes_the_duration_only_after_verification() -> None:
    def config(duration: int | None, kind: TransformationType = TransformationType.Delay):
        return SimpleNamespace(id=7, name="delay", type=kind, duration=duration)

    def snapshot(*streams):
        return SimpleNamespace(get_stream_config_by_id={s.id: s for s in streams}.__getitem__)

    environment = Mock()
    function = asyncio.run(
        make_soft_deadline(None, DelayStreamConfig(config(250)), environment, None)
    )
    listener = environment.register_config_listener.call_args.args[0]

    assert listener.verify_config(snapshot(config(400))) is None
    assert function.duration_ms == 250
    listener.apply_config(snapshot(config(400)))
    assert function.duration_ms == 400

    for rejected in (
        snapshot(),
        snapshot(config(None)),
        snapshot(config(400, TransformationType.Map)),
    ):
        assert isinstance(listener.verify_config(rejected), Exception)
    assert function.duration_ms == 400


def test_configured_duration_is_left_before_the_request_deadline() -> None:
    async def run() -> timedelta:
        token = request_deadline.set(datetime.now(timezone.utc) + timedelta(seconds=60))
        try:
            return await SoftDeadline(10_000, Mock()).duration(None, Order("order-1"))
        finally:
            request_deadline.reset(token)

    assert timedelta(seconds=40) < asyncio.run(run()) <= timedelta(seconds=50)
