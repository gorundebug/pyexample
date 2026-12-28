"""User-owned function implementation. The generator never overwrites this file."""

from datetime import timedelta

from pyservicelib_gorundebug.runtime.config import ServiceAppConfig
from pyservicelib_gorundebug.runtime.config.stream_types import DelayStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment, ConfigListenerFunctions
from pyservicelib_gorundebug.runtime.environment.log.log import Logger, err_field
from pyservicelib_gorundebug.api.models.transformation_type import TransformationType
from pyservicelib_gorundebug.runtime.common import Collect, Stream


class ActivityPause:
    """Apply the ordinary local Delay while processing an on-demand Temporal Activity."""

    def __init__(self, duration_ms: int, logger: Logger):
        self.duration_ms = duration_ms
        self._logger = logger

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
        # The value is dropped: its delay did not complete.
        del stream, value, out
        self._logger.error("activity pause failed", err_field(error))


class ActivityPauseDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_activity_pause(
    ctx: Context,
    _config: DelayStreamConfig,
    environment: ServiceEnvironment,
    dependencies: ActivityPauseDependencies | None,
) -> ActivityPause:
    """Construct ActivityPause for the configured service graph."""
    del ctx
    result = ActivityPause(_config.duration, environment.log)

    def parse(snapshot: ServiceAppConfig) -> int:
        config = snapshot.get_stream_config_by_id(_config.id)
        if config.type != TransformationType.Delay:
            raise ValueError("delay stream missing or changed type")
        return DelayStreamConfig(config).duration

    def verify(snapshot: ServiceAppConfig) -> Exception | None:
        try:
            parse(snapshot)
        except (KeyError, ValueError) as error:
            return error
        return None

    def apply(snapshot: ServiceAppConfig) -> None:
        result.duration_ms = parse(
            snapshot
        )  # Unexpected failure propagates as a contract violation.

    environment.register_config_listener(ConfigListenerFunctions(verify, apply))
    return result
