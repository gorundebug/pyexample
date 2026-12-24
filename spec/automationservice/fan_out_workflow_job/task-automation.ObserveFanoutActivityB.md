# Task: `ObserveFanoutActivityB`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `map` |
| File | `automationservice/src/automation_service/internal/functions/automation/observe_fanout_activity_b.py` |
| Test | `automationservice/tests/functions/automation/test_observe_fanout_activity_b.py` |
| Service | `Automation Service` |


## Behaviour

Observe the typed result returned by the Activity B fan-out branch.




## Stream types

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `map` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `automationservice/src/automation_service/internal/functions/automation/observe_fanout_activity_b.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `automationservice/tests/functions/automation/test_observe_fanout_activity_b.py`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/python/automation/ObserveFanoutActivityB/operator"` and record answers through the checker (task ledger `review-automation.ObserveFanoutActivityB.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/fan_out_workflow_job/task-automation.ObserveFanoutActivityB.md — ObserveFanoutActivityB — Python — done`