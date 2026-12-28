# Task: `MapOrderItemResultToOrderState`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `map` |
| File | `orderservice/src/order_service/internal/functions/order/map_order_item_result_to_order_state.py` |
| Test | `orderservice/tests/functions/order/test_map_order_item_result_to_order_state.py` |
| Service | `Order Service` |


## Behaviour

Produce an order result containing one inventory result and preserving its order ID.
Mark it CONFIRMED when the item was reserved; otherwise mark it PARTIALLY_CONFIRMED.
Record the time when this result is produced.




## Stream types
- Input: `OrderItemResult` — `model_python/src/model/models/order_item_result.py`
- Output: `OrderState` — `orderservice/src/order_service/models/order_state.py`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `map` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `orderservice/src/order_service/internal/functions/order/map_order_item_result_to_order_state.py` and preserve its generated contract
- [x] Inspect input type `OrderItemResult` in `model_python/src/model/models/order_item_result.py`
- [x] Inspect output type `OrderState` in `orderservice/src/order_service/models/order_state.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `make lint`
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `orderservice/tests/functions/order/test_map_order_item_result_to_order_state.py`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task orderservice/python/order/MapOrderItemResultToOrderState/operator"` and record answers through the checker (task ledger `review-order.MapOrderItemResultToOrderState.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] orderservice/order/task-order.MapOrderItemResultToOrderState.md — MapOrderItemResultToOrderState — Python — done`