# Review: ActivityJobEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-activity.ActivityJobEndpointSource.md` |
| Subject | `automationservice/src/automation_service/internal/functions/activity/activity_job_endpoint_source.py` |
| Identity | `automationservice/python/activity/ActivityJobEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/src/automation_service/internal/functions/activity/activity_job_endpoint_source.py:40` "async def make_activity_job_endpoint_source(" / `automationservice/src/automation_service/internal/functions/activity/activity_job_endpoint_source.py:36` "class ActivityJobEndpointSourceDependencies:" / `automationservice/src/automation_service/internal/functions/activity/activity_job_endpoint_source.py:48` "return ActivityJobEndpointSource()" — `subject:ba81983c2120 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/src/automation_service/internal/functions/activity/activity_job_endpoint_source.py:40` "async def make_activity_job_endpoint_source(" / `automationservice/src/automation_service/internal/app/makers_generated.py:217` "make_activity_job_endpoint_source," / `automationservice/src/automation_service/internal/app/workflow_makers_generated.py:211` "make_activity_job_endpoint_source," — `subject:ba81983c2120 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/src/automation_service/internal/functions/activity/activity_job_endpoint_source.py:24` "await sc.collect(value)" — "Nothing described is missing: the received job enters the graph unchanged and the runtime returns the result; the stream ID is chosen on the sending side." — `subject:0be3ecf04056 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/tests/functions/activity/test_activity_job_endpoint_source.py:19` "sc.collect.assert_awaited_once_with(\"job-1\")" — "test_activity_job_endpoint_source.py: unchanged and current; checks that the job enters the graph unchanged." — `subject:2cc829d5feaa rule:0216d2d38799`
