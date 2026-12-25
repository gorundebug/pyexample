# Review: ProcessOrderSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.ProcessOrderSource.md` |
| Subject | `orderservice/src/order_service/internal/functions/endpoint/process_order_source.py` |
| Identity | `orderservice/python/endpoint/ProcessOrderSource/source` |

- [x] SA-MAKER-003 — ok — `orderservice/src/order_service/internal/functions/endpoint/process_order_source.py:216` "async def make_process_order_source(" / `orderservice/src/order_service/internal/functions/endpoint/process_order_source.py:212` "class ProcessOrderSourceDependencies:" / `orderservice/src/order_service/internal/functions/endpoint/process_order_source.py:222` "return ProcessOrderSource(timeout=timedelta(seconds=5))" — `subject:4fa2ef864b1a rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/src/order_service/internal/functions/endpoint/process_order_source.py:216` "async def make_process_order_source(" / `orderservice/src/order_service/internal/app/makers_generated.py:86` "return await maker(ctx, config, environment, None)" / `orderservice/src/order_service/internal/app/makers_generated.py:105` "make_process_order_source," — `subject:4fa2ef864b1a rule:dbc8eaff63e2`
