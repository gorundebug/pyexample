"""User-owned function implementation. The generator never overwrites this file."""

from analytics_service.models.analytics_event import AnalyticsEvent

from pyservicelib_gorundebug.runtime.config.endpoint_types import CustomEndpointConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, TypedSinkStream


class CycleAnalyticsResultSink:
    """Accept only the terminal event of the feedback cycle, with key cycle and value 3; return an
    error for any other event.
    """

    async def begin_request(
        self,
        ctx: Context,
        stream: TypedSinkStream[AnalyticsEvent, Exception],
    ) -> tuple[Context, None]:
        del stream
        return ctx, None

    async def consume_message(
        self,
        ctx: Context,
        stream: TypedSinkStream[AnalyticsEvent, Exception],
        handler_state: None,
        value: AnalyticsEvent,
        result_stream: Collect[Exception],
    ) -> None:
        del ctx, stream, handler_state, result_stream
        if value != AnalyticsEvent(key="cycle", value=3, kind="cycle"):
            raise ValueError(f"unexpected cycle analytics result: {value!r}")

    async def end_request(
        self,
        ctx: Context,
        stream: TypedSinkStream[AnalyticsEvent, Exception],
        err: Exception | None,
        handler_state: None,
    ) -> None:
        del ctx, stream, err, handler_state


class CycleAnalyticsResultSinkDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_cycle_analytics_result_sink(
    ctx: Context,
    _config: CustomEndpointConfig,
    environment: ServiceEnvironment,
    dependencies: CycleAnalyticsResultSinkDependencies | None,
) -> CycleAnalyticsResultSink:
    """Construct CycleAnalyticsResultSink asynchronously while the graph is initialized."""
    del ctx, environment
    return CycleAnalyticsResultSink()
