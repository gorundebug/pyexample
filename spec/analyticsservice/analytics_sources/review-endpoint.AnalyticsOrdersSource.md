# Review: AnalyticsOrdersSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.AnalyticsOrdersSource.md` |
| Subject | `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_orders_source.py` |
| Identity | `analyticsservice/python/endpoint/AnalyticsOrdersSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_orders_source.py:80` "async def make_analytics_orders_source(" / `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_orders_source.py:76` "class AnalyticsOrdersSourceDependencies:" / `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_orders_source.py:88` "return AnalyticsOrdersSource()" — `subject:bcf2549ed857 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_orders_source.py:80` "async def make_analytics_orders_source(" / `analyticsservice/src/analytics_service/internal/app/makers_generated.py:201` "make_analytics_orders_source," — `subject:bcf2549ed857 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_orders_source.py:23` "AnalyticsEvent(key=\"high-value\", value=10" / `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_orders_source.py:24` "AnalyticsEvent(key=\"standard\", value=1," — "Nothing described is missing: both events have the described keys and values." — `subject:8f330d02740d rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/tests/functions/endpoint/test_analytics_orders_source.py:19` "assert [call.args[0] for call in consumer.consume.await_args_list] == [" — "test_analytics_orders_source.py: unchanged and current; checks the exact events produced, their collection before completion and the lifecycle." — `subject:0c0d7b2dd36f rule:0216d2d38799`
