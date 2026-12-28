"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.stream_types import MapStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, Stream
from pyservicelib_gorundebug.runtime import temporal_continue_as_new


class ProcessWorkflowJob:
    """Continue the Workflow as new once with the job prefixed with continued: and then return the
    job without this prefix, prefixed with workflow:processed:
    """

    async def map(
        self,
        stream: Stream,
        value: str,
        out: Collect[str],
    ) -> None:
        del stream
        continued_prefix = "continued:"
        if continued_prefix not in value:
            temporal_continue_as_new(f"{continued_prefix}{value}")
        await out.out(f"workflow:processed:{value.replace(continued_prefix, '', 1)}")


class ProcessWorkflowJobDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_process_workflow_job(
    ctx: Context,
    _config: MapStreamConfig,
    environment: ServiceEnvironment,
    dependencies: ProcessWorkflowJobDependencies | None,
) -> ProcessWorkflowJob:
    """Construct ProcessWorkflowJob for the configured service graph."""
    del ctx, environment
    return ProcessWorkflowJob()
