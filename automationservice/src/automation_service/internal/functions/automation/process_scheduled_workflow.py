"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.stream_types import MapStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, Stream


class ProcessScheduledWorkflow:
    """Return the scheduled Workflow job prefixed with workflow:processed:"""

    async def map(
        self,
        stream: Stream,
        value: str,
        out: Collect[str],
    ) -> None:
        del stream
        await out.out(f"workflow:processed:{value}")


class ProcessScheduledWorkflowDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_process_scheduled_workflow(
    ctx: Context,
    _config: MapStreamConfig,
    environment: ServiceEnvironment,
    dependencies: ProcessScheduledWorkflowDependencies | None,
) -> ProcessScheduledWorkflow:
    """Construct ProcessScheduledWorkflow for the configured service graph."""
    del ctx, environment
    return ProcessScheduledWorkflow()
