# Task: `LocalScheduleSource`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `schedule-source` |
| File | `automationservice/src/automation_service/internal/functions/cron/local_schedule_source.py` |
| Test | `automationservice/tests/functions/cron/test_local_schedule_source.py` |
| Service | `Automation Service` |


## Behaviour

Create a job message identifying the local scheduled firing.




## Stream types

## Checklist

- [x] Read `servicegen://semantics/local-scheduling` for the `schedule-source` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `automationservice/src/automation_service/internal/functions/cron/local_schedule_source.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `automationservice/tests/functions/cron/test_local_schedule_source.py`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/python/cron/LocalScheduleSource/source"` and record answers through the checker (task ledger `review-cron.LocalScheduleSource.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/submit_automation_jobs/task-cron.LocalScheduleSource.md — LocalScheduleSource — Python — done`