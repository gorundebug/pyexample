"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.stream_types import MapStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, Stream
from pyservicelib_gorundebug.runtime import durable_call_heartbeat


class ProcessScheduledActivity:
    """Record Activity progress with DurableCallHeartbeat, using the value processing: followed by
    the job. Return the job prefixed with activity:processed:
    """

    async def map(
        self,
        stream: Stream,
        value: str,
        out: Collect[str],
    ) -> None:
        del stream
        durable_call_heartbeat(f"processing:{value}")
        await out.out(f"activity:processed:{value}")


class ProcessScheduledActivityDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_process_scheduled_activity(
    ctx: Context,
    _config: MapStreamConfig,
    environment: ServiceEnvironment,
    dependencies: ProcessScheduledActivityDependencies | None,
) -> ProcessScheduledActivity:
    """Construct ProcessScheduledActivity for the configured service graph."""
    del ctx, environment
    return ProcessScheduledActivity()
