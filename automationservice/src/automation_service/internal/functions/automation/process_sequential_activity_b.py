"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.stream_types import MapStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, Stream


class ProcessSequentialActivityB:
    """Return the job prefixed with sequential:b: as the result of Activity B."""

    async def map(
        self,
        stream: Stream,
        value: str,
        out: Collect[str],
    ) -> None:
        del stream
        await out.out("sequential:b:" + value)


class ProcessSequentialActivityBDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_process_sequential_activity_b(
    ctx: Context,
    _config: MapStreamConfig,
    environment: ServiceEnvironment,
    dependencies: ProcessSequentialActivityBDependencies | None,
) -> ProcessSequentialActivityB:
    """Construct ProcessSequentialActivityB for the configured service graph."""
    del ctx, environment
    return ProcessSequentialActivityB()
