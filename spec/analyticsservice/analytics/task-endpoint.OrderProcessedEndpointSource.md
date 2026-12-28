# Task: `OrderProcessedEndpointSource`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `kafka-source` |
| File | `analyticsservice/src/analytics_service/internal/functions/endpoint/order_processed_endpoint_source.py` |
| Test | `analyticsservice/tests/functions/endpoint/test_order_processed_endpoint_source.py` |
| Service | `Analytics Service` |


## Behaviour

Exchange at-least-once OrderProcessed events keyed by order ID for partitioning. Include a stable event ID so consumers can recognize redelivery of the same result.
Producers include the final status, processing time, total and confirmed item counts, and a failure reason for unsuccessful orders.
Consumers decode the event and mark its Kafka message processed only after the pipeline handles it successfully.




## Stream types
- Emits into graph: `OrderProcessed` — `model_python/src/model/models/order_processed.py`
- Receives graph result: `OrderProcessed` — `model_python/src/model/models/order_processed.py`

## Checklist

- [x] Read `servicegen://authoring/endpoint-handlers` for the `kafka-source` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `analyticsservice/src/analytics_service/internal/functions/endpoint/order_processed_endpoint_source.py` and preserve its generated contract
- [x] Inspect emitted message type `OrderProcessed` in `model_python/src/model/models/order_processed.py`
- [x] Inspect graph result type `OrderProcessed` in `model_python/src/model/models/order_processed.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `make lint`
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `analyticsservice/tests/functions/endpoint/test_order_processed_endpoint_source.py`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/python/endpoint/OrderProcessedEndpointSource/source"` and record answers through the checker (task ledger `review-endpoint.OrderProcessedEndpointSource.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/analytics/task-endpoint.OrderProcessedEndpointSource.md — OrderProcessedEndpointSource — Python — done`