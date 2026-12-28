"""User-owned function implementation. The generator never overwrites this file."""

from datetime import datetime, timezone

from order_service.models.order import Order
from order_service.models.order_state import OrderState

from pyservicelib_gorundebug.runtime.config.stream_types import MapStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, Stream


class MapToOrderState:
    """Produce a TIMED_OUT order result that preserves the order ID and submitted total.
    Do not add item results at this stage; results received before the timeout are included in
    the final response.
    Record the time when this result is produced.
    """

    async def map(
        self,
        stream: Stream,
        value: Order,
        out: Collect[OrderState],
    ) -> None:
        del stream
        await out.out(
            OrderState(
                order_id=value.id,
                status="TIMED_OUT",
                total_amount=value.total_amount,
                processed_at=datetime.now(timezone.utc),
            )
        )


class MapToOrderStateDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_map_to_order_state(
    ctx: Context,
    _config: MapStreamConfig,
    environment: ServiceEnvironment,
    dependencies: MapToOrderStateDependencies | None,
) -> MapToOrderState:
    del ctx, environment
    return MapToOrderState()
