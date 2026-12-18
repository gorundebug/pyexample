# Task 28/36: `ScheduledActivityPause`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `delay` |
| File | `automationservice/src/automation_service/internal/functions/automation/scheduled_activity_pause.py` |
| Test | `automationservice/tests/functions/automation/test_scheduled_activity_pause.py` |
| Service | `Automation Service` |


## Behaviour

Apply the ordinary local Delay inside an Activity started by Temporal Schedule.




## Stream types

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `Python` section
- [x] Open `automationservice/src/automation_service/internal/functions/automation/scheduled_activity_pause.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `automationservice/tests/functions/automation/test_scheduled_activity_pause.py`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] automationservice/task28.md — ScheduledActivityPause — Python — done`