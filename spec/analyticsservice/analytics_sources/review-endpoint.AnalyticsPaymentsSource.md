# Review: AnalyticsPaymentsSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.AnalyticsPaymentsSource.md` |
| Subject | `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_payments_source.py` |
| Identity | `analyticsservice/python/endpoint/AnalyticsPaymentsSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_payments_source.py:80` "async def make_analytics_payments_source(" / `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_payments_source.py:76` "class AnalyticsPaymentsSourceDependencies:" / `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_payments_source.py:88` "return AnalyticsPaymentsSource()" — `subject:417e99669d0b rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_payments_source.py:80` "async def make_analytics_payments_source(" / `analyticsservice/src/analytics_service/internal/app/makers_generated.py:208` "make_analytics_payments_source," — `subject:417e99669d0b rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_payments_source.py:23` "AnalyticsEvent(key=\"high-value\", value=20" / `analyticsservice/src/analytics_service/internal/functions/endpoint/analytics_payments_source.py:24` "AnalyticsEvent(key=\"standard\", value=2," — "Nothing described is missing: both events have the described keys and values." — `subject:b2cd0264ef7f rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/tests/functions/endpoint/test_analytics_payments_source.py:19` "assert [call.args[0] for call in consumer.consume.await_args_list] == [" — "test_analytics_payments_source.py: unchanged and current; checks the exact events produced, their collection before completion and the lifecycle." — `subject:4c94a73fe778 rule:0216d2d38799`
