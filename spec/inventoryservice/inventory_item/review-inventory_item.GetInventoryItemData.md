# Review: GetInventoryItemData

| Field | Value |
|-------|-------|
| Task | `task-inventory_item.GetInventoryItemData.md` |
| Subject | `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_data.py` |
| Identity | `inventoryservice/python/inventoryItem/GetInventoryItemData/operator` |

- [x] SA-MAKER-003 — ok — `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_data.py:62` "async def make_get_inventory_item_data(" / `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_data.py:58` "class GetInventoryItemDataDependencies:" / `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_data.py:69` "return GetInventoryItemData()" — `subject:b356d9d6ddd6 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_data.py:62` "async def make_get_inventory_item_data(" / `inventoryservice/src/inventory_service/internal/app/makers_generated.py:83` "make_get_inventory_item_data," — `subject:b356d9d6ddd6 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_data.py:40` "self._stock[value.sku] = available - value.quantity" / `inventoryservice/src/inventory_service/internal/functions/inventory_item/get_inventory_item_data.py:24` "{\"SKU-001\": 100, \"SKU-002\": 50, \"SKU-003\": 25}" — "Nothing described is missing: the reservation is atomic, both outcomes carry the described quantity and the initial stock matches. A shortage leaves through the error output and GetInventoryItemError turns it into the final result." — `subject:8489b3e3961a rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `inventoryservice/tests/functions/inventory_item/test_get_inventory_item_data.py:95` "assert len(success.values) == 25" — "test_get_inventory_item_data.py: updated, current; checks both outcomes, the initial stock and that concurrent orders do not overdraw it." — `subject:956155402e08 rule:0216d2d38799`
