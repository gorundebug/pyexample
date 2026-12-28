"""User-owned function implementation. The generator never overwrites this file."""

from inventory_service.models.inventory_failure import InventoryFailure

from pyservicelib_gorundebug.runtime.config.stream_types import MapStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, Stream

from model.models.order_item_result import OrderItemResult


class GetInventoryItemError:
    """When inventory processing fails, return an OUT_OF_STOCK result with the available quantity
    reported by the inventory check.
    Preserve the order and item identity, requested quantity and unit price, and add the message
    that inventory is out of stock.
    """

    async def map(
        self,
        stream: Stream,
        value: InventoryFailure,
        out: Collect[OrderItemResult],
    ) -> None:
        del stream
        failure = value
        await out.out(
            OrderItemResult(
                order_id=failure.item.order_id,
                item_id=failure.item.item_id,
                sku=failure.item.sku,
                requested_qty=failure.item.quantity,
                available_qty=failure.available_qty,
                reserved=False,
                status="OUT_OF_STOCK",
                unit_price=failure.item.unit_price,
                error="inventory is out of stock",
            )
        )


class GetInventoryItemErrorDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_get_inventory_item_error(
    ctx: Context,
    _config: MapStreamConfig,
    environment: ServiceEnvironment,
    dependencies: GetInventoryItemErrorDependencies | None,
) -> GetInventoryItemError:
    """Construct GetInventoryItemError asynchronously while the graph is initialized."""
    del ctx, environment
    return GetInventoryItemError()
