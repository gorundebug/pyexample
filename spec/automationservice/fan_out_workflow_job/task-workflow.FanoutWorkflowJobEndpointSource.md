# Task: `FanoutWorkflowJobEndpointSource`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `temporal-source` |
| File | `automationservice/src/automation_service/internal/functions/workflow/fanout_workflow_job_endpoint_source.py` |
| Test | `automationservice/tests/functions/workflow/test_fanout_workflow_job_endpoint_source.py` |
| Service | `Automation Service` |


## Behaviour

Start one automation job as a fan-out Temporal Workflow, which returns no result.
Use the stream ID as the job identity and pass the job through unchanged.




## Stream types

## Checklist

- [x] Read `servicegen://semantics/temporal-orchestration` for the `temporal-source` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Python` section
- [x] Open `automationservice/src/automation_service/internal/functions/workflow/fanout_workflow_job_endpoint_source.py` and preserve its generated contract
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `make lint`
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `automationservice/tests/functions/workflow/test_fanout_workflow_job_endpoint_source.py`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/python/workflow/FanoutWorkflowJobEndpointSource/source"` and record answers through the checker (task ledger `review-workflow.FanoutWorkflowJobEndpointSource.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/fan_out_workflow_job/task-workflow.FanoutWorkflowJobEndpointSource.md — FanoutWorkflowJobEndpointSource — Python — done`