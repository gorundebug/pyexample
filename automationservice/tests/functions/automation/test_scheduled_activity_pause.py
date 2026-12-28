"""Behaviour tests for ScheduledActivityPause."""

import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock
from pyservicelib_gorundebug.api.models.transformation_type import TransformationType
from pyservicelib_gorundebug.runtime.config.stream_types import DelayStreamConfig
from datetime import timedelta
from automation_service.internal.functions.automation.scheduled_activity_pause import (
    ScheduledActivityPause,
    make_scheduled_activity_pause,
)


def test_delay_uses_configured_duration_and_logs_failed_work() -> None:
    async def run() -> None:
        logger = Mock()
        function = ScheduledActivityPause(250, logger)
        assert await function.duration(None, "job-1") == timedelta(milliseconds=250)
        out = AsyncMock()
        failure = RuntimeError("failed")
        await function.delay_error(None, "job-1", failure, out)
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
        make_scheduled_activity_pause(None, DelayStreamConfig(config(250)), environment, None)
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
