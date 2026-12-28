# Review: ScheduledWorkflowPause

| Field | Value |
|-------|-------|
| Task | `task-automation.ScheduledWorkflowPause.md` |
| Subject | `automationservice/src/automation_service/internal/functions/automation/scheduled_workflow_pause.py` |
| Identity | `automationservice/python/automation/ScheduledWorkflowPause/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/src/automation_service/internal/functions/automation/scheduled_workflow_pause.py:40` "async def make_scheduled_workflow_pause(" / `automationservice/src/automation_service/internal/functions/automation/scheduled_workflow_pause.py:36` "class ScheduledWorkflowPauseDependencies:" / `automationservice/src/automation_service/internal/functions/automation/scheduled_workflow_pause.py:48` "return ScheduledWorkflowPause(" — `subject:d02c82b4aea2 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/src/automation_service/internal/functions/automation/scheduled_workflow_pause.py:40` "async def make_scheduled_workflow_pause(" / `automationservice/src/automation_service/internal/app/makers_generated.py:417` "make_scheduled_workflow_pause," / `automationservice/src/automation_service/internal/app/workflow_makers_generated.py:411` "make_scheduled_workflow_pause," — `subject:d02c82b4aea2 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/src/automation_service/internal/functions/automation/scheduled_workflow_pause.py:22` "return timedelta(milliseconds=duration_ms)" — "Nothing described is missing: the delay lasts the configured duration and follows configuration updates. Not mentioned: a failed delay is logged and its value is dropped." — `subject:dc6d8d84f4a9 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/tests/functions/automation/test_scheduled_workflow_pause.py:21` "assert logger.error.call_args.args[1].error_val() is failure" — "test_scheduled_workflow_pause.py: updated, current; checks the configured duration and that a failed delay drops the value and is logged with its cause; a running Workflow keeps its duration, so there is no reload case." — `subject:db1f6646316f rule:0216d2d38799`
