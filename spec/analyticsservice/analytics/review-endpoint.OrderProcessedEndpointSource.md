# Review: OrderProcessedEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.OrderProcessedEndpointSource.md` |
| Subject | `analyticsservice/src/analytics_service/internal/functions/endpoint/order_processed_endpoint_source.py` |
| Identity | `analyticsservice/python/endpoint/OrderProcessedEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/src/analytics_service/internal/functions/endpoint/order_processed_endpoint_source.py:113` "async def make_order_processed_endpoint_source(" / `analyticsservice/src/analytics_service/internal/functions/endpoint/order_processed_endpoint_source.py:109` "class OrderProcessedEndpointSourceDependencies:" / `analyticsservice/src/analytics_service/internal/functions/endpoint/order_processed_endpoint_source.py:120` "return OrderProcessedEndpointSource()" — `subject:c4b7dbdc5b89 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/src/analytics_service/internal/functions/endpoint/order_processed_endpoint_source.py:113` "async def make_order_processed_endpoint_source(" / `analyticsservice/src/analytics_service/internal/app/makers_generated.py:250` "make_order_processed_endpoint_source," — `subject:c4b7dbdc5b89 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/src/analytics_service/internal/functions/endpoint/order_processed_endpoint_source.py:74` "if not value.event_id:" / `analyticsservice/src/analytics_service/internal/functions/endpoint/order_processed_endpoint_source.py:84` "message.mark_message(\"processed\")" — "Nothing described is missing: the event is decoded and its message is marked in the result callback. Statements about producers belong to the sink. Not mentioned: an event without an ID is rejected." — `subject:4dbb79d631f7 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/tests/functions/endpoint/test_order_processed_endpoint_source.py:35` "message.mark_message.assert_not_called()" — "test_order_processed_endpoint_source.py: updated, current; checks decoding, marking only after the result, malformed events, a missing event ID and the error output." — `subject:db8836738805 rule:0216d2d38799`
