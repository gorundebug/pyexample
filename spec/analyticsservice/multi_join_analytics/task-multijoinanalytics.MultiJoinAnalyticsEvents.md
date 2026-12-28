# Task: `MultiJoinAnalyticsEvents`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `multiJoin` |
| File | `analyticsservice/src/analytics_service/internal/functions/multijoinanalytics/multi_join_analytics_events.py` |
| Test | `analyticsservice/tests/functions/multijoinanalytics/test_multi_join_analytics_events.py` |
| Service | `Analytics Service` |


## Behaviour

Combine matching order, payment, and shipment analytics events.




## Stream types
- Output: `AnalyticsResult` — `analyticsservice/src/analytics_service/models/analytics_result.py`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `multiJoin` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `analyticsservice/src/analytics_service/internal/functions/multijoinanalytics/multi_join_analytics_events.py` and preserve its generated contract
- [x] Inspect output type `AnalyticsResult` in `analyticsservice/src/analytics_service/models/analytics_result.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `make lint`
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `analyticsservice/tests/functions/multijoinanalytics/test_multi_join_analytics_events.py`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/python/multijoinanalytics/MultiJoinAnalyticsEvents/operator"` and record answers through the checker (task ledger `review-multijoinanalytics.MultiJoinAnalyticsEvents.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/multi_join_analytics/task-multijoinanalytics.MultiJoinAnalyticsEvents.md — MultiJoinAnalyticsEvents — Python — done`