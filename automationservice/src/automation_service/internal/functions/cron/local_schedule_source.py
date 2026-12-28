"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.endpoint_types import CronEndpointConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.schedule import ScheduleTrigger
from pyservicelib_gorundebug.runtime.common import StreamContext


class LocalScheduleSource:
    """Create a job message for the local scheduled firing: the word local, the schedule ID and the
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
        await sc.collect(f"local:{trigger.schedule_id}:{trigger.trigger_id}")

    async def end_request(
        self,
        ctx: Context,
        sc: StreamContext[str, str, Exception],
        error: BaseException | None,
        state: None,
    ) -> None:
        pass


class LocalScheduleSourceDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_local_schedule_source(
    ctx: Context,
    _config: CronEndpointConfig,
    environment: ServiceEnvironment,
    dependencies: LocalScheduleSourceDependencies | None,
) -> LocalScheduleSource:
    """Construct LocalScheduleSource for the configured service graph."""
    del ctx, environment
    return LocalScheduleSource()
