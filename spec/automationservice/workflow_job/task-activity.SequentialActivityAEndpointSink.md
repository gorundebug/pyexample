# Task: `SequentialActivityAEndpointSink`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `temporal-sink` |
| File | `automationservice/src/automation_service/internal/functions/activity/sequential_activity_a_endpoint_sink.py` |
| Test | `automationservice/tests/functions/activity/test_sequential_activity_a_endpoint_sink.py` |
| Service | `Automation Service` |





## Stream types

## Checklist

- [x] Read `servicegen://semantics/temporal-orchestration` for the `temporal-sink` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `automationservice/src/automation_service/internal/functions/activity/sequential_activity_a_endpoint_sink.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `automationservice/tests/functions/activity/test_sequential_activity_a_endpoint_sink.py`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/python/activity/SequentialActivityAEndpointSink/sink"` and record answers through the checker (task ledger `review-activity.SequentialActivityAEndpointSink.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/workflow_job/task-activity.SequentialActivityAEndpointSink.md — SequentialActivityAEndpointSink — Python — done`