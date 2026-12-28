"""Behaviour tests for ScheduledWorkflowPause."""

import asyncio
from unittest.mock import AsyncMock, Mock
from datetime import timedelta
from automation_service.internal.functions.automation.scheduled_workflow_pause import (
    ScheduledWorkflowPause,
)


def test_delay_uses_configured_duration_and_logs_failed_work() -> None:
    async def run() -> None:
        logger = Mock()
        function = ScheduledWorkflowPause(250, logger)
        assert await function.duration(None, "job-1") == timedelta(milliseconds=250)
        out = AsyncMock()
        failure = RuntimeError("failed")
        await function.delay_error(None, "job-1", failure, out)
        out.out.assert_not_awaited()
        logger.error.assert_called_once()
        assert logger.error.call_args.args[1].error_val() is failure

    asyncio.run(run())
