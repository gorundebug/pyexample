# Task: `CompleteCycleAnalytics`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `filter` |
| File | `analyticsservice/src/analytics_service/internal/functions/cycleanalytics/complete_cycle_analytics.py` |
| Test | `analyticsservice/tests/functions/cycleanalytics/test_complete_cycle_analytics.py` |
| Service | `Analytics Service` |


## Behaviour

Keep the terminal analytics event once its cycle counter reaches three.




## Stream types
- Input: `AnalyticsEvent` — `analyticsservice/src/analytics_service/models/analytics_event.py`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `filter` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `analyticsservice/src/analytics_service/internal/functions/cycleanalytics/complete_cycle_analytics.py` and preserve its generated contract
- [x] Inspect input type `AnalyticsEvent` in `analyticsservice/src/analytics_service/models/analytics_event.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/tests/functions/cycleanalytics/test_complete_cycle_analytics.py`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/python/cycleanalytics/CompleteCycleAnalytics/operator"` and record answers through the checker (task ledger `review-cycleanalytics.CompleteCycleAnalytics.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/cycle_analytics/task-cycleanalytics.CompleteCycleAnalytics.md — CompleteCycleAnalytics — Python — done`