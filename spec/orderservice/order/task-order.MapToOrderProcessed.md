# Task: `MapToOrderProcessed`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `map` |
| File | `orderservice/src/order_service/internal/functions/order/map_to_order_processed.py` |
| Test | `orderservice/tests/functions/order/test_map_to_order_processed.py` |
| Service | `Order Service` |


## Behaviour

Create an OrderProcessed event from each order result or timeout.
Give each result a deterministic event ID derived from the order ID, result kind and sorted item IDs. The same logical result retains its identity on replay.
Preserve the order ID, status, and processing time. Count all item results and reserved items; for unsuccessful orders use the final status as the failure reason.




## Stream types
- Input: `OrderState` — `orderservice/src/order_service/models/order_state.py`
- Output: `OrderProcessed` — `model_python/src/model/models/order_processed.py`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `map` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `orderservice/src/order_service/internal/functions/order/map_to_order_processed.py` and preserve its generated contract
- [x] Inspect input type `OrderState` in `orderservice/src/order_service/models/order_state.py`
- [x] Inspect output type `OrderProcessed` in `model_python/src/model/models/order_processed.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `make lint`
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `orderservice/tests/functions/order/test_map_to_order_processed.py`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task orderservice/python/order/MapToOrderProcessed/operator"` and record answers through the checker (task ledger `review-order.MapToOrderProcessed.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] orderservice/order/task-order.MapToOrderProcessed.md — MapToOrderProcessed — Python — done`