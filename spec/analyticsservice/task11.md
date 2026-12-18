# Task 11/26: `HighValueAnalyticsSink`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `custom-sink` |
| File | `analyticsservice/src/analytics_service/internal/functions/endpoint/high_value_analytics_sink.py` |
| Test | `analyticsservice/tests/functions/endpoint/test_high_value_analytics_sink.py` |
| Service | `Analytics Service` |


## Behaviour

Validate analytics results routed to the high-value Case branch.




## Stream types
- Input: `AnalyticsResult` — `analyticsservice/src/analytics_service/models/analytics_result.py`
- Output: `AnalyticsResult` — `analyticsservice/src/analytics_service/models/analytics_result.py`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `Python` section
- [x] Open `analyticsservice/src/analytics_service/internal/functions/endpoint/high_value_analytics_sink.py` and preserve its generated contract
- [x] Inspect input type `AnalyticsResult` in `analyticsservice/src/analytics_service/models/analytics_result.py`
- [x] Inspect output type `AnalyticsResult` in `analyticsservice/src/analytics_service/models/analytics_result.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/tests/functions/endpoint/test_high_value_analytics_sink.py`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/task11.md — HighValueAnalyticsSink — Python — done`