"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.stream_types import MapStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, Stream


class ProcessSequentialActivityA:
    """Return the job prefixed with sequential:a: as the result of Activity A."""

    async def map(
        self,
        stream: Stream,
        value: str,
        out: Collect[str],
    ) -> None:
        del stream
        await out.out("sequential:a:" + value)


class ProcessSequentialActivityADependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_process_sequential_activity_a(
    ctx: Context,
    _config: MapStreamConfig,
    environment: ServiceEnvironment,
    dependencies: ProcessSequentialActivityADependencies | None,
) -> ProcessSequentialActivityA:
    """Construct ProcessSequentialActivityA for the configured service graph."""
    del ctx, environment
    return ProcessSequentialActivityA()
