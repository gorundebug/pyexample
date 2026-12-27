"""Behaviour tests for ScheduledWorkflowPause."""

import asyncio
from unittest.mock import AsyncMock
from datetime import timedelta
from automation_service.internal.functions.automation.scheduled_workflow_pause import (
    ScheduledWorkflowPause,
)


def test_delay_uses_configured_duration_and_discards_failed_work() -> None:
    async def run() -> None:
        function = ScheduledWorkflowPause(250)
        assert await function.duration(None, "job-1") == timedelta(milliseconds=250)
        out = AsyncMock()
        await function.delay_error(None, "job-1", RuntimeError("failed"), out)
        out.out.assert_not_awaited()

    asyncio.run(run())
