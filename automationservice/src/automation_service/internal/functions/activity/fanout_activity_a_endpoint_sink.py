"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.endpoint_types import TemporalEndpointConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment


class FanoutActivityAEndpointSink:
    """Implement FanoutActivityAEndpointSink."""


class FanoutActivityAEndpointSinkDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_fanout_activity_a_endpoint_sink(
    ctx: Context,
    _config: TemporalEndpointConfig,
    environment: ServiceEnvironment,
    dependencies: FanoutActivityAEndpointSinkDependencies | None,
) -> FanoutActivityAEndpointSink:
    """Construct FanoutActivityAEndpointSink for the configured service graph."""
    del ctx, environment
    return FanoutActivityAEndpointSink()
