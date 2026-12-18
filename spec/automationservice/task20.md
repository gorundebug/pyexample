# Task 20/36: `ProcessFanoutActivityA`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `map` |
| File | `automationservice/src/automation_service/internal/functions/automation/process_fanout_activity_a.py` |
| Test | `automationservice/tests/functions/automation/test_process_fanout_activity_a.py` |
| Service | `Automation Service` |


## Behaviour

Return Activity A's typed result before the Workflow Split.




## Stream types

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `Python` section
- [x] Open `automationservice/src/automation_service/internal/functions/automation/process_fanout_activity_a.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `automationservice/tests/functions/automation/test_process_fanout_activity_a.py`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] automationservice/task20.md — ProcessFanoutActivityA — Python — done`