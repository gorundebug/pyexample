# Review: ScheduledActivityPause

| Field | Value |
|-------|-------|
| Task | `task-automation.ScheduledActivityPause.md` |
| Subject | `automationservice/src/automation_service/internal/functions/automation/scheduled_activity_pause.py` |
| Identity | `automationservice/python/automation/ScheduledActivityPause/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/src/automation_service/internal/functions/automation/scheduled_activity_pause.py:38` "async def make_scheduled_activity_pause(" / `automationservice/src/automation_service/internal/functions/automation/scheduled_activity_pause.py:34` "class ScheduledActivityPauseDependencies:" / `automationservice/src/automation_service/internal/functions/automation/scheduled_activity_pause.py:51` "return DelayStreamConfig(config).duration" — `subject:b63a3e4cf577 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/src/automation_service/internal/functions/automation/scheduled_activity_pause.py:38` "async def make_scheduled_activity_pause(" / `automationservice/src/automation_service/internal/app/makers_generated.py:194` "return await maker(ctx, config, environment, None)" / `automationservice/src/automation_service/internal/app/makers_generated.py:339` "make_scheduled_activity_pause," / `automationservice/src/automation_service/internal/app/workflow_makers_generated.py:188` "return await maker(ctx, config, environment, None)" / `automationservice/src/automation_service/internal/app/workflow_makers_generated.py:335` "make_scheduled_activity_pause," — `subject:b63a3e4cf577 rule:dbc8eaff63e2`
- [x] SA-CONFIG-002 — ok — `automationservice/src/automation_service/internal/functions/automation/scheduled_activity_pause.py:53` "def verify(snapshot: ServiceAppConfig) -> Exception | None:" / `automationservice/src/automation_service/internal/functions/automation/scheduled_activity_pause.py:61` "result.duration_ms = parse(snapshot)  # Unexpected failure propagates as a contract violation." — `subject:7a9cc198572c rule:ed0acfa3f233`
