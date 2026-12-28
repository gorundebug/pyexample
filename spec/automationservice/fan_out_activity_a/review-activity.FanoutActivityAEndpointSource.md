# Review: FanoutActivityAEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-activity.FanoutActivityAEndpointSource.md` |
| Subject | `automationservice/src/automation_service/internal/functions/activity/fanout_activity_a_endpoint_source.py` |
| Identity | `automationservice/python/activity/FanoutActivityAEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/src/automation_service/internal/functions/activity/fanout_activity_a_endpoint_source.py:40` "async def make_fanout_activity_a_endpoint_source(" / `automationservice/src/automation_service/internal/functions/activity/fanout_activity_a_endpoint_source.py:36` "class FanoutActivityAEndpointSourceDependencies:" / `automationservice/src/automation_service/internal/functions/activity/fanout_activity_a_endpoint_source.py:48` "return FanoutActivityAEndpointSource()" — `subject:02b9735714f2 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/src/automation_service/internal/functions/activity/fanout_activity_a_endpoint_source.py:40` "async def make_fanout_activity_a_endpoint_source(" / `automationservice/src/automation_service/internal/app/makers_generated.py:233` "make_fanout_activity_a_endpoint_source," / `automationservice/src/automation_service/internal/app/workflow_makers_generated.py:227` "make_fanout_activity_a_endpoint_source," — `subject:02b9735714f2 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/src/automation_service/internal/functions/activity/fanout_activity_a_endpoint_source.py:24` "await sc.collect(value)" — "Nothing described is missing: the received job enters the graph unchanged and the runtime returns the result; the stream ID is chosen on the sending side." — `subject:ce1e38d07251 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/tests/functions/activity/test_fanout_activity_a_endpoint_source.py:19` "sc.collect.assert_awaited_once_with(\"job-1\")" — "test_fanout_activity_a_endpoint_source.py: unchanged and current; checks that the job enters the graph unchanged." — `subject:24f3955573ad rule:0216d2d38799`
