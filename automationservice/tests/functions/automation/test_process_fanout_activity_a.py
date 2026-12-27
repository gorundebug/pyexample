"""Behaviour tests for ProcessFanoutActivityA."""

import asyncio
from unittest.mock import AsyncMock
from automation_service.internal.functions.automation.process_fanout_activity_a import (
    ProcessFanoutActivityA,
)


def test_emits_the_expected_job_result() -> None:
    out = AsyncMock()
    asyncio.run(ProcessFanoutActivityA().map(None, "job-1", out))
    out.out.assert_awaited_once_with("fanout:a:job-1")
