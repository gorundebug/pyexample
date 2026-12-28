"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.common import ServiceStream
from pyservicelib_gorundebug.runtime.config.endpoint_types import TemporalEndpointConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.context.request import stream_id_from_context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment


class SequentialActivityBEndpointSink:
    """Run sequential Activity B on the result of Activity A and return its result.
    Use the stream ID as the job identity and pass the job through unchanged.
    """

    async def begin_request(self, stream: ServiceStream) -> None:
        del stream

    def get_message_id(self, stream: ServiceStream, handler_state: None, value: str) -> str:
        del stream, handler_state, value
        return stream_id_from_context() or ""

    async def end_request(
        self, stream: ServiceStream, error: Exception | None, state: None
    ) -> None:
        del stream, error, state


class SequentialActivityBEndpointSinkDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_sequential_activity_b_endpoint_sink(
    ctx: Context,
    _config: TemporalEndpointConfig,
    environment: ServiceEnvironment,
    dependencies: SequentialActivityBEndpointSinkDependencies | None,
) -> SequentialActivityBEndpointSink:
    """Construct SequentialActivityBEndpointSink for the configured service graph."""
    del ctx, environment
    return SequentialActivityBEndpointSink()
