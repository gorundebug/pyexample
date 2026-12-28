"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.endpoint_types import TemporalEndpointConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.schedule import ScheduleTrigger
from pyservicelib_gorundebug.runtime.common import StreamContext


class TemporalWorkflowScheduleSource:
    """Create a job message for the durable scheduled firing: scheduled-workflow, the schedule ID
    and the trigger ID, joined by colons.
    """

    async def begin_request(
        self, ctx: Context, sc: StreamContext[str, str, Exception]
    ) -> tuple[Context, None]:
        return ctx, None

    async def consume_message(
        self,
        ctx: Context,
        sc: StreamContext[str, str, Exception],
        state: None,
        trigger: ScheduleTrigger,
    ) -> None:
        await sc.collect(f"scheduled-workflow:{trigger.schedule_id}:{trigger.trigger_id}")

    async def end_request(
        self,
        ctx: Context,
        sc: StreamContext[str, str, Exception],
        error: BaseException | None,
        state: None,
    ) -> None:
        pass


class TemporalWorkflowScheduleSourceDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_temporal_workflow_schedule_source(
    ctx: Context,
    _config: TemporalEndpointConfig,
    environment: ServiceEnvironment,
    dependencies: TemporalWorkflowScheduleSourceDependencies | None,
) -> TemporalWorkflowScheduleSource:
    """Construct TemporalWorkflowScheduleSource for the configured service graph."""
    del ctx, environment
    return TemporalWorkflowScheduleSource()
