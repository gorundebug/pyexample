"""User-owned function implementation. The generator never overwrites this file."""

from datetime import timedelta

from pyservicelib_gorundebug.runtime.config import ServiceAppConfig
from pyservicelib_gorundebug.runtime.config.stream_types import DelayStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment, ConfigListenerFunctions
from pyservicelib_gorundebug.api.models.transformation_type import TransformationType
from pyservicelib_gorundebug.runtime.common import Collect, Stream


class ScheduledActivityPause:
    """Apply the ordinary local Delay inside an Activity started by Temporal Schedule."""

    def __init__(self, duration_ms: int):
        self.duration_ms = duration_ms

    async def duration(self, stream: Stream, value: str) -> timedelta:
        del value
        duration_ms = self.duration_ms
        return timedelta(milliseconds=duration_ms)

    async def delay_error(
        self,
        stream: Stream,
        value: str,
        error: Exception,
        out: Collect[str],
    ) -> None:
        del stream, value, error, out


class ScheduledActivityPauseDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_scheduled_activity_pause(
    ctx: Context,
    _config: DelayStreamConfig,
    environment: ServiceEnvironment,
    dependencies: ScheduledActivityPauseDependencies | None,
) -> ScheduledActivityPause:
    """Construct ScheduledActivityPause for the configured service graph."""
    del ctx
    result = ScheduledActivityPause(_config.duration)

    def parse(snapshot: ServiceAppConfig) -> int:
        config = snapshot.get_stream_config_by_id(_config.id)
        if config.type != TransformationType.Delay:
            raise ValueError("delay stream missing or changed type")
        return DelayStreamConfig(config).duration

    def verify(snapshot: ServiceAppConfig) -> Exception | None:
        try:
            parse(snapshot)
        except ValueError as error:
            return error
        return None

    def apply(snapshot: ServiceAppConfig) -> None:
        result.duration_ms = parse(
            snapshot
        )  # Unexpected failure propagates as a contract violation.

    environment.register_config_listener(ConfigListenerFunctions(verify, apply))
    return result
