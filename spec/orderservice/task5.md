# Task 5/8: `MapToOrderProcessed`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `map` |
| File | `orderservice/src/order_service/internal/functions/order/map_to_order_processed.py` |
| Test | `orderservice/tests/functions/order/test_map_to_order_processed.py` |
| Service | `Order Service` |


## Behaviour

Create an OrderProcessed event from the final order state.
Preserve the order ID, status, and processing time. Count all item results and reserved items; for unsuccessful orders use the final status as the failure reason.




## Stream types
- Input: `OrderState` — `orderservice/src/order_service/models/order_state.py`
- Output: `OrderProcessed` — `model_python/src/model/models/order_processed.py`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `Python` section
- [x] Open `orderservice/src/order_service/internal/functions/order/map_to_order_processed.py` and preserve its generated contract
- [x] Inspect input type `OrderState` in `orderservice/src/order_service/models/order_state.py`
- [x] Inspect output type `OrderProcessed` in `model_python/src/model/models/order_processed.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `orderservice/tests/functions/order/test_map_to_order_processed.py`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] orderservice/task5.md — MapToOrderProcessed — Python — done`