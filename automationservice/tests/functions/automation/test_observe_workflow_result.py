"""Behaviour tests for ObserveWorkflowResult."""

import asyncio
from unittest.mock import AsyncMock
from automation_service.internal.functions.automation.observe_workflow_result import (
    ObserveWorkflowResult,
)


def test_emits_the_expected_job_result() -> None:
    out = AsyncMock()
    asyncio.run(ObserveWorkflowResult().map(None, "job-1", out))
    out.out.assert_awaited_once_with("job-1")
