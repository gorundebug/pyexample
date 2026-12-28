"""User-owned function implementation. The generator never overwrites this file."""

import json
from datetime import datetime

from pyservicelib_gorundebug.runtime.config.endpoint_types import KafkaEndpointConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.datasource.kafka.aiokafkads import (
    ConsumerMessage,
    ResultContext,
)
from pyservicelib_gorundebug.runtime.common import StreamContext

from model.models.order_processed import OrderProcessed


class OrderProcessedEndpointSource:
    """Exchange at-least-once OrderProcessed events keyed by order ID for partitioning. Include a
    stable event ID so consumers can recognize redelivery of the same result.
    Producers include the final status, processing time, total and confirmed item counts, and a
    failure reason for unsuccessful orders.
    Consumers decode the event and mark its Kafka message processed only after the pipeline
    handles it successfully.
    """

    def restore_checkpoint(
        self,
        sc: StreamContext[OrderProcessed, OrderProcessed, Exception],
    ) -> dict[int, int] | None:
        # No externally restored durable state: retain broker-managed positions.
        del sc
        return None

    async def on_error(
        self,
        sc: StreamContext[OrderProcessed, OrderProcessed, Exception],
        err: Exception,
    ) -> None:
        await sc.error_collect(err)

    def concurrency(
        self,
        sc: StreamContext[OrderProcessed, OrderProcessed, Exception],
    ) -> int:
        del sc
        return 0

    async def begin_request(
        self,
        sc: StreamContext[OrderProcessed, OrderProcessed, Exception],
    ) -> None:
        del sc
        return None

    async def consume_message(
        self,
        sc: StreamContext[OrderProcessed, OrderProcessed, Exception],
        handler_state: None,
        message: ConsumerMessage,
        result_ctx: ResultContext[None, OrderProcessed, OrderProcessed, Exception],
    ) -> None:
        payload = json.loads((message.value or b"").decode())
        value = OrderProcessed(
            order_id=payload["order_id"],
            event_id=payload["event_id"],
            status=payload["status"],
            processed_at=datetime.fromisoformat(payload["processed_at"]),
            total_items=int(payload["total_items"]),
            confirmed_items=int(payload["confirmed_items"]),
            failure_reason=payload.get("failure_reason", ""),
        )

        if not value.event_id:
            raise ValueError("order processed event ID is required")

        def on_result(
            sc: StreamContext[OrderProcessed, OrderProcessed, Exception],
            handler_state: None,
            value: OrderProcessed,
        ) -> bool:
            del sc, handler_state, value

            message.mark_message("processed")
            result_ctx.done()
            return True

        result_ctx.set_result_callback(value.event_id, on_result)
        await sc.collect(value)

    def get_message_id(
        self,
        sc: StreamContext[OrderProcessed, OrderProcessed, Exception],
        handler_state: None,
        value: OrderProcessed,
    ) -> str:
        del sc, handler_state
        return value.event_id

    async def end_request(
        self,
        sc: StreamContext[OrderProcessed, OrderProcessed, Exception],
        err: Exception | None,
        handler_state: None,
    ) -> None:
        del sc, err, handler_state


class OrderProcessedEndpointSourceDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_order_processed_endpoint_source(
    ctx: Context,
    _config: KafkaEndpointConfig,
    environment: ServiceEnvironment,
    dependencies: OrderProcessedEndpointSourceDependencies | None,
) -> OrderProcessedEndpointSource:
    del ctx, environment
    return OrderProcessedEndpointSource()
