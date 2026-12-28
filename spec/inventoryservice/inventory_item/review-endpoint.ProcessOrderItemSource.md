# Review: ProcessOrderItemSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.ProcessOrderItemSource.md` |
| Subject | `inventoryservice/src/inventory_service/internal/functions/endpoint/process_order_item_source.py` |
| Identity | `inventoryservice/python/endpoint/ProcessOrderItemSource/source` |

- [x] SA-MAKER-003 — ok — `inventoryservice/src/inventory_service/internal/functions/endpoint/process_order_item_source.py:101` "async def make_process_order_item_source(" / `inventoryservice/src/inventory_service/internal/functions/endpoint/process_order_item_source.py:97` "class ProcessOrderItemSourceDependencies:" / `inventoryservice/src/inventory_service/internal/functions/endpoint/process_order_item_source.py:108` "return ProcessOrderItemSource()" — `subject:deb4bff9fb7f rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `inventoryservice/src/inventory_service/internal/functions/endpoint/process_order_item_source.py:101` "async def make_process_order_item_source(" / `inventoryservice/src/inventory_service/internal/app/makers_generated.py:76` "make_process_order_item_source," — `subject:deb4bff9fb7f rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `inventoryservice/src/inventory_service/internal/functions/endpoint/process_order_item_source.py:47` "quantity=request.quantity," / `inventoryservice/src/inventory_service/internal/functions/endpoint/process_order_item_source.py:60` "available_qty=value.available_qty," — "Nothing described is missing: the four request fields enter the graph and the three response fields are returned. Statements about the caller belong to ProcessOrderItemSink." — `subject:28f84ed4e1af rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `inventoryservice/tests/functions/endpoint/test_process_order_item_source.py:35` "sender.send.assert_awaited_once_with(" — "test_process_order_item_source.py: unchanged and current; checks the request fields, the response fields and the failed request." — `subject:543d6263919e rule:0216d2d38799`
