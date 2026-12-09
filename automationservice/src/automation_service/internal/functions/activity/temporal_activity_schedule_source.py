"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.schedule import ScheduleTrigger
from pyservicelib_gorundebug.runtime.common import Collect
from pyservicelib_gorundebug.runtime import durable_call_heartbeat


class TemporalActivityScheduleSource:
    """Create an Activity job message identifying the durable scheduled firing."""

    async def on_trigger(
        self,
        trigger: ScheduleTrigger,
        out: Collect[str],
    ) -> None:
        durable_call_heartbeat(f"scheduled:{trigger.trigger_id}")
        await out.out(f"scheduled-activity:{trigger.schedule_id}:{trigger.trigger_id}")


class TemporalActivityScheduleSourceDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_temporal_activity_schedule_source(
    ctx: Context,
    environment: ServiceEnvironment,
    dependencies: TemporalActivityScheduleSourceDependencies | None,
) -> TemporalActivityScheduleSource:
    """Construct TemporalActivityScheduleSource for the configured service graph."""
    del ctx, environment
    return TemporalActivityScheduleSource()
