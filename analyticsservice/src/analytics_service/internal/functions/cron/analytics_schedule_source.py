"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.endpoint_types import CronEndpointConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.schedule import ScheduleTrigger
from pyservicelib_gorundebug.runtime.common import StreamContext


class AnalyticsScheduleSource:
    """Create an analytics job message for the local scheduled firing: the word analytics, the
    schedule ID and the trigger ID, joined by colons.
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
        await sc.collect(f"analytics:{trigger.schedule_id}:{trigger.trigger_id}")

    async def end_request(
        self,
        ctx: Context,
        sc: StreamContext[str, str, Exception],
        error: BaseException | None,
        state: None,
    ) -> None:
        pass


class AnalyticsScheduleSourceDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_analytics_schedule_source(
    ctx: Context,
    _config: CronEndpointConfig,
    environment: ServiceEnvironment,
    dependencies: AnalyticsScheduleSourceDependencies | None,
) -> AnalyticsScheduleSource:
    """Construct AnalyticsScheduleSource for the configured service graph."""
    del ctx, environment
    return AnalyticsScheduleSource()
