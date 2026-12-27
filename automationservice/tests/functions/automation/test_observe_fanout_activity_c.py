"""Behaviour tests for ObserveFanoutActivityC."""

import asyncio
from unittest.mock import AsyncMock
from automation_service.internal.functions.automation.observe_fanout_activity_c import (
    ObserveFanoutActivityC,
)


def test_emits_the_expected_job_result() -> None:
    out = AsyncMock()
    asyncio.run(ObserveFanoutActivityC().map(None, "job-1", out))
    out.out.assert_awaited_once_with("job-1")
