"""User-owned function implementation. The generator never overwrites this file."""

from dataclasses import asdict
from datetime import datetime
import json
from typing import cast

from pyservicelib_gorundebug.runtime.config.endpoint_types import KafkaEndpointConfig
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.datasink.kafka.aiokafkads import SinkMessage
from pyservicelib_gorundebug.runtime.common import Stream

from model.models.order_processed import OrderProcessed


class OrderProcessedEndpointSink:
    """Exchange at-least-once OrderProcessed events keyed by order ID for partitioning. Include a
    stable event ID so consumers can recognize redelivery of the same result.
    Producers include the final status, processing time, total and confirmed item counts, and a
    failure reason for unsuccessful orders.
    Consumers decode the event and mark its Kafka message processed only after the pipeline
    handles it successfully.
    """

    def begin_request(self, stream: Stream) -> None:
        del stream
        return None

    async def consume_message(
        self,
        stream: Stream,
        handler_state: None,
        value: OrderProcessed,
        message: SinkMessage[Exception],
    ) -> None:
        message.key = value.order_id.encode()
        message.value = json.dumps(
            asdict(value),
            separators=(",", ":"),
            default=_json_default,
        ).encode()
        message.send(lambda _partition, _offset, err: cast(Exception, err))

    async def end_request(
        self,
        stream: Stream,
        err: Exception | None,
        handler_state: None,
    ) -> None:
        del stream, err, handler_state


class OrderProcessedEndpointSinkDependencies:
    """Application-owned dependencies, populated by the registered maker."""


async def make_order_processed_endpoint_sink(
    ctx: Context,
    _config: KafkaEndpointConfig,
    environment: ServiceEnvironment,
    dependencies: OrderProcessedEndpointSinkDependencies | None,
) -> OrderProcessedEndpointSink:
    del ctx, environment
    return OrderProcessedEndpointSink()


def _json_default(value: object) -> str:
    if isinstance(value, datetime):
        return value.isoformat()
    raise TypeError(f"cannot serialize {type(value).__name__} to JSON")
