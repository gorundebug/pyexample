# Review: AnalyticsScheduleSource

| Field | Value |
|-------|-------|
| Task | `task-cron.AnalyticsScheduleSource.md` |
| Subject | `analyticsservice/src/analytics_service/internal/functions/cron/analytics_schedule_source.py` |
| Identity | `analyticsservice/python/cron/AnalyticsScheduleSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/src/analytics_service/internal/functions/cron/analytics_schedule_source.py:43` "async def make_analytics_schedule_source(" / `analyticsservice/src/analytics_service/internal/functions/cron/analytics_schedule_source.py:39` "class AnalyticsScheduleSourceDependencies:" / `analyticsservice/src/analytics_service/internal/functions/cron/analytics_schedule_source.py:51` "return AnalyticsScheduleSource()" — `subject:af55859fde79 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/src/analytics_service/internal/functions/cron/analytics_schedule_source.py:43` "async def make_analytics_schedule_source(" / `analyticsservice/src/analytics_service/internal/app/makers_generated.py:173` "make_analytics_schedule_source," — `subject:af55859fde79 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/src/analytics_service/internal/functions/cron/analytics_schedule_source.py:27` "f\"analytics:{trigger.schedule_id}:{trigger.trigger_id}\"" — "Nothing described is missing: the three parts are joined by colons." — `subject:a401313aee51 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/tests/functions/cron/test_analytics_schedule_source.py:23` "assert collected == [" — "test_analytics_schedule_source.py: unchanged and current; checks the exact message." — `subject:b71f873655fe rule:0216d2d38799`
