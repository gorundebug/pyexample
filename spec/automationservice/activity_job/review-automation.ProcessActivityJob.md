# Review: ProcessActivityJob

| Field | Value |
|-------|-------|
| Task | `task-automation.ProcessActivityJob.md` |
| Subject | `automationservice/src/automation_service/internal/functions/automation/process_activity_job.py` |
| Identity | `automationservice/python/automation/ProcessActivityJob/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/src/automation_service/internal/functions/automation/process_activity_job.py:30` "async def make_process_activity_job(" / `automationservice/src/automation_service/internal/functions/automation/process_activity_job.py:26` "class ProcessActivityJobDependencies:" / `automationservice/src/automation_service/internal/functions/automation/process_activity_job.py:38` "return ProcessActivityJob()" — `subject:8a499de94c09 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/src/automation_service/internal/functions/automation/process_activity_job.py:30` "async def make_process_activity_job(" / `automationservice/src/automation_service/internal/app/makers_generated.py:347` "make_process_activity_job," / `automationservice/src/automation_service/internal/app/workflow_makers_generated.py:341` "make_process_activity_job," — `subject:8a499de94c09 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/src/automation_service/internal/functions/automation/process_activity_job.py:22` "durable_call_heartbeat(f\"processing:{value}\")" / `automationservice/src/automation_service/internal/functions/automation/process_activity_job.py:23` "f\"activity:processed:{value}\"" — "Nothing described is missing: the heartbeat value and the prefix are as described. Not mentioned: a failed heartbeat is reported by the runtime." — `subject:351b613b41bb rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/tests/functions/automation/test_process_activity_job.py:30` "assert heartbeats == [\"processing:job-1\"]" — "test_process_activity_job.py: unchanged and current; checks the heartbeat and the result." — `subject:dfb9b89470ec rule:0216d2d38799`
