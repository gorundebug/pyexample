# Task: `FanoutWorkflowJobEndpointSink`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `temporal-sink` |
| File | `automationservice/src/automation_service/internal/functions/workflow/fanout_workflow_job_endpoint_sink.py` |
| Test | `automationservice/tests/functions/workflow/test_fanout_workflow_job_endpoint_sink.py` |
| Service | `Automation Service` |


## Behaviour

Start one automation job as a fan-out Temporal Workflow, which returns no result.
Use the stream ID as the job identity and pass the job through unchanged.




## Stream types

## Checklist

- [x] Read `servicegen://semantics/temporal-orchestration` for the `temporal-sink` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `automationservice/src/automation_service/internal/functions/workflow/fanout_workflow_job_endpoint_sink.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `make lint`
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `automationservice/tests/functions/workflow/test_fanout_workflow_job_endpoint_sink.py`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/python/workflow/FanoutWorkflowJobEndpointSink/sink"` and record answers through the checker (task ledger `review-workflow.FanoutWorkflowJobEndpointSink.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/submit_automation_jobs/task-workflow.FanoutWorkflowJobEndpointSink.md — FanoutWorkflowJobEndpointSink — Python — done`