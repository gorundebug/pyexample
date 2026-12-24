# Task: `GetInventoryItemError`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `map` |
| File | `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_error.py` |
| Test | `inventoryservice/tests/functions/inventory_item/test_get_inventory_item_error.py` |
| Service | `Inventory Service` |


## Behaviour

When inventory processing fails, return an OUT_OF_STOCK result with the available quantity reported by the inventory check.
Preserve the order and item identity, requested quantity, unit price, and failure message.




## Stream types
- Input: `InventoryFailure` — `inventoryservice/src/inventory_service/models/inventory_failure.py`
- Output: `OrderItemResult` — `model_python/src/model/models/order_item_result.py`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `map` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_error.py` and preserve its generated contract
- [x] Inspect input type `InventoryFailure` in `inventoryservice/src/inventory_service/models/inventory_failure.py`
- [x] Inspect output type `OrderItemResult` in `model_python/src/model/models/order_item_result.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `inventoryservice/tests/functions/inventory_item/test_get_inventory_item_error.py`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task inventoryservice/python/inventoryItem/GetInventoryItemError/operator"` and record answers through the checker (task ledger `review-inventory_item.GetInventoryItemError.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] inventoryservice/inventory_item/task-inventory_item.GetInventoryItemError.md — GetInventoryItemError — Python — done`