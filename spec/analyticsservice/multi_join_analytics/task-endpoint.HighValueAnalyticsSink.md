# Task: `HighValueAnalyticsSink`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `custom-sink` |
| File | `analyticsservice/src/analytics_service/internal/functions/endpoint/high_value_analytics_sink.py` |
| Test | `analyticsservice/tests/functions/endpoint/test_high_value_analytics_sink.py` |
| Service | `Analytics Service` |


## Behaviour

Accept only the multi-way join result with key high-value and total 60; return an error for any other result.




## Stream types
- Input: `AnalyticsResult` — `analyticsservice/src/analytics_service/models/analytics_result.py`
- Output: `AnalyticsResult` — `analyticsservice/src/analytics_service/models/analytics_result.py`

## Checklist

- [x] Read `servicegen://authoring/endpoint-handlers` for the `custom-sink` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `analyticsservice/src/analytics_service/internal/functions/endpoint/high_value_analytics_sink.py` and preserve its generated contract
- [x] Inspect input type `AnalyticsResult` in `analyticsservice/src/analytics_service/models/analytics_result.py`
- [x] Inspect output type `AnalyticsResult` in `analyticsservice/src/analytics_service/models/analytics_result.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `make lint`
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `analyticsservice/tests/functions/endpoint/test_high_value_analytics_sink.py`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/python/endpoint/HighValueAnalyticsSink/sink"` and record answers through the checker (task ledger `review-endpoint.HighValueAnalyticsSink.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/multi_join_analytics/task-endpoint.HighValueAnalyticsSink.md — HighValueAnalyticsSink — Python — done`