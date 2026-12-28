"""Behaviour tests for FanoutActivityCEndpointSink."""

import asyncio

from automation_service.internal.functions.activity.fanout_activity_c_endpoint_sink import (
    FanoutActivityCEndpointSink,
)

from pyservicelib_gorundebug.runtime.context import request_stream_id


def test_stream_id_is_the_job_identity() -> None:
    async def run() -> None:
        function = FanoutActivityCEndpointSink()
        await function.begin_request(None)
        assert function.get_message_id(None, None, "job-1") == ""
        token = request_stream_id.set("request-1")
        try:
            assert function.get_message_id(None, None, "job-1") == "request-1"
        finally:
            request_stream_id.reset(token)
        await function.end_request(None, None, None)

    asyncio.run(run())
