"""User-owned function implementation. The generator never overwrites this file."""

from datetime import datetime, timedelta, timezone

from order_service.models.order import Order

from pyservicelib_gorundebug.runtime.config import ServiceAppConfig
from pyservicelib_gorundebug.runtime.config.stream_types import DelayStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment, ConfigListenerFunctions
from pyservicelib_gorundebug.runtime.environment.log.log import Logger, err_field
from pyservicelib_gorundebug.api.models.transformation_type import TransformationType
from pyservicelib_gorundebug.runtime.context.request import request_deadline
from pyservicelib_gorundebug.runtime.common import Collect, Stream


class SoftDeadline:
    """Trigger the timeout branch shortly before the request deadline, leaving the configured
    duration to assemble a response.
    When no request deadline exists, use the configured duration itself. Never wait past an
    existing deadline.
    """

    def __init__(self, duration_ms: int, logger: Logger):
        self.duration_ms = duration_ms
        self._logger = logger

    async def duration(self, stream: Stream, value: Order) -> timedelta:
        del value
        duration_ms = self.duration_ms
        margin = timedelta(milliseconds=duration_ms)
        deadline = request_deadline.get()
        if deadline is None:
            return margin
        now = datetime.now(timezone.utc if deadline.tzinfo is not None else None)
        remaining = deadline - now - margin
        return max(remaining, timedelta())

    async def delay_error(
        self,
        stream: Stream,
        value: Order,
        error: Exception,
        out: Collect[Order],
    ) -> None:
        # The value is dropped: its delay did not complete.
        del stream, value, out
        self._logger.error("soft deadline failed", err_field(error))


class SoftDeadlineDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_soft_deadline(
    ctx: Context,
    _config: DelayStreamConfig,
    environment: ServiceEnvironment,
    dependencies: SoftDeadlineDependencies | None,
) -> SoftDeadline:
    del ctx
    result = SoftDeadline(_config.duration, environment.log)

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
