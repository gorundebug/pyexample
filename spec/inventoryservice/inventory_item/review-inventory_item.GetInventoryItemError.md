# Review: GetInventoryItemError

| Field | Value |
|-------|-------|
| Task | `task-inventory_item.GetInventoryItemError.md` |
| Subject | `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_error.py` |
| Identity | `inventoryservice/python/inventoryItem/GetInventoryItemError/operator` |

- [x] SA-MAKER-003 — ok — `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_error.py:47` "async def make_get_inventory_item_error(" / `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_error.py:43` "class GetInventoryItemErrorDependencies:" / `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_error.py:55` "return GetInventoryItemError()" — `subject:8d32f4b35571 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_error.py:47` "async def make_get_inventory_item_error(" / `inventoryservice/src/inventory_service/internal/app/makers_generated.py:90` "make_get_inventory_item_error," — `subject:8d32f4b35571 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_error.py:36` "status=\"OUT_OF_STOCK\"," / `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_error.py:38` "error=\"inventory is out of stock\"," — "Nothing described is missing: identity, quantities, price, status and message are filled. The description promised to preserve a failure message that the input does not have; it was corrected in the model." — `subject:571b30cceec1 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `inventoryservice/tests/functions/inventory_item/test_get_inventory_item_error.py:32` "assert result.error == \"inventory is out of stock\"" — "test_get_inventory_item_error.py: unchanged and current; checks identity, quantities, price, status and message." — `subject:a012138c8906 rule:0216d2d38799`
