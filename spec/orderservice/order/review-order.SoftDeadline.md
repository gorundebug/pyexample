# Review: SoftDeadline

| Field | Value |
|-------|-------|
| Task | `task-order.SoftDeadline.md` |
| Subject | `orderservice/src/order_service/internal/functions/order/soft_deadline.py` |
| Identity | `orderservice/python/order/SoftDeadline/operator` |

- [x] SA-MAKER-003 — ok — `orderservice/src/order_service/internal/functions/order/soft_deadline.py:49` "async def make_soft_deadline(" / `orderservice/src/order_service/internal/functions/order/soft_deadline.py:45` "class SoftDeadlineDependencies:" / `orderservice/src/order_service/internal/functions/order/soft_deadline.py:60` "return DelayStreamConfig(config).duration" — `subject:3f403ba74b17 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/src/order_service/internal/functions/order/soft_deadline.py:49` "async def make_soft_deadline(" / `orderservice/src/order_service/internal/app/makers_generated.py:86` "return await maker(ctx, config, environment, None)" / `orderservice/src/order_service/internal/app/makers_generated.py:130` "make_soft_deadline," — `subject:3f403ba74b17 rule:dbc8eaff63e2`
- [x] SA-CONFIG-002 — ok — `orderservice/src/order_service/internal/functions/order/soft_deadline.py:62` "def verify(snapshot: ServiceAppConfig) -> Exception | None:" / `orderservice/src/order_service/internal/functions/order/soft_deadline.py:70` "result.duration_ms = parse(snapshot)  # Unexpected failure propagates as a contract violation." — `subject:73b66e5c7971 rule:ed0acfa3f233`
