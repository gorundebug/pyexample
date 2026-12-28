"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.stream_types import MapStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, Stream


class ObserveFanoutActivityC:
    """Pass the result of the Activity C fan-out branch through unchanged."""

    async def map(
        self,
        stream: Stream,
        value: str,
        out: Collect[str],
    ) -> None:
        del stream
        await out.out(value)


class ObserveFanoutActivityCDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_observe_fanout_activity_c(
    ctx: Context,
    _config: MapStreamConfig,
    environment: ServiceEnvironment,
    dependencies: ObserveFanoutActivityCDependencies | None,
) -> ObserveFanoutActivityC:
    """Construct ObserveFanoutActivityC for the configured service graph."""
    del ctx, environment
    return ObserveFanoutActivityC()
