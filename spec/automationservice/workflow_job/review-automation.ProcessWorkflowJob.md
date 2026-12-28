# Review: ProcessWorkflowJob

| Field | Value |
|-------|-------|
| Task | `task-automation.ProcessWorkflowJob.md` |
| Subject | `automationservice/src/automation_service/internal/functions/automation/process_workflow_job.py` |
| Identity | `automationservice/python/automation/ProcessWorkflowJob/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/src/automation_service/internal/functions/automation/process_workflow_job.py:32` "async def make_process_workflow_job(" / `automationservice/src/automation_service/internal/functions/automation/process_workflow_job.py:28` "class ProcessWorkflowJobDependencies:" / `automationservice/src/automation_service/internal/functions/automation/process_workflow_job.py:40` "return ProcessWorkflowJob()" — `subject:267fc09fb7b4 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/src/automation_service/internal/functions/automation/process_workflow_job.py:32` "async def make_process_workflow_job(" / `automationservice/src/automation_service/internal/app/makers_generated.py:403` "make_process_workflow_job," / `automationservice/src/automation_service/internal/app/workflow_makers_generated.py:397` "make_process_workflow_job," — `subject:267fc09fb7b4 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/src/automation_service/internal/functions/automation/process_workflow_job.py:24` "temporal_continue_as_new(f\"{continued_prefix}{value}\")" / `automationservice/src/automation_service/internal/functions/automation/process_workflow_job.py:25` "value.replace(continued_prefix, '', 1)" — "Nothing described is missing: one continuation with the prefix, then the result without it." — `subject:a68c74dbc8c0 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/tests/functions/automation/test_process_workflow_job.py:34` "assert request.next_input == \"continued:job-1\"" — "test_process_workflow_job.py: unchanged and current; checks one continuation and the final result without its prefix." — `subject:f0d7f058e84d rule:0216d2d38799`
