# Task 13/36: `TemporalActivityScheduleSource`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `schedule-source` |
| File | `automationservice/src/automation_service/internal/functions/activity/temporal_activity_schedule_source.py` |
| Test | `automationservice/tests/functions/activity/test_temporal_activity_schedule_source.py` |
| Service | `Automation Service` |


## Behaviour

Create an Activity job message identifying the durable scheduled firing.




## Stream types

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `Python` section
- [x] Open `automationservice/src/automation_service/internal/functions/activity/temporal_activity_schedule_source.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `automationservice/tests/functions/activity/test_temporal_activity_schedule_source.py`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] automationservice/task13.md — TemporalActivityScheduleSource — Python — done`