"""User-owned function implementation. The generator never overwrites this file."""

from datetime import datetime, timezone

from order_service.models.order_state import OrderState

from pyservicelib_gorundebug.runtime.config.stream_types import MapStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, Stream

from model.models.order_item_result import OrderItemResult


class MapOrderItemResultToOrderState:
    """Produce an order result containing one inventory result and preserving its order ID.
    Mark it CONFIRMED when the item was reserved; otherwise mark it PARTIALLY_CONFIRMED.
    Record the time when this result is produced.
    """

    async def map(
        self,
        stream: Stream,
        value: OrderItemResult,
        out: Collect[OrderState],
    ) -> None:
        del stream
        await out.out(
            OrderState(
                order_id=value.order_id,
                status="CONFIRMED" if value.reserved else "PARTIALLY_CONFIRMED",
                confirmed_items=[value],
                processed_at=datetime.now(timezone.utc),
            )
        )


class MapOrderItemResultToOrderStateDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_map_order_item_result_to_order_state(
    ctx: Context,
    _config: MapStreamConfig,
    environment: ServiceEnvironment,
    dependencies: MapOrderItemResultToOrderStateDependencies | None,
) -> MapOrderItemResultToOrderState:
    del ctx, environment
    return MapOrderItemResultToOrderState()
