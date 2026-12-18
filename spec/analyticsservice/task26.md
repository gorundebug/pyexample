# Task 26/26: `InvokeAnalyticsSubstream`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `map` |
| File | `analyticsservice/src/analytics_service/internal/functions/substreamanalytics/invoke_analytics_substream.py` |
| Test | `analyticsservice/tests/functions/substreamanalytics/test_invoke_analytics_substream.py` |
| Service | `Analytics Service` |


## Behaviour

Invoke the service-local analytics SubStream and emit its returned result.




## Stream types
- Input: `AnalyticsEvent` — `analyticsservice/src/analytics_service/models/analytics_event.py`
- Output: `AnalyticsResult` — `analyticsservice/src/analytics_service/models/analytics_result.py`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `Python` section
- [x] Open `analyticsservice/src/analytics_service/internal/functions/substreamanalytics/invoke_analytics_substream.py` and preserve its generated contract
- [x] Inspect input type `AnalyticsEvent` in `analyticsservice/src/analytics_service/models/analytics_event.py`
- [x] Inspect output type `AnalyticsResult` in `analyticsservice/src/analytics_service/models/analytics_result.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/tests/functions/substreamanalytics/test_invoke_analytics_substream.py`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/task26.md — InvokeAnalyticsSubstream — Python — done`