# Review: MapToOrderProcessed

| Field | Value |
|-------|-------|
| Task | `task-order.MapToOrderProcessed.md` |
| Subject | `orderservice/src/order_service/internal/functions/order/map_to_order_processed.py` |
| Identity | `orderservice/python/order/MapToOrderProcessed/operator` |

- [x] SA-MAKER-003 — ok — `orderservice/src/order_service/internal/functions/order/map_to_order_processed.py:51` "async def make_map_to_order_processed(" / `orderservice/src/order_service/internal/functions/order/map_to_order_processed.py:47` "class MapToOrderProcessedDependencies:" / `orderservice/src/order_service/internal/functions/order/map_to_order_processed.py:59` "return MapToOrderProcessed()" — `subject:60de6825239e rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/src/order_service/internal/functions/order/map_to_order_processed.py:51` "async def make_map_to_order_processed(" / `orderservice/src/order_service/internal/app/makers_generated.py:127` "make_map_to_order_processed," — `subject:60de6825239e rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `orderservice/src/order_service/internal/functions/order/map_to_order_processed.py:32` "*sorted(item.item_id for item in value.confirmed_items)" / `orderservice/src/order_service/internal/functions/order/map_to_order_processed.py:42` "failure_reason=\"\" if value.status == \"CONFIRMED\" else value.status," — "Nothing described is missing: the event ID consists of the order ID, the kind and the sorted item IDs; status, time, counts and failure reason are filled. Not mentioned: a result without a processing time is rejected." — `subject:db768e5e8833 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `orderservice/tests/functions/order/test_map_to_order_processed.py:69` "assert event.event_id == \"7:order-17:timeout\"" — "test_map_to_order_processed.py: updated, current; checks the event ID, replay, a timeout, counts, the failure reason and a missing time." — `subject:b341ffe7527f rule:0216d2d38799`
