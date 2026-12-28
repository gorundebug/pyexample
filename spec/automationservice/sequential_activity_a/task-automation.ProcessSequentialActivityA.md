# Task: `ProcessSequentialActivityA`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `map` |
| File | `automationservice/src/automation_service/internal/functions/automation/process_sequential_activity_a.py` |
| Test | `automationservice/tests/functions/automation/test_process_sequential_activity_a.py` |
| Service | `Automation Service` |


## Behaviour

Return the job prefixed with sequential:a: as the result of Activity A.




## Stream types

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `map` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `automationservice/src/automation_service/internal/functions/automation/process_sequential_activity_a.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `make lint`
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `automationservice/tests/functions/automation/test_process_sequential_activity_a.py`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/python/automation/ProcessSequentialActivityA/operator"` and record answers through the checker (task ledger `review-automation.ProcessSequentialActivityA.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/sequential_activity_a/task-automation.ProcessSequentialActivityA.md — ProcessSequentialActivityA — Python — done`