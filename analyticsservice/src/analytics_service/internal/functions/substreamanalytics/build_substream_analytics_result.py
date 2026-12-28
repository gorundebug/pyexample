"""User-owned function implementation. The generator never overwrites this file."""

from analytics_service.models.analytics_event import AnalyticsEvent
from analytics_service.models.analytics_result import AnalyticsResult

from pyservicelib_gorundebug.runtime.config.stream_types import MapStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, Stream


class BuildSubstreamAnalyticsResult:
    """Return a substream analytics result that keeps the event key and has twice the event value
    as its total.
    """

    async def map(
        self,
        stream: Stream,
        value: AnalyticsEvent,
        out: Collect[AnalyticsResult],
    ) -> None:
        del stream
        await out.out(
            AnalyticsResult(
                key=value.key,
                total=value.value * 2,
                kind="substream",
            )
        )


class BuildSubstreamAnalyticsResultDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_build_substream_analytics_result(
    ctx: Context,
    _config: MapStreamConfig,
    environment: ServiceEnvironment,
    dependencies: BuildSubstreamAnalyticsResultDependencies | None,
) -> BuildSubstreamAnalyticsResult:
    """Construct BuildSubstreamAnalyticsResult asynchronously while the graph is initialized."""
    del ctx, environment
    return BuildSubstreamAnalyticsResult()
