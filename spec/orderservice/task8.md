# Task 8/8: `SoftDeadline`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Python` |
| Kind | `delay` |
| File | `orderservice/src/order_service/internal/functions/order/soft_deadline.py` |
| Test | `orderservice/tests/functions/order/test_soft_deadline.py` |
| Service | `Order Service` |


## Behaviour

Trigger the timeout branch shortly before the request deadline, leaving the configured duration to assemble a response.
When no request deadline exists, use the configured duration itself. Never wait past an existing deadline.




## Stream types
- Input: `Order` — `orderservice/src/order_service/models/order.py`
- Output: `Order` — `orderservice/src/order_service/models/order.py`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `Python` section
- [x] Open `orderservice/src/order_service/internal/functions/order/soft_deadline.py` and preserve its generated contract
- [x] Inspect input type `Order` in `orderservice/src/order_service/models/order.py`
- [x] Inspect output type `Order` in `orderservice/src/order_service/models/order.py`
- [x] Implement every generated async method and remove `NotImplementedError`
- [x] Run `./scripts/python/typecheck.generated.sh`
- [x] Run `./scripts/python/test.generated.sh`
- [x] Implement meaningful assertions in `orderservice/tests/functions/order/test_soft_deadline.py`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] orderservice/task8.md — SoftDeadline — Python — done`