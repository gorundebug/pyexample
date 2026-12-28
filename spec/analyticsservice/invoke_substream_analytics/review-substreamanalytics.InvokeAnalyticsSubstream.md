# Review: InvokeAnalyticsSubstream

| Field | Value |
|-------|-------|
| Task | `task-substreamanalytics.InvokeAnalyticsSubstream.md` |
| Subject | `analyticsservice/src/analytics_service/internal/functions/substreamanalytics/invoke_analytics_substream.py` |
| Identity | `analyticsservice/python/substreamanalytics/InvokeAnalyticsSubstream/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/src/analytics_service/internal/functions/substreamanalytics/invoke_analytics_substream.py:49` "async def make_invoke_analytics_substream(" / `analyticsservice/src/analytics_service/internal/functions/substreamanalytics/invoke_analytics_substream.py:57` "if dependencies is None or dependencies.analyze_analytics_substream is None:" / `analyticsservice/src/analytics_service/internal/app/service.py:82` "return await make_invoke_analytics_substream(" / `analyticsservice/src/analytics_service/internal/app/service.py:87` "self.get_analyze_analytics_substream_substream()" — `subject:9c462f912a73 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/src/analytics_service/internal/functions/substreamanalytics/invoke_analytics_substream.py:49` "async def make_invoke_analytics_substream(" / `analyticsservice/src/analytics_service/internal/app/service.py:82` "return await make_invoke_analytics_substream(" / `analyticsservice/src/analytics_service/internal/app/service.py:87` "self.get_analyze_analytics_substream_substream()" — `subject:9c462f912a73 rule:dbc8eaff63e2`
- [x] SA-TEST-001 — ok — `analyticsservice/tests/functions/substreamanalytics/test_invoke_analytics_substream.py:49` "assert raised.value is failure" — "test_invoke_analytics_substream.py: updated, current; checks the forwarded value, the returned result, a missing dependency and that a failure keeps its cause." — `subject:bb96f688129a rule:0216d2d38799`
