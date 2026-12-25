def test_tool_cache_key_ignores_argument_order():
    from fast_crewai.tools import AcceleratedToolExecutor

    executor = AcceleratedToolExecutor(use_rust=False)
    executor.execute_tool("search", {"q": "x", "n": 5})
    executor.execute_tool("search", {"n": 5, "q": "x"})
    assert executor.get_stats()["cache_hits"] == 1
