# Task: `OrderProcessedEndpointSink`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `kafka-sink` |
| File | `orderservice/src/order_service/internal/functions/endpoint/order_processed_endpoint_sink.py` |
| Test | `orderservice/tests/functions/endpoint/test_order_processed_endpoint_sink.py` |
| Service | `Order Service` |


## Behaviour

Exchange at-least-once OrderProcessed events keyed by order ID for partitioning. The payload has a stable event ID for consumer deduplication. Repeated publication of the same result is allowed; analytics counts each identity once within its recent-ID window.
Producers include the final status, processing time, total and confirmed item counts, and a failure reason for unsuccessful orders.
Consumers decode the event and mark its Kafka message processed only after the pipeline handles it successfully.




## Stream types
- Input: `OrderProcessed` — `model_python/src/model/models/order_processed.py`
- Output: `OrderProcessed` — `model_python/src/model/models/order_processed.py`

## Checklist

- [x] Read `servicegen://authoring/endpoint-handlers` for the `kafka-sink` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `orderservice/src/order_service/internal/functions/endpoint/order_processed_endpoint_sink.py` and preserve its generated contract
- [x] Inspect input type `OrderProcessed` in `model_python/src/model/models/order_processed.py`
- [x] Inspect output type `OrderProcessed` in `model_python/src/model/models/order_processed.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `orderservice/tests/functions/endpoint/test_order_processed_endpoint_sink.py`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task orderservice/python/endpoint/OrderProcessedEndpointSink/sink"` and record answers through the checker (task ledger `review-endpoint.OrderProcessedEndpointSink.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] orderservice/order/task-endpoint.OrderProcessedEndpointSink.md — OrderProcessedEndpointSink — Python — done`