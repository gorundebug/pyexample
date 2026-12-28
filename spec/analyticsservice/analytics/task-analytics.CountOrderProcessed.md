# Task: `CountOrderProcessed`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `process` |
| File | `analyticsservice/src/analytics_service/internal/functions/analytics/count_order_processed.py` |
| Test | `analyticsservice/tests/functions/analytics/test_count_order_processed.py` |
| Service | `Analytics Service` |


## Behaviour

Count successful and unsuccessful order result events using the event ID to recognize redelivery, then return every event unchanged for acknowledgement.




## Stream types
- Input: `OrderProcessed` — `model_python/src/model/models/order_processed.py`
- Output: `OrderProcessed` — `model_python/src/model/models/order_processed.py`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `process` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `analyticsservice/src/analytics_service/internal/functions/analytics/count_order_processed.py` and preserve its generated contract
- [x] Inspect input type `OrderProcessed` in `model_python/src/model/models/order_processed.py`
- [x] Inspect output type `OrderProcessed` in `model_python/src/model/models/order_processed.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `make lint`
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `analyticsservice/tests/functions/analytics/test_count_order_processed.py`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/python/analytics/CountOrderProcessed/operator"` and record answers through the checker (task ledger `review-analytics.CountOrderProcessed.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/analytics/task-analytics.CountOrderProcessed.md — CountOrderProcessed — Python — done`