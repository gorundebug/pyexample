"""Behaviour tests for ProcessScheduledActivity."""

import asyncio
from unittest.mock import AsyncMock
from pyservicelib_gorundebug.runtime.durable_context import (
    DurableCallContext,
    run_durable_call_activity,
)
from automation_service.internal.functions.automation.process_scheduled_activity import (
    ProcessScheduledActivity,
)


def test_heartbeats_and_returns_processed_job() -> None:
    out = AsyncMock()
    heartbeats = []
    durable = DurableCallContext("job-1", heartbeat=heartbeats.append)
    asyncio.run(
        run_durable_call_activity(
            durable, lambda: ProcessScheduledActivity().map(None, "job-1", out)
        )
    )
    assert heartbeats == ["processing:job-1"]
    out.out.assert_awaited_once_with("activity:processed:job-1")
