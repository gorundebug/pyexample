"""User-owned function implementation. The generator never overwrites this file."""

from datetime import timedelta

from pyservicelib_gorundebug.runtime.config.stream_types import DelayStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.environment.log.log import Logger, err_field
from pyservicelib_gorundebug.runtime.common import Collect, Stream


class ScheduledWorkflowPause:
    """Use the official Temporal Workflow timer for a scheduled Workflow."""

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
        self._logger.error("scheduled workflow pause failed", err_field(error))


class ScheduledWorkflowPauseDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_scheduled_workflow_pause(
    ctx: Context,
    _config: DelayStreamConfig,
    environment: ServiceEnvironment,
    dependencies: ScheduledWorkflowPauseDependencies | None,
) -> ScheduledWorkflowPause:
    """Construct ScheduledWorkflowPause for the configured service graph."""
    del ctx
    return ScheduledWorkflowPause(_config.duration, environment.log)
