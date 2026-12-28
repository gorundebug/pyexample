# Review: ProcessScheduledWorkflow

| Field | Value |
|-------|-------|
| Task | `task-automation.ProcessScheduledWorkflow.md` |
| Subject | `automationservice/src/automation_service/internal/functions/automation/process_scheduled_workflow.py` |
| Identity | `automationservice/python/automation/ProcessScheduledWorkflow/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/src/automation_service/internal/functions/automation/process_scheduled_workflow.py:26` "async def make_process_scheduled_workflow(" / `automationservice/src/automation_service/internal/functions/automation/process_scheduled_workflow.py:22` "class ProcessScheduledWorkflowDependencies:" / `automationservice/src/automation_service/internal/functions/automation/process_scheduled_workflow.py:34` "return ProcessScheduledWorkflow()" — `subject:3b36eb8d57fd rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/src/automation_service/internal/functions/automation/process_scheduled_workflow.py:26` "async def make_process_scheduled_workflow(" / `automationservice/src/automation_service/internal/app/makers_generated.py:382` "make_process_scheduled_workflow," / `automationservice/src/automation_service/internal/app/workflow_makers_generated.py:376` "make_process_scheduled_workflow," — `subject:3b36eb8d57fd rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/src/automation_service/internal/functions/automation/process_scheduled_workflow.py:19` "f\"workflow:processed:{value}\"" — "Nothing described is missing: the job is returned with the described prefix." — `subject:db7edcf7d775 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/tests/functions/automation/test_process_scheduled_workflow.py:13` "out.out.assert_awaited_once_with(\"" — "test_process_scheduled_workflow.py: unchanged and current; checks the exact emitted result." — `subject:17f4d318d2cc rule:0216d2d38799`
