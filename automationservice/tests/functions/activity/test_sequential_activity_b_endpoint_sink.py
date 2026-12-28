"""Behaviour tests for SequentialActivityBEndpointSink."""

import asyncio

from automation_service.internal.functions.activity.sequential_activity_b_endpoint_sink import (
    SequentialActivityBEndpointSink,
)

from pyservicelib_gorundebug.runtime.context import request_stream_id


def test_stream_id_is_the_job_identity() -> None:
    async def run() -> None:
        function = SequentialActivityBEndpointSink()
        await function.begin_request(None)
        assert function.get_message_id(None, None, "job-1") == ""
        token = request_stream_id.set("request-1")
        try:
            assert function.get_message_id(None, None, "job-1") == "request-1"
        finally:
            request_stream_id.reset(token)
        await function.end_request(None, None, None)

    asyncio.run(run())
