# Task 2/26: `AnalyticsScheduleSource`

> Rules: [`spec/rules.md`](../rules.md)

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

- [x] Read [`spec/rules.md`](../rules.md), especially the `Python` section
- [x] Open `analyticsservice/src/analytics_service/internal/functions/cron/analytics_schedule_source.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/tests/functions/cron/test_analytics_schedule_source.py`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/task2.md — AnalyticsScheduleSource — Python — done`