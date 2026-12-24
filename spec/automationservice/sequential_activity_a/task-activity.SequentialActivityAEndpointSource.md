# Task: `SequentialActivityAEndpointSource`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `temporal-source` |
| File | `automationservice/src/automation_service/internal/functions/activity/sequential_activity_a_endpoint_source.py` |
| Test | `automationservice/tests/functions/activity/test_sequential_activity_a_endpoint_source.py` |
| Service | `Automation Service` |





## Stream types

## Checklist

- [x] Read `servicegen://semantics/temporal-orchestration` for the `temporal-source` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `automationservice/src/automation_service/internal/functions/activity/sequential_activity_a_endpoint_source.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `automationservice/tests/functions/activity/test_sequential_activity_a_endpoint_source.py`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/python/activity/SequentialActivityAEndpointSource/source"` and record answers through the checker (task ledger `review-activity.SequentialActivityAEndpointSource.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/sequential_activity_a/task-activity.SequentialActivityAEndpointSource.md — SequentialActivityAEndpointSource — Python — done`