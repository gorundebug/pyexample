"""Generated test for the service extension lifecycle."""

import pytest

from pyservicelib_gorundebug.runtime.environment.log.log import Logger, NoopLogger
from pyservicelib_gorundebug.runtime.environment.metrics.metrics import Metrics, NoopMetrics
from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment
from pyservicelib_gorundebug.runtime.config.endpoint_types import TemporalEndpointConfig

from automation_service.internal.app.service import Service
from automation_service.internal.config import Config
from automation_service.internal.functions import ActivityJobEndpointSink


class _RecordingService(Service):
    def __init__(self) -> None:
        super().__init__()
        self.events: list[str] = []
        self._test_metrics = NoopMetrics()

    @property
    def log(self) -> Logger:
        return NoopLogger()

    @property
    def metrics(self) -> Metrics:
        return self._test_metrics

    @property
    def service_name(self) -> str:
        return "hook-test"

    async def custom_makers_init(self, ctx: Context) -> None:
        await super().custom_makers_init(ctx)
        self.events.append("custom_makers_init")
        original_maker = self.makers.submit_activity_job

        async def make_function(
            ctx: Context, cfg: TemporalEndpointConfig, env: ServiceEnvironment
        ) -> ActivityJobEndpointSink:
            self.events.append("function_maker")
            return await original_maker(ctx, cfg, env)

        self.makers.submit_activity_job = make_function

    async def custom_functions_init(self, ctx: Context) -> None:
        await super().custom_functions_init(ctx)
        assert isinstance(self.functions.submit_activity_job, ActivityJobEndpointSink)
        self.events.append("custom_functions_init")


@pytest.mark.asyncio
async def test_generated_function_hook_order() -> None:
    service = _RecordingService()
    config = Config.from_dict({})
    assert config is not None
    service.set_config(config)
    await service.initialize_functions(Context())
    assert service.events == [
        "custom_makers_init",
        "function_maker",
        "custom_functions_init",
    ]
    assert isinstance(service.functions.submit_activity_job, ActivityJobEndpointSink)
