# Task: `CycleAnalyticsInputSource`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `custom-source` |
| File | `analyticsservice/src/analytics_service/internal/functions/endpoint/cycle_analytics_input_source.py` |
| Test | `analyticsservice/tests/functions/endpoint/test_cycle_analytics_input_source.py` |
| Service | `Analytics Service` |


## Behaviour

Produce one deterministic analytics event that exercises the finite feedback cycle.




## Stream types
- Emits into graph: `AnalyticsEvent` — `analyticsservice/src/analytics_service/models/analytics_event.py`
- Receives graph result: `AnalyticsEvent` — `analyticsservice/src/analytics_service/models/analytics_event.py`

## Checklist

- [x] Read `servicegen://authoring/endpoint-handlers` for the `custom-source` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `analyticsservice/src/analytics_service/internal/functions/endpoint/cycle_analytics_input_source.py` and preserve its generated contract
- [x] Inspect emitted message type `AnalyticsEvent` in `analyticsservice/src/analytics_service/models/analytics_event.py`
- [x] Inspect graph result type `AnalyticsEvent` in `analyticsservice/src/analytics_service/models/analytics_event.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/tests/functions/endpoint/test_cycle_analytics_input_source.py`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/python/endpoint/CycleAnalyticsInputSource/source"` and record answers through the checker (task ledger `review-endpoint.CycleAnalyticsInputSource.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/cycle_analytics/task-endpoint.CycleAnalyticsInputSource.md — CycleAnalyticsInputSource — Python — done`