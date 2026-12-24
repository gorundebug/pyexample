# Task: `ProcessScheduledWorkflow`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `map` |
| File | `automationservice/src/automation_service/internal/functions/automation/process_scheduled_workflow.py` |
| Test | `automationservice/tests/functions/automation/test_process_scheduled_workflow.py` |
| Service | `Automation Service` |


## Behaviour

Return the visible result of one scheduled Workflow execution.




## Stream types

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `map` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `automationservice/src/automation_service/internal/functions/automation/process_scheduled_workflow.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `automationservice/tests/functions/automation/test_process_scheduled_workflow.py`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/python/automation/ProcessScheduledWorkflow/operator"` and record answers through the checker (task ledger `review-automation.ProcessScheduledWorkflow.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/scheduled_workflow/task-automation.ProcessScheduledWorkflow.md — ProcessScheduledWorkflow — Python — done`