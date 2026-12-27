"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.endpoint_types import TemporalEndpointConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment


class WorkflowJobEndpointSink:
    """Implement WorkflowJobEndpointSink."""


class WorkflowJobEndpointSinkDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_workflow_job_endpoint_sink(
    ctx: Context,
    _config: TemporalEndpointConfig,
    environment: ServiceEnvironment,
    dependencies: WorkflowJobEndpointSinkDependencies | None,
) -> WorkflowJobEndpointSink:
    """Construct WorkflowJobEndpointSink for the configured service graph."""
    del ctx, environment
    return WorkflowJobEndpointSink()
