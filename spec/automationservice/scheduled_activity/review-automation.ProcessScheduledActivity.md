# Review: ProcessScheduledActivity

| Field | Value |
|-------|-------|
| Task | `task-automation.ProcessScheduledActivity.md` |
| Subject | `automationservice/src/automation_service/internal/functions/automation/process_scheduled_activity.py` |
| Identity | `automationservice/python/automation/ProcessScheduledActivity/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/src/automation_service/internal/functions/automation/process_scheduled_activity.py:30` "async def make_process_scheduled_activity(" / `automationservice/src/automation_service/internal/functions/automation/process_scheduled_activity.py:26` "class ProcessScheduledActivityDependencies:" / `automationservice/src/automation_service/internal/functions/automation/process_scheduled_activity.py:38` "return ProcessScheduledActivity()" — `subject:e81388daa39c rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/src/automation_service/internal/functions/automation/process_scheduled_activity.py:30` "async def make_process_scheduled_activity(" / `automationservice/src/automation_service/internal/app/makers_generated.py:375` "make_process_scheduled_activity," / `automationservice/src/automation_service/internal/app/workflow_makers_generated.py:369` "make_process_scheduled_activity," — `subject:e81388daa39c rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/src/automation_service/internal/functions/automation/process_scheduled_activity.py:22` "durable_call_heartbeat(f\"processing:{value}\")" / `automationservice/src/automation_service/internal/functions/automation/process_scheduled_activity.py:23` "f\"activity:processed:{value}\"" — "Nothing described is missing: the heartbeat value and the prefix are as described. Not mentioned: a failed heartbeat is reported by the runtime." — `subject:ba19edd61810 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/tests/functions/automation/test_process_scheduled_activity.py:23` "assert heartbeats == [\"processing:job-1\"]" — "test_process_scheduled_activity.py: unchanged and current; checks the heartbeat and the result." — `subject:740d9eeecee5 rule:0216d2d38799`
