"""User-owned tests for LocalScheduleSource."""

import asyncio
from datetime import datetime, timezone

from automation_service.internal.functions.cron.local_schedule_source import LocalScheduleSource

from pyservicelib_gorundebug.runtime.schedule import ScheduleBackend, ScheduleTrigger


def test_local_schedule_converts_the_trigger_to_the_input_value(schedule_request) -> None:
    function = LocalScheduleSource()
    ctx, sc, collected = schedule_request

    now = datetime(2026, 8, 24, tzinfo=timezone.utc)
    trigger = ScheduleTrigger("trigger-1", "local-cleanup", now, now, ScheduleBackend.LOCAL)

    async def invoke():
        work, state = await function.begin_request(ctx, sc)
        await function.consume_message(work, sc, state, trigger)
        await function.end_request(work, sc, None, state)

    asyncio.run(invoke())

    assert collected == ["local:local-cleanup:trigger-1"]
