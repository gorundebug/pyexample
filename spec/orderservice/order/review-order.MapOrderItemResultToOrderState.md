# Review: MapOrderItemResultToOrderState

| Field | Value |
|-------|-------|
| Task | `task-order.MapOrderItemResultToOrderState.md` |
| Subject | `orderservice/src/order_service/internal/functions/order/map_order_item_result_to_order_state.py` |
| Identity | `orderservice/python/order/MapOrderItemResultToOrderState/operator` |

- [x] SA-MAKER-003 — ok — `orderservice/src/order_service/internal/functions/order/map_order_item_result_to_order_state.py:42` "async def make_map_order_item_result_to_order_state(" / `orderservice/src/order_service/internal/functions/order/map_order_item_result_to_order_state.py:38` "class MapOrderItemResultToOrderStateDependencies:" / `orderservice/src/order_service/internal/functions/order/map_order_item_result_to_order_state.py:49` "return MapOrderItemResultToOrderState()" — `subject:16b6130e593f rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/src/order_service/internal/functions/order/map_order_item_result_to_order_state.py:42` "async def make_map_order_item_result_to_order_state(" / `orderservice/src/order_service/internal/app/makers_generated.py:120` "make_map_order_item_result_to_order_state," — `subject:16b6130e593f rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `orderservice/src/order_service/internal/functions/order/map_order_item_result_to_order_state.py:31` "status=\"CONFIRMED\" if value.reserved else \"PARTIALLY_CONFIRMED\"," / `orderservice/src/order_service/internal/functions/order/map_order_item_result_to_order_state.py:32` "confirmed_items=[value]," — "Nothing described is missing: one result, its order ID, the status by reservation and the time are set." — `subject:3ed668d4ecbd rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `orderservice/tests/functions/order/test_map_order_item_result_to_order_state.py:23` "assert state.confirmed_items == [value]" — "test_map_order_item_result_to_order_state.py: unchanged and current; checks both statuses, the item result and the time." — `subject:8c9c90df2a0d rule:0216d2d38799`
