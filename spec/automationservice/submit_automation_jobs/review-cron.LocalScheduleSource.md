# Review: LocalScheduleSource

| Field | Value |
|-------|-------|
| Task | `task-cron.LocalScheduleSource.md` |
| Subject | `automationservice/src/automation_service/internal/functions/cron/local_schedule_source.py` |
| Identity | `automationservice/python/cron/LocalScheduleSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/src/automation_service/internal/functions/cron/local_schedule_source.py:43` "async def make_local_schedule_source(" / `automationservice/src/automation_service/internal/functions/cron/local_schedule_source.py:39` "class LocalScheduleSourceDependencies:" / `automationservice/src/automation_service/internal/functions/cron/local_schedule_source.py:51` "return LocalScheduleSource()" — `subject:24c91f9c119a rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/src/automation_service/internal/functions/cron/local_schedule_source.py:43` "async def make_local_schedule_source(" / `automationservice/src/automation_service/internal/app/makers_generated.py:431` "make_local_schedule_source," / `automationservice/src/automation_service/internal/app/workflow_makers_generated.py:425` "make_local_schedule_source," — `subject:24c91f9c119a rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/src/automation_service/internal/functions/cron/local_schedule_source.py:27` "f\"local:{trigger.schedule_id}:{trigger.trigger_id}\"" — "Nothing described is missing: the word local, the schedule ID and the trigger ID are joined by colons." — `subject:840962a6ae3c rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/tests/functions/cron/test_local_schedule_source.py:25` "assert collected == [" — "test_local_schedule_source.py: unchanged and current; checks the exact message." — `subject:0f27b61fe8df rule:0216d2d38799`
