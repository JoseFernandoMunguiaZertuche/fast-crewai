"""Rust and Python stats paths expose the same keys."""

import pytest

from fast_crewai.tasks import AcceleratedTaskExecutor
from fast_crewai.tools import AcceleratedToolExecutor


def test_tool_executor_stats_keys_parity():
    py = AcceleratedToolExecutor(use_rust=False)
    py.execute_tool("t", {"a": 1})
    py.execute_tool("t", {"a": 1})
    stats = py.get_stats()
    assert "cache_hit_rate_percent" in stats

    rust = AcceleratedToolExecutor(use_rust=True)
    if rust.implementation == "rust":
        rust.execute_tool("t", {"a": 1})
        assert set(rust.get_stats()) == set(stats)


def test_task_executor_stats_keys_parity():
    py = AcceleratedTaskExecutor(use_rust=False)
    py.execute_concurrent([])
    stats = py.get_stats()
    assert "total_execution_time_ms" in stats

    rust = AcceleratedTaskExecutor(use_rust=True)
    if rust.implementation == "rust":
        assert set(rust.get_stats()) == set(stats)
