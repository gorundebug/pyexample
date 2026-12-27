"""Exercise generated initializer barriers without running business implementations."""

import asyncio
from collections.abc import Awaitable, Callable
from typing import Any

import pytest

from pyservicelib_gorundebug.runtime.context.context import Context
from pyservicelib_gorundebug.runtime.environment import ServiceEnvironment

from automation_service.internal.app.service_generated import GeneratedService
from automation_service.internal.config import Config


GROUPS: list[list[str]] = [
    [
        "submit_activity_job",
        "consume_activity_job",
        "call_fan_out_activity_a",
        "consume_fan_out_activity_a",
        "call_fan_out_activity_b",
        "consume_fan_out_activity_b",
        "call_fan_out_activity_c",
        "consume_fan_out_activity_c",
        "call_sequential_activity_a",
        "consume_sequential_activity_a",
        "call_sequential_activity_b",
        "consume_sequential_activity_b",
        "temporal_activity_schedule",
        "activity_pause",
        "observe_activity_result",
        "observe_fan_out_activity_b",
        "observe_fan_out_activity_c",
        "observe_workflow_result",
        "process_activity_job",
        "process_fan_out_activity_a",
        "process_fan_out_activity_b",
        "process_fan_out_activity_c",
        "process_scheduled_activity",
        "process_scheduled_workflow",
        "process_sequential_activity_a",
        "process_sequential_activity_b",
        "process_workflow_job",
        "scheduled_activity_pause",
        "scheduled_workflow_pause",
        "workflow_pause",
        "local_schedule",
        "submit_fan_out_workflow_job",
        "consume_fan_out_workflow_job",
        "temporal_workflow_schedule",
        "submit_workflow_job",
        "consume_workflow_job",
    ],
]


def _service() -> GeneratedService:
    service = GeneratedService()
    config = Config.from_dict({})
    assert config is not None
    service.set_config(config)
    return service


@pytest.mark.asyncio
async def test_function_groups_start_all_members_before_advancing() -> None:
    service = _service()
    entered: list[set[str]] = [set() for _ in GROUPS]
    completed: list[set[str]] = [set() for _ in GROUPS]
    barriers = [asyncio.Event() for _ in GROUPS]
    instances: dict[str, object] = {}

    def maker(
        name: str, index: int
    ) -> Callable[[Context, Any, ServiceEnvironment], Awaitable[Any]]:
        async def create(_ctx: Context, _config: Any, _environment: ServiceEnvironment) -> Any:
            if index:
                assert completed[index - 1] == set(GROUPS[index - 1])
            assert name not in entered[index]
            entered[index].add(name)
            if entered[index] == set(GROUPS[index]):
                barriers[index].set()
            await barriers[index].wait()
            result = object()
            instances[name] = result
            completed[index].add(name)
            return result

        return create

    for index, names in enumerate(GROUPS):
        for name in names:
            setattr(service.makers, name, maker(name, index))
    await asyncio.wait_for(service.initialize_functions(Context()), timeout=10)
    assert completed == [set(names) for names in GROUPS]
    for name, instance in instances.items():
        assert getattr(service.functions, name) is instance


@pytest.mark.asyncio
async def test_failed_group_waits_for_members_and_stops_following_groups() -> None:
    if not GROUPS:
        return
    service = _service()
    entered: set[str] = set()
    completed: set[str] = set()
    all_started = asyncio.Event()
    failure = RuntimeError("initializer regression sentinel")
    first_name = GROUPS[0][0]

    def maker(
        name: str, index: int
    ) -> Callable[[Context, Any, ServiceEnvironment], Awaitable[Any]]:
        async def create(_ctx: Context, _config: Any, _environment: ServiceEnvironment) -> Any:
            assert index == 0, "a later group started after failure"
            entered.add(name)
            if entered == set(GROUPS[0]):
                all_started.set()
            if name == first_name:
                raise failure
            await all_started.wait()
            completed.add(name)
            return object()

        return create

    for index, names in enumerate(GROUPS):
        for name in names:
            setattr(service.makers, name, maker(name, index))
    with pytest.raises(RuntimeError) as raised:
        await asyncio.wait_for(service.initialize_functions(Context()), timeout=10)
    assert raised.value is failure
    assert entered == set(GROUPS[0])
    assert completed == set(GROUPS[0]) - {first_name}
