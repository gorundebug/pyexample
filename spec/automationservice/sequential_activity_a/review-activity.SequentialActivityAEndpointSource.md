# Review: SequentialActivityAEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-activity.SequentialActivityAEndpointSource.md` |
| Subject | `automationservice/src/automation_service/internal/functions/activity/sequential_activity_a_endpoint_source.py` |
| Identity | `automationservice/python/activity/SequentialActivityAEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/src/automation_service/internal/functions/activity/sequential_activity_a_endpoint_source.py:40` "async def make_sequential_activity_a_endpoint_source(" / `automationservice/src/automation_service/internal/functions/activity/sequential_activity_a_endpoint_source.py:36` "class SequentialActivityAEndpointSourceDependencies:" / `automationservice/src/automation_service/internal/functions/activity/sequential_activity_a_endpoint_source.py:48` "return SequentialActivityAEndpointSource()" — `subject:0a6a145e8377 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/src/automation_service/internal/functions/activity/sequential_activity_a_endpoint_source.py:40` "async def make_sequential_activity_a_endpoint_source(" / `automationservice/src/automation_service/internal/app/makers_generated.py:281` "make_sequential_activity_a_endpoint_source," / `automationservice/src/automation_service/internal/app/workflow_makers_generated.py:275` "make_sequential_activity_a_endpoint_source," — `subject:0a6a145e8377 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/src/automation_service/internal/functions/activity/sequential_activity_a_endpoint_source.py:24` "await sc.collect(value)" — "Nothing described is missing: the received job enters the graph unchanged and the runtime returns the result; the stream ID is chosen on the sending side." — `subject:a27a799516c8 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/tests/functions/activity/test_sequential_activity_a_endpoint_source.py:19` "sc.collect.assert_awaited_once_with(\"job-1\")" — "test_sequential_activity_a_endpoint_source.py: unchanged and current; checks that the job enters the graph unchanged." — `subject:2757a3e64f3c rule:0216d2d38799`
