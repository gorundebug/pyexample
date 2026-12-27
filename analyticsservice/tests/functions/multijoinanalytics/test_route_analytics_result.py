"""Behaviour tests for RouteAnalyticsResult."""

import pytest
from analytics_service.models.analytics_result import AnalyticsResult
from analytics_service.internal.functions.multijoinanalytics.route_analytics_result import (
    RouteAnalyticsResult,
)


def test_routes_on_threshold_and_rejects_invalid_branch_count() -> None:
    function = RouteAnalyticsResult()
    with pytest.raises(ValueError):
        function.build_switch(None, [])
    route = function.build_switch(None, [None, None])
    assert route(AnalyticsResult("high", 50, "multi")) == 0
    assert route(AnalyticsResult("low", 49, "multi")) == 1
