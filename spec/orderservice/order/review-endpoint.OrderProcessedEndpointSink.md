# Review: OrderProcessedEndpointSink

| Field | Value |
|-------|-------|
| Task | `task-endpoint.OrderProcessedEndpointSink.md` |
| Subject | `orderservice/src/order_service/internal/functions/endpoint/order_processed_endpoint_sink.py` |
| Identity | `orderservice/python/endpoint/OrderProcessedEndpointSink/sink` |

- [x] SA-MAKER-003 — ok — `orderservice/src/order_service/internal/functions/endpoint/order_processed_endpoint_sink.py:58` "async def make_order_processed_endpoint_sink(" / `orderservice/src/order_service/internal/functions/endpoint/order_processed_endpoint_sink.py:54` "class OrderProcessedEndpointSinkDependencies:" / `orderservice/src/order_service/internal/functions/endpoint/order_processed_endpoint_sink.py:65` "return OrderProcessedEndpointSink()" — `subject:2b0dd43559a2 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/src/order_service/internal/functions/endpoint/order_processed_endpoint_sink.py:58` "async def make_order_processed_endpoint_sink(" / `orderservice/src/order_service/internal/app/makers_generated.py:99` "make_order_processed_endpoint_sink," — `subject:2b0dd43559a2 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `orderservice/src/order_service/internal/functions/endpoint/order_processed_endpoint_sink.py:37` "message.key = value.order_id.encode()" / `orderservice/src/order_service/internal/functions/endpoint/order_processed_endpoint_sink.py:39` "asdict(value)," — "Nothing described is missing: the complete event is sent with the order ID as the key. Statements about consumers belong to the source. Not mentioned: a failed delivery becomes the error result of the sink." — `subject:4cc32f5654d3 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `orderservice/tests/functions/endpoint/test_order_processed_endpoint_sink.py:21` "assert message.key == b\"order-1\"" — "test_order_processed_endpoint_sink.py: updated, current; checks the key, the complete payload and that a delivery failure is returned." — `subject:8b8578b53dbe rule:0216d2d38799`
