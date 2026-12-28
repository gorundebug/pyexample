"""User-owned tests for TemporalActivityScheduleSource."""

import asyncio
from datetime import datetime, timezone

from automation_service.internal.functions.activity.temporal_activity_schedule_source import (
    TemporalActivityScheduleSource,
)

from pyservicelib_gorundebug.runtime.durable_context import (
    DurableCallContext,
    run_durable_call_activity,
)
from pyservicelib_gorundebug.runtime.schedule import ScheduleBackend, ScheduleTrigger


def test_temporal_activity_schedule_converts_trigger(schedule_request) -> None:
    function = TemporalActivityScheduleSource()
    ctx, sc, collected = schedule_request

    now = datetime(2026, 8, 25, tzinfo=timezone.utc)
    trigger = ScheduleTrigger("trigger-1", "activity-schedule", now, now, ScheduleBackend.TEMPORAL)

    async def invoke():
        work, state = await function.begin_request(ctx, sc)
        await function.consume_message(work, sc, state, trigger)
        await function.end_request(work, sc, None, state)

    heartbeats: list[object] = []
    durable = DurableCallContext("activity-1", heartbeat=heartbeats.append)
    asyncio.run(run_durable_call_activity(durable, invoke))
    assert heartbeats == ["scheduled:trigger-1"]
    assert collected == ["scheduled-activity:activity-schedule:trigger-1"]
