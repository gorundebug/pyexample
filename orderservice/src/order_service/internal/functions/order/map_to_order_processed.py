"""User-owned function implementation. The generator never overwrites this file."""

from order_service.models.order_state import OrderState

from pyservicelib_gorundebug.runtime.config.stream_types import MapStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, Stream

from model.models.order_processed import OrderProcessed


class MapToOrderProcessed:
    """Create an OrderProcessed event from each order result or timeout.
    Give each result a deterministic event ID derived from the order ID, result kind and sorted
    item IDs. The same logical result retains its identity on replay.
    Preserve the order ID, status, and processing time. Count all item results and reserved
    items; for unsuccessful orders use the final status as the failure reason.
    """

    async def map(
        self,
        stream: Stream,
        value: OrderState,
        out: Collect[OrderProcessed],
    ) -> None:
        del stream
        if value.processed_at is None:
            raise ValueError(f"result of order {value.order_id!r} has no processing time")
        confirmed_items = sum(1 for item in value.confirmed_items if item.reserved)
        kind = "timeout" if value.status == "TIMED_OUT" else "items"
        parts = [value.order_id, kind, *sorted(item.item_id for item in value.confirmed_items)]
        event_id = "".join(f"{len(part.encode('utf-8'))}:{part}" for part in parts)
        await out.out(
            OrderProcessed(
                order_id=value.order_id,
                event_id=event_id,
                status=value.status,
                processed_at=value.processed_at,
                total_items=len(value.confirmed_items),
                confirmed_items=confirmed_items,
                failure_reason="" if value.status == "CONFIRMED" else value.status,
            )
        )


class MapToOrderProcessedDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_map_to_order_processed(
    ctx: Context,
    _config: MapStreamConfig,
    environment: ServiceEnvironment,
    dependencies: MapToOrderProcessedDependencies | None,
) -> MapToOrderProcessed:
    """Construct MapToOrderProcessed for the configured service graph."""
    del ctx, environment
    return MapToOrderProcessed()
