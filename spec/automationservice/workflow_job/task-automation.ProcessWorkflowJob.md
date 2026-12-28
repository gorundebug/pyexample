# Task: `ProcessWorkflowJob`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `map` |
| File | `automationservice/src/automation_service/internal/functions/automation/process_workflow_job.py` |
| Test | `automationservice/tests/functions/automation/test_process_workflow_job.py` |
| Service | `Automation Service` |


## Behaviour

Continue the Workflow as new once with the job prefixed with continued: and then return the job without this prefix, prefixed with workflow:processed:




## Stream types

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `map` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `automationservice/src/automation_service/internal/functions/automation/process_workflow_job.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `make lint`
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `automationservice/tests/functions/automation/test_process_workflow_job.py`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/python/automation/ProcessWorkflowJob/operator"` and record answers through the checker (task ledger `review-automation.ProcessWorkflowJob.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/workflow_job/task-automation.ProcessWorkflowJob.md — ProcessWorkflowJob — Python — done`