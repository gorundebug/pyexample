# Task: `KeyPaymentsForJoin`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `keyBy` |
| File | `analyticsservice/src/analytics_service/internal/functions/joinanalytics/key_payments_for_join.py` |
| Test | `analyticsservice/tests/functions/joinanalytics/test_key_payments_for_join.py` |
| Service | `Analytics Service` |


## Behaviour

Key the payment analytics event by correlation key.




## Stream types
- Input: `AnalyticsEvent` — `analyticsservice/src/analytics_service/models/analytics_event.py`
- Output: `AnalyticsEvent` — `analyticsservice/src/analytics_service/models/analytics_event.py`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `keyBy` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `analyticsservice/src/analytics_service/internal/functions/joinanalytics/key_payments_for_join.py` and preserve its generated contract
- [x] Inspect input type `AnalyticsEvent` in `analyticsservice/src/analytics_service/models/analytics_event.py`
- [x] Inspect output type `AnalyticsEvent` in `analyticsservice/src/analytics_service/models/analytics_event.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `make lint`
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `analyticsservice/tests/functions/joinanalytics/test_key_payments_for_join.py`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/python/joinanalytics/KeyPaymentsForJoin/operator"` and record answers through the checker (task ledger `review-joinanalytics.KeyPaymentsForJoin.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/join_analytics/task-joinanalytics.KeyPaymentsForJoin.md — KeyPaymentsForJoin — Python — done`