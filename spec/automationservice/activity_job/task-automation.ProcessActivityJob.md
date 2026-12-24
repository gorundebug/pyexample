# Task: `ProcessActivityJob`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `map` |
| File | `automationservice/src/automation_service/internal/functions/automation/process_activity_job.py` |
| Test | `automationservice/tests/functions/automation/test_process_activity_job.py` |
| Service | `Automation Service` |


## Behaviour

Record Activity progress with DurableCallHeartbeat and return the processed job result.




## Stream types

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `map` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `automationservice/src/automation_service/internal/functions/automation/process_activity_job.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `automationservice/tests/functions/automation/test_process_activity_job.py`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/python/automation/ProcessActivityJob/operator"` and record answers through the checker (task ledger `review-automation.ProcessActivityJob.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/activity_job/task-automation.ProcessActivityJob.md — ProcessActivityJob — Python — done`