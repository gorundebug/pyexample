# Task: `AnalyticsScheduleSource`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `schedule-source` |
| File | `analyticsservice/src/analytics_service/internal/functions/cron/analytics_schedule_source.py` |
| Test | `analyticsservice/tests/functions/cron/test_analytics_schedule_source.py` |
| Service | `Analytics Service` |


## Behaviour

Create an analytics job message identifying the local scheduled firing.




## Stream types

## Checklist

- [x] Read `servicegen://semantics/local-scheduling` for the `schedule-source` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `analyticsservice/src/analytics_service/internal/functions/cron/analytics_schedule_source.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/tests/functions/cron/test_analytics_schedule_source.py`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/python/cron/AnalyticsScheduleSource/source"` and record answers through the checker (task ledger `review-cron.AnalyticsScheduleSource.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/analytics_schedule/task-cron.AnalyticsScheduleSource.md — AnalyticsScheduleSource — Python — done`