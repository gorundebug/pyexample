"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.stream_types import MapStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, Stream


class ObserveActivityResult:
    """Preserve the result returned through the on-demand Activity endpoint."""

    async def map(
        self,
        stream: Stream,
        value: str,
        out: Collect[str],
    ) -> None:
        del stream
        await out.out(value)


class ObserveActivityResultDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_observe_activity_result(
    ctx: Context,
    _config: MapStreamConfig,
    environment: ServiceEnvironment,
    dependencies: ObserveActivityResultDependencies | None,
) -> ObserveActivityResult:
    """Construct ObserveActivityResult for the configured service graph."""
    del ctx, environment
    return ObserveActivityResult()
