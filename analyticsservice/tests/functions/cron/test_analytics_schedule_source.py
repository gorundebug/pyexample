"""Mapping-only business test; SDK tests cover source runtime ownership."""

import asyncio
from datetime import datetime, timezone
from analytics_service.internal.functions.cron.analytics_schedule_source import (
    AnalyticsScheduleSource,
)
from pyservicelib_gorundebug.runtime.schedule import ScheduleBackend, ScheduleTrigger


def test_analytics_schedule_source_converts_trigger(schedule_request) -> None:
    function = AnalyticsScheduleSource()
    ctx, sc, collected = schedule_request
    now = datetime(2026, 8, 24, tzinfo=timezone.utc)
    trigger = ScheduleTrigger("trigger-1", "analytics", now, now, ScheduleBackend.LOCAL)

    async def invoke():
        work, state = await function.begin_request(ctx, sc)
        await function.consume_message(work, sc, state, trigger)
        await function.end_request(work, sc, None, state)

    asyncio.run(invoke())
    assert collected == ["analytics:analytics:trigger-1"]
