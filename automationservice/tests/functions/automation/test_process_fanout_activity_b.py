"""Behaviour tests for ProcessFanoutActivityB."""

import asyncio
from unittest.mock import AsyncMock
from automation_service.internal.functions.automation.process_fanout_activity_b import (
    ProcessFanoutActivityB,
)


def test_emits_the_expected_job_result() -> None:
    out = AsyncMock()
    asyncio.run(ProcessFanoutActivityB().map(None, "job-1", out))
    out.out.assert_awaited_once_with("fanout:b:job-1")
