# Task 27/36: `ProcessWorkflowJob`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `map` |
| File | `automationservice/src/automation_service/internal/functions/automation/process_workflow_job.py` |
| Test | `automationservice/tests/functions/automation/test_process_workflow_job.py` |
| Service | `Automation Service` |


## Behaviour

Continue the Workflow as new once, then return its final result.




## Stream types

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `Python` section
- [x] Open `automationservice/src/automation_service/internal/functions/automation/process_workflow_job.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `automationservice/tests/functions/automation/test_process_workflow_job.py`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] automationservice/task27.md — ProcessWorkflowJob — Python — done`