# Review: TemporalActivityScheduleSource

| Field | Value |
|-------|-------|
| Task | `task-activity.TemporalActivityScheduleSource.md` |
| Subject | `automationservice/src/automation_service/internal/functions/activity/temporal_activity_schedule_source.py` |
| Identity | `automationservice/python/activity/TemporalActivityScheduleSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/src/automation_service/internal/functions/activity/temporal_activity_schedule_source.py:46` "async def make_temporal_activity_schedule_source(" / `automationservice/src/automation_service/internal/functions/activity/temporal_activity_schedule_source.py:42` "class TemporalActivityScheduleSourceDependencies:" / `automationservice/src/automation_service/internal/functions/activity/temporal_activity_schedule_source.py:54` "return TemporalActivityScheduleSource()" — `subject:03323869af12 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/src/automation_service/internal/functions/activity/temporal_activity_schedule_source.py:46` "async def make_temporal_activity_schedule_source(" / `automationservice/src/automation_service/internal/app/makers_generated.py:305` "make_temporal_activity_schedule_source," / `automationservice/src/automation_service/internal/app/workflow_makers_generated.py:299` "make_temporal_activity_schedule_source," — `subject:03323869af12 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/src/automation_service/internal/functions/activity/temporal_activity_schedule_source.py:29` "durable_call_heartbeat(f\"scheduled:{trigger.trigger_id}\")" / `automationservice/src/automation_service/internal/functions/activity/temporal_activity_schedule_source.py:30` "f\"scheduled-activity:{trigger.schedule_id}:{trigger.trigger_id}\"" — "Nothing described is missing: the heartbeat and the three parts of the message match. Not mentioned: a failed heartbeat stops the job with its cause." — `subject:c39f0e9e17a7 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/tests/functions/activity/test_temporal_activity_schedule_source.py:32` "assert heartbeats == [\"scheduled:trigger-1\"]" — "test_temporal_activity_schedule_source.py: updated, current; checks the heartbeat and the exact message." — `subject:3dbadaf6cf9a rule:0216d2d38799`
