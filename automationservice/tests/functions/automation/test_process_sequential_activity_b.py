"""Behaviour tests for ProcessSequentialActivityB."""

import asyncio
from unittest.mock import AsyncMock
from automation_service.internal.functions.automation.process_sequential_activity_b import (
    ProcessSequentialActivityB,
)


def test_emits_the_expected_job_result() -> None:
    out = AsyncMock()
    asyncio.run(ProcessSequentialActivityB().map(None, "job-1", out))
    out.out.assert_awaited_once_with("sequential:b:job-1")
