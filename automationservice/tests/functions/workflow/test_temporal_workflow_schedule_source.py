"""User-owned tests for TemporalWorkflowScheduleSource."""

import asyncio
from datetime import datetime, timezone

from automation_service.internal.functions.workflow.temporal_workflow_schedule_source import (
    TemporalWorkflowScheduleSource,
)

from pyservicelib_gorundebug.runtime.schedule import ScheduleBackend, ScheduleTrigger


def test_temporal_workflow_schedule_converts_trigger(schedule_request) -> None:
    function = TemporalWorkflowScheduleSource()
    ctx, sc, collected = schedule_request

    now = datetime(2026, 8, 25, tzinfo=timezone.utc)
    trigger = ScheduleTrigger("trigger-2", "workflow-schedule", now, now, ScheduleBackend.TEMPORAL)

    async def invoke():
        work, state = await function.begin_request(ctx, sc)
        await function.consume_message(work, sc, state, trigger)
        await function.end_request(work, sc, None, state)

    asyncio.run(invoke())
    assert collected == ["scheduled-workflow:workflow-schedule:trigger-2"]
