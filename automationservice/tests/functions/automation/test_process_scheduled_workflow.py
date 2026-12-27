"""Behaviour tests for ProcessScheduledWorkflow."""

import asyncio
from unittest.mock import AsyncMock
from automation_service.internal.functions.automation.process_scheduled_workflow import (
    ProcessScheduledWorkflow,
)


def test_emits_the_expected_job_result() -> None:
    out = AsyncMock()
    asyncio.run(ProcessScheduledWorkflow().map(None, "job-1", out))
    out.out.assert_awaited_once_with("workflow:processed:job-1")
