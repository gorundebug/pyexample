# Review: WorkflowJobEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-workflow.WorkflowJobEndpointSource.md` |
| Subject | `automationservice/src/automation_service/internal/functions/workflow/workflow_job_endpoint_source.py` |
| Identity | `automationservice/python/workflow/WorkflowJobEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/src/automation_service/internal/functions/workflow/workflow_job_endpoint_source.py:40` "async def make_workflow_job_endpoint_source(" / `automationservice/src/automation_service/internal/functions/workflow/workflow_job_endpoint_source.py:36` "class WorkflowJobEndpointSourceDependencies:" / `automationservice/src/automation_service/internal/functions/workflow/workflow_job_endpoint_source.py:48` "return WorkflowJobEndpointSource()" — `subject:1d834c38bc22 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/src/automation_service/internal/functions/workflow/workflow_job_endpoint_source.py:40` "async def make_workflow_job_endpoint_source(" / `automationservice/src/automation_service/internal/app/makers_generated.py:469` "make_workflow_job_endpoint_source," / `automationservice/src/automation_service/internal/app/workflow_makers_generated.py:463` "make_workflow_job_endpoint_source," — `subject:1d834c38bc22 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/src/automation_service/internal/functions/workflow/workflow_job_endpoint_source.py:24` "await sc.collect(value)" — "Nothing described is missing: the received job enters the graph unchanged and the runtime returns the result; the stream ID is chosen on the sending side." — `subject:0b209d9d051a rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/tests/functions/workflow/test_workflow_job_endpoint_source.py:19` "sc.collect.assert_awaited_once_with(\"job-1\")" — "test_workflow_job_endpoint_source.py: unchanged and current; checks that the job enters the graph unchanged." — `subject:fc0167f71c3f rule:0216d2d38799`
