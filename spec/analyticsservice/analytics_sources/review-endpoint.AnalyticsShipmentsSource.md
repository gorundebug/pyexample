# Review: AnalyticsShipmentsSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.AnalyticsShipmentsSource.md` |
| Subject | `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_shipments_source.py` |
| Identity | `analyticsservice/python/endpoint/AnalyticsShipmentsSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_shipments_source.py:80` "async def make_analytics_shipments_source(" / `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_shipments_source.py:76` "class AnalyticsShipmentsSourceDependencies:" / `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_shipments_source.py:88` "return AnalyticsShipmentsSource()" — `subject:43f911c91cbf rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_shipments_source.py:80` "async def make_analytics_shipments_source(" / `analyticsservice/src/analytics_service/internal/app/makers_generated.py:215` "make_analytics_shipments_source," — `subject:43f911c91cbf rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_shipments_source.py:23` "AnalyticsEvent(key=\"high-value\", value=30" / `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_shipments_source.py:24` "AnalyticsEvent(key=\"standard\", value=3," — "Nothing described is missing: both events have the described keys and values." — `subject:15d94c2ff1b5 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/tests/functions/endpoint/test_analytics_shipments_source.py:19` "assert [call.args[0] for call in consumer.consume.await_args_list] == [" — "test_analytics_shipments_source.py: unchanged and current; checks the exact events produced, their collection before completion and the lifecycle." — `subject:d60365bbd4a3 rule:0216d2d38799`
