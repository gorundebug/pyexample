"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.endpoint_types import TemporalEndpointConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment


class FanoutActivityBEndpointSink:
    """Implement FanoutActivityBEndpointSink."""


class FanoutActivityBEndpointSinkDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_fanout_activity_b_endpoint_sink(
    ctx: Context,
    _config: TemporalEndpointConfig,
    environment: ServiceEnvironment,
    dependencies: FanoutActivityBEndpointSinkDependencies | None,
) -> FanoutActivityBEndpointSink:
    """Construct FanoutActivityBEndpointSink for the configured service graph."""
    del ctx, environment
    return FanoutActivityBEndpointSink()
