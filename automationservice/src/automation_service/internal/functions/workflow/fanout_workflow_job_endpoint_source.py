"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.endpoint_types import TemporalEndpointConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import StreamContext


class FanoutWorkflowJobEndpointSource:
    """Start one automation job as a fan-out Temporal Workflow, which returns no result.
    Use the stream ID as the job identity and pass the job through unchanged.
    """

    async def begin_request(
        self, ctx: Context, sc: StreamContext[str, str, Exception]
    ) -> tuple[Context, None]:
        del sc
        return ctx, None

    async def consume_message(
        self, ctx: Context, sc: StreamContext[str, str, Exception], handler_state: None, value: str
    ) -> None:
        del ctx, handler_state
        await sc.collect(value)

    async def end_request(
        self,
        ctx: Context,
        sc: StreamContext[str, str, Exception],
        err: Exception | None,
        handler_state: None,
    ) -> None:
        del ctx, sc, err, handler_state


class FanoutWorkflowJobEndpointSourceDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_fanout_workflow_job_endpoint_source(
    ctx: Context,
    _config: TemporalEndpointConfig,
    environment: ServiceEnvironment,
    dependencies: FanoutWorkflowJobEndpointSourceDependencies | None,
) -> FanoutWorkflowJobEndpointSource:
    """Construct FanoutWorkflowJobEndpointSource for the configured service graph."""
    del ctx, environment
    return FanoutWorkflowJobEndpointSource()
