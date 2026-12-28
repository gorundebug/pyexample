# Review: SoftDeadline

| Field | Value |
|-------|-------|
| Task | `task-order.SoftDeadline.md` |
| Subject | `orderservice/src/order_service/internal/functions/order/soft_deadline.py` |
| Identity | `orderservice/python/order/SoftDeadline/operator` |

- [x] SA-MAKER-003 — ok — `orderservice/src/order_service/internal/functions/order/soft_deadline.py:55` "async def make_soft_deadline(" / `orderservice/src/order_service/internal/functions/order/soft_deadline.py:51` "class SoftDeadlineDependencies:" / `orderservice/src/order_service/internal/functions/order/soft_deadline.py:68` "return DelayStreamConfig(config).duration" — `subject:f31489a82070 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/src/order_service/internal/functions/order/soft_deadline.py:55` "async def make_soft_deadline(" / `orderservice/src/order_service/internal/app/makers_generated.py:148` "make_soft_deadline," — `subject:f31489a82070 rule:dbc8eaff63e2`
- [x] SA-CONFIG-002 — ok — `orderservice/src/order_service/internal/functions/order/soft_deadline.py:70` "def verify(snapshot: ServiceAppConfig) -> Exception | None:" / `orderservice/src/order_service/internal/functions/order/soft_deadline.py:78` "result.duration_ms = parse(" — `subject:49146b673220 rule:ed0acfa3f233`
- [x] SA-ERROR-002 — ok — `orderservice/src/order_service/internal/functions/order/soft_deadline.py:48` "self._logger.error(\"soft deadline failed\", err_field(error))" / `orderservice/src/order_service/internal/functions/order/soft_deadline.py:74` "return error" — `subject:49146b673220 rule:c3948681de40`
- [x] SA-TASK-006 — ok — `orderservice/src/order_service/internal/functions/order/soft_deadline.py:36` "remaining = deadline - now - margin" / `orderservice/src/order_service/internal/functions/order/soft_deadline.py:37` "return max(remaining, timedelta())" — "Nothing described is missing: the delay ends the configured duration before the deadline, is that duration without a deadline and is never negative. Not mentioned: a failed delay is logged and the order is dropped." — `subject:cb978ab9b353 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `orderservice/tests/functions/order/test_soft_deadline.py:77` "assert timedelta(seconds=40) < asyncio.run(run()) <= timedelta(seconds=50)" — "test_soft_deadline.py: updated, current; checks the margin before a deadline, no deadline, an expired deadline, a failed delay and configuration reload." — `subject:c637d207c3b1 rule:0216d2d38799`
