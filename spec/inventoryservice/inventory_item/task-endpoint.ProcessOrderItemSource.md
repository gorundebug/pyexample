# Task: `ProcessOrderItemSource`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `grpc-source` |
| File | `inventoryservice/src/inventory_service/internal/functions/endpoint/process_order_item_source.py` |
| Test | `inventoryservice/tests/functions/endpoint/test_process_order_item_source.py` |
| Service | `Inventory Service` |


## Behaviour

Reserve inventory for one order item using its order ID, item ID, SKU, and quantity.
Return the available quantity, reservation outcome, and status. The caller combines this response with the original identity, requested quantity, and unit price.
If the inventory call fails, the caller returns a non-reserved PROCESSING_ERROR result with the failure message.



## External contract

| Field | Value |
|-------|-------|
| Format | `proto` |
| Request | `ProcessOrderItemRequest` |
| Response | `ProcessOrderItemResponse` |



## Call example

Complete this command so that it can be copied and run from the project root while the project is running.
Replace `TODO_REQUEST` and every `{parameter}` with valid values, run the command and
replace `TODO_RESPONSE` with the response you received.

```bash
grpcurl -plaintext \
  -import-path 'inventory_service_api' -proto 'proto/inventoryserviceapi/inventoryserviceapi.generated.proto' \
  -d 'TODO_REQUEST' \
  'localhost:9202' 'inventoryserviceapi.InventoryServiceApi/ProcessOrderItem'
```

Response:

```text
TODO_RESPONSE
```

## Stream types
- Emits into graph: `OrderItem` — `model_python/src/model/models/order_item.py`
- Receives graph result: `OrderItemResult` — `model_python/src/model/models/order_item_result.py`

## Checklist

- [x] Read `servicegen://authoring/endpoint-handlers` for the `grpc-source` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `inventoryservice/src/inventory_service/internal/functions/endpoint/process_order_item_source.py` and preserve its generated contract
- [x] Inspect emitted message type `OrderItem` in `model_python/src/model/models/order_item.py`
- [x] Inspect graph result type `OrderItemResult` in `model_python/src/model/models/order_item_result.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `inventoryservice/tests/functions/endpoint/test_process_order_item_source.py`
- [x] Verify the endpoint/result lifecycle, including completion and error paths
- [ ] Start the project, run the command from `Call example` and record the response there
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task inventoryservice/python/endpoint/ProcessOrderItemSource/source"` and record answers through the checker (task ledger `review-endpoint.ProcessOrderItemSource.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] inventoryservice/inventory_item/task-endpoint.ProcessOrderItemSource.md — ProcessOrderItemSource — Python — done`