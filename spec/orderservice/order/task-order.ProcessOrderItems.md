# Task: `ProcessOrderItems`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `flatMap` |
| File | `orderservice/src/order_service/internal/functions/order/process_order_items.py` |
| Test | `orderservice/tests/functions/order/test_process_order_items.py` |
| Service | `Order Service` |


## Behaviour

Emit every order item independently for inventory processing.
Preserve each item's data and assign the parent order ID.




## Stream types
- Input: `Order` — `orderservice/src/order_service/models/order.py`
- Output: `OrderItem` — `model_python/src/model/models/order_item.py`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `flatMap` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `orderservice/src/order_service/internal/functions/order/process_order_items.py` and preserve its generated contract
- [x] Inspect input type `Order` in `orderservice/src/order_service/models/order.py`
- [x] Inspect output type `OrderItem` in `model_python/src/model/models/order_item.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `orderservice/tests/functions/order/test_process_order_items.py`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task orderservice/python/order/ProcessOrderItems/operator"` and record answers through the checker (task ledger `review-order.ProcessOrderItems.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] orderservice/order/task-order.ProcessOrderItems.md — ProcessOrderItems — Python — done`