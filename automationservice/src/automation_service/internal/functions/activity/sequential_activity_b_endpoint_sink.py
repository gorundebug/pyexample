"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.endpoint_types import TemporalEndpointConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment


class SequentialActivityBEndpointSink:
    """Implement SequentialActivityBEndpointSink."""


class SequentialActivityBEndpointSinkDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_sequential_activity_b_endpoint_sink(
    ctx: Context,
    _config: TemporalEndpointConfig,
    environment: ServiceEnvironment,
    dependencies: SequentialActivityBEndpointSinkDependencies | None,
) -> SequentialActivityBEndpointSink:
    """Construct SequentialActivityBEndpointSink for the configured service graph."""
    del ctx, environment
    return SequentialActivityBEndpointSink()
