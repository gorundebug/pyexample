# Task: `JoinOrderPaymentAnalytics`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `join` |
| File | `analyticsservice/src/analytics_service/internal/functions/joinanalytics/join_order_payment_analytics.py` |
| Test | `analyticsservice/tests/functions/joinanalytics/test_join_order_payment_analytics.py` |
| Service | `Analytics Service` |


## Behaviour

Join matching order and payment analytics events and emit their combined total.




## Stream types
- Output: `AnalyticsResult` — `analyticsservice/src/analytics_service/models/analytics_result.py`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `join` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `analyticsservice/src/analytics_service/internal/functions/joinanalytics/join_order_payment_analytics.py` and preserve its generated contract
- [x] Inspect output type `AnalyticsResult` in `analyticsservice/src/analytics_service/models/analytics_result.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/tests/functions/joinanalytics/test_join_order_payment_analytics.py`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/python/joinanalytics/JoinOrderPaymentAnalytics/operator"` and record answers through the checker (task ledger `review-joinanalytics.JoinOrderPaymentAnalytics.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/join_analytics/task-joinanalytics.JoinOrderPaymentAnalytics.md — JoinOrderPaymentAnalytics — Python — done`