"""Mapping-only fixture; SDK tests separately cover native source lifecycle."""

from types import SimpleNamespace
from typing import Any, cast
import pytest
from pyservicelib_gorundebug.runtime.common import CollectFunc, StreamContext
from pyservicelib_gorundebug.runtime.context import Context
from pyservicelib_gorundebug.runtime.environment.log.log import NoopLogger


@pytest.fixture
def schedule_request():
    values = []

    async def emit(value):
        values.append(value)

    async def reject(error):
        raise AssertionError("Unexpected source error") from error

    stream = SimpleNamespace(
        config=SimpleNamespace(properties={}), environment=SimpleNamespace(log=NoopLogger())
    )
    sc = StreamContext[str, str, Exception](
        cast(Any, stream), None, CollectFunc(emit), CollectFunc(reject)
    )
    return Context(), sc, values
