# Task: `KeyShipmentsForMultiJoin`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `keyBy` |
| File | `analyticsservice/src/analytics_service/internal/functions/multijoinanalytics/key_shipments_for_multi_join.py` |
| Test | `analyticsservice/tests/functions/multijoinanalytics/test_key_shipments_for_multi_join.py` |
| Service | `Analytics Service` |


## Behaviour

Key the shipment analytics event for the multi-way join.




## Stream types
- Input: `AnalyticsEvent` — `analyticsservice/src/analytics_service/models/analytics_event.py`
- Output: `AnalyticsEvent` — `analyticsservice/src/analytics_service/models/analytics_event.py`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `keyBy` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `analyticsservice/src/analytics_service/internal/functions/multijoinanalytics/key_shipments_for_multi_join.py` and preserve its generated contract
- [x] Inspect input type `AnalyticsEvent` in `analyticsservice/src/analytics_service/models/analytics_event.py`
- [x] Inspect output type `AnalyticsEvent` in `analyticsservice/src/analytics_service/models/analytics_event.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/tests/functions/multijoinanalytics/test_key_shipments_for_multi_join.py`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/python/multijoinanalytics/KeyShipmentsForMultiJoin/operator"` and record answers through the checker (task ledger `review-multijoinanalytics.KeyShipmentsForMultiJoin.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/multi_join_analytics/task-multijoinanalytics.KeyShipmentsForMultiJoin.md — KeyShipmentsForMultiJoin — Python — done`