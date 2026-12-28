# Review: SequentialActivityBEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-activity.SequentialActivityBEndpointSource.md` |
| Subject | `automationservice/src/automation_service/internal/functions/activity/sequential_activity_b_endpoint_source.py` |
| Identity | `automationservice/python/activity/SequentialActivityBEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/src/automation_service/internal/functions/activity/sequential_activity_b_endpoint_source.py:40` "async def make_sequential_activity_b_endpoint_source(" / `automationservice/src/automation_service/internal/functions/activity/sequential_activity_b_endpoint_source.py:36` "class SequentialActivityBEndpointSourceDependencies:" / `automationservice/src/automation_service/internal/functions/activity/sequential_activity_b_endpoint_source.py:48` "return SequentialActivityBEndpointSource()" — `subject:bfb988b31e96 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/src/automation_service/internal/functions/activity/sequential_activity_b_endpoint_source.py:40` "async def make_sequential_activity_b_endpoint_source(" / `automationservice/src/automation_service/internal/app/makers_generated.py:297` "make_sequential_activity_b_endpoint_source," / `automationservice/src/automation_service/internal/app/workflow_makers_generated.py:291` "make_sequential_activity_b_endpoint_source," — `subject:bfb988b31e96 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/src/automation_service/internal/functions/activity/sequential_activity_b_endpoint_source.py:24` "await sc.collect(value)" — "Nothing described is missing: the received job enters the graph unchanged and the runtime returns the result; the stream ID is chosen on the sending side." — `subject:42c1b42d0ad5 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/tests/functions/activity/test_sequential_activity_b_endpoint_source.py:19` "sc.collect.assert_awaited_once_with(\"job-1\")" — "test_sequential_activity_b_endpoint_source.py: unchanged and current; checks that the job enters the graph unchanged." — `subject:dd947e016c98 rule:0216d2d38799`
