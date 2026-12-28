import pytest

from fast_crewai import tasks as tasks_module
from fast_crewai import tools as tools_module

TOOL_KEYS = {
    "total_executions",
    "cache_hits",
    "cache_misses",
    "validation_failures",
    "cache_hit_rate_percent",
}

TASK_KEYS = {
    "tasks_scheduled",
    "tasks_completed",
    "tasks_failed",
    "total_execution_time_ms",
}


def _tool_stats_keys(use_rust: bool) -> set:
    tool = tools_module.AcceleratedToolExecutor(use_rust=use_rust)
    tool.execute_tool("demo", {"a": 1}, use_cache=True)
    tool.execute_tool("demo", {"a": 1}, use_cache=True)
    if use_rust:
        assert tool._use_rust
    return set(tool.get_stats())


def _task_stats_keys(use_rust: bool) -> set:
    tasks = tasks_module.AcceleratedTaskExecutor(use_rust=use_rust)
    tasks.register_task("one", [])
    tasks.mark_started("one")
    tasks.mark_completed("one", "done")
    tasks.register_task("two", [])
    tasks.mark_started("two")
    tasks.mark_failed("two", "boom")
    if use_rust:
        assert tasks._use_rust
    return set(tasks.get_stats())


def test_stats_keys_match_python_paths():
    assert _tool_stats_keys(False) == TOOL_KEYS
    assert _task_stats_keys(False) == TASK_KEYS


@pytest.mark.skipif(
    not (tools_module._RUST_AVAILABLE and tasks_module._RUST_AVAILABLE),
    reason="Rust extension is not available",
)
def test_stats_keys_match_between_python_and_rust_paths():
    assert _tool_stats_keys(True) == _tool_stats_keys(False)
    assert _task_stats_keys(True) == _task_stats_keys(False)
