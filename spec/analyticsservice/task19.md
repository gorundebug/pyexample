# Task 19/26: `KeyPaymentsForJoin`

> Rules: [`spec/rules.md`](../rules.md)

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

- [x] Read [`spec/rules.md`](../rules.md), especially the `Python` section
- [x] Open `analyticsservice/src/analytics_service/internal/functions/joinanalytics/key_payments_for_join.py` and preserve its generated contract
- [x] Inspect input type `AnalyticsEvent` in `analyticsservice/src/analytics_service/models/analytics_event.py`
- [x] Inspect output type `AnalyticsEvent` in `analyticsservice/src/analytics_service/models/analytics_event.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/tests/functions/joinanalytics/test_key_payments_for_join.py`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/task19.md — KeyPaymentsForJoin — Python — done`