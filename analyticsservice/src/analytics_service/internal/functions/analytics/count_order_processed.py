"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.stream_types import ProcessStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.environment.metrics.metrics import Int64CounterVec
from pyservicelib_gorundebug.runtime.common import Collect, Stream

from model.models.order_processed import OrderProcessed


class CountOrderProcessed:
    """Count successful and unsuccessful order result events using the event ID to recognize
    redelivery, then return every event unchanged for acknowledgement.

    Identities are kept in a local FIFO window of 65536; eviction, restart or partition
    reassignment may recount older events.
    """

    async def process(
        self,
        stream: Stream,
        value: OrderProcessed,
        out: Collect[OrderProcessed],
        err_out: Collect[Exception],
    ) -> None:
        del stream, err_out
        if value.event_id not in self._seen:
            if len(self._seen) == 65536:
                del self._seen[next(iter(self._seen))]
            self._seen[value.event_id] = None
            result = "successful" if value.status == "CONFIRMED" else "unsuccessful"
            self._orders_total.with_({"result": result}).inc()
        await out.out(value)

    def __init__(self, orders_total: Int64CounterVec) -> None:
        self._orders_total = orders_total
        self._seen: dict[str, None] = {}


class CountOrderProcessedDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_count_order_processed(
    ctx: Context,
    _config: ProcessStreamConfig,
    environment: ServiceEnvironment,
    dependencies: CountOrderProcessedDependencies | None,
) -> CountOrderProcessed:
    del ctx
    return CountOrderProcessed(
        environment.metrics.scope("analytics", {}).counter_vec(
            "orders_total", "Distinct order result events observed by result (recent ID window)"
        )
    )
