"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.endpoint_types import TemporalEndpointConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.schedule import ScheduleTrigger
from pyservicelib_gorundebug.runtime.common import StreamContext
from pyservicelib_gorundebug.runtime import durable_call_heartbeat


class TemporalActivityScheduleSource:
    """Record a heartbeat with the value scheduled: followed by the trigger ID, then create a job
    message for the durable scheduled firing: scheduled-activity, the schedule ID and the
    trigger ID, joined by colons.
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
        durable_call_heartbeat(f"scheduled:{trigger.trigger_id}")
        await sc.collect(f"scheduled-activity:{trigger.schedule_id}:{trigger.trigger_id}")

    async def end_request(
        self,
        ctx: Context,
        sc: StreamContext[str, str, Exception],
        error: BaseException | None,
        state: None,
    ) -> None:
        pass


class TemporalActivityScheduleSourceDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_temporal_activity_schedule_source(
    ctx: Context,
    _config: TemporalEndpointConfig,
    environment: ServiceEnvironment,
    dependencies: TemporalActivityScheduleSourceDependencies | None,
) -> TemporalActivityScheduleSource:
    """Construct TemporalActivityScheduleSource for the configured service graph."""
    del ctx, environment
    return TemporalActivityScheduleSource()
