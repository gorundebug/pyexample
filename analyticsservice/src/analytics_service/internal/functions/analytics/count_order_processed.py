"""User-owned function implementation. The generator never overwrites this file."""

from pyservicelib_gorundebug.runtime.config.stream_types import ProcessStreamConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.common import Collect, Stream

from model.models.order_processed import OrderProcessed


class CountOrderProcessed:
    """Count recent distinct result events and forward every delivery.

    The instance-local FIFO window retains 65536 identities. Eviction, restart
    or partition reassignment may recount older events.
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
            if value.status == "CONFIRMED":
                self.successful += 1
            else:
                self.unsuccessful += 1
        await out.out(value)

    def __init__(self) -> None:
        self._seen: dict[str, None] = {}
        self.successful = 0
        self.unsuccessful = 0


class CountOrderProcessedDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_count_order_processed(
    ctx: Context,
    _config: ProcessStreamConfig,
    environment: ServiceEnvironment,
    dependencies: CountOrderProcessedDependencies | None,
) -> CountOrderProcessed:
    del ctx, environment
    return CountOrderProcessed()
