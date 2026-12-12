"""User-owned function implementation. The generator never overwrites this file."""

from analytics_service.models.analytics_event import AnalyticsEvent

from pyservicelib_gorundebug.runtime.config.stream_types import KeyByStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, Stream
from pyservicelib_gorundebug.runtime.datastruct import KeyValue


class KeyShipmentsForMultiJoin:
    """Key the shipment analytics event for the multi-way join."""

    async def key_by(
        self,
        stream: Stream,
        value: AnalyticsEvent,
        out: Collect[KeyValue[str, AnalyticsEvent]],
    ) -> None:
        del stream
        await out.out(KeyValue(value.key, value))


class KeyShipmentsForMultiJoinDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_key_shipments_for_multi_join(
    ctx: Context,
    _config: KeyByStreamConfig,
    environment: ServiceEnvironment,
    dependencies: KeyShipmentsForMultiJoinDependencies | None,
) -> KeyShipmentsForMultiJoin:
    """Construct KeyShipmentsForMultiJoin asynchronously while the graph is initialized."""
    del ctx, environment
    return KeyShipmentsForMultiJoin()
