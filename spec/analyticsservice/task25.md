# Task 25/26: `BuildSubstreamAnalyticsResult`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `map` |
| File | `analyticsservice/src/analytics_service/internal/functions/substreamanalytics/build_substream_analytics_result.py` |
| Test | `analyticsservice/tests/functions/substreamanalytics/test_build_substream_analytics_result.py` |
| Service | `Analytics Service` |


## Behaviour

Transform one callable SubStream input into its analytics result.




## Stream types
- Input: `AnalyticsEvent` — `analyticsservice/src/analytics_service/models/analytics_event.py`
- Output: `AnalyticsResult` — `analyticsservice/src/analytics_service/models/analytics_result.py`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `Python` section
- [x] Open `analyticsservice/src/analytics_service/internal/functions/substreamanalytics/build_substream_analytics_result.py` and preserve its generated contract
- [x] Inspect input type `AnalyticsEvent` in `analyticsservice/src/analytics_service/models/analytics_event.py`
- [x] Inspect output type `AnalyticsResult` in `analyticsservice/src/analytics_service/models/analytics_result.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/tests/functions/substreamanalytics/test_build_substream_analytics_result.py`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/task25.md — BuildSubstreamAnalyticsResult — Python — done`