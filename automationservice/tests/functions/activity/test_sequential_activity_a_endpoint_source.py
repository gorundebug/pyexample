"""Behaviour tests for SequentialActivityAEndpointSource."""

import asyncio
from unittest.mock import AsyncMock
from pyservicelib_gorundebug.runtime.context import Context
from automation_service.internal.functions.activity.sequential_activity_a_endpoint_source import (
    SequentialActivityAEndpointSource,
)


def test_preserves_request_context_and_typed_payload() -> None:
    async def run() -> None:
        function = SequentialActivityAEndpointSource()
        ctx = Context()
        sc = AsyncMock()
        work, state = await function.begin_request(ctx, sc)
        assert work is ctx and state is None
        await function.consume_message(work, sc, state, "job-1")
        sc.collect.assert_awaited_once_with("job-1")
        await function.end_request(work, sc, None, state)

    asyncio.run(run())
