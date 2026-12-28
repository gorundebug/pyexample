"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.stream_types import MapStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, Stream


class ProcessFanoutActivityC:
    """Return the job prefixed with fanout:c: as the result of Activity C."""

    async def map(
        self,
        stream: Stream,
        value: str,
        out: Collect[str],
    ) -> None:
        del stream
        await out.out("fanout:c:" + value)


class ProcessFanoutActivityCDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_process_fanout_activity_c(
    ctx: Context,
    _config: MapStreamConfig,
    environment: ServiceEnvironment,
    dependencies: ProcessFanoutActivityCDependencies | None,
) -> ProcessFanoutActivityC:
    """Construct ProcessFanoutActivityC for the configured service graph."""
    del ctx, environment
    return ProcessFanoutActivityC()
