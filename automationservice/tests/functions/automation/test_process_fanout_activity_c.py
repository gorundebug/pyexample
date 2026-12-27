"""Behaviour tests for ProcessFanoutActivityC."""

import asyncio
from unittest.mock import AsyncMock
from automation_service.internal.functions.automation.process_fanout_activity_c import (
    ProcessFanoutActivityC,
)


def test_emits_the_expected_job_result() -> None:
    out = AsyncMock()
    asyncio.run(ProcessFanoutActivityC().map(None, "job-1", out))
    out.out.assert_awaited_once_with("fanout:c:job-1")
