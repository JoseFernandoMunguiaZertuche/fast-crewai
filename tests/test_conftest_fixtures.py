"""The shared fixtures in conftest.py construct usable objects."""


def test_fixtures(memory_storage, tool_executor, task_executor):
    assert memory_storage is not None
    assert tool_executor is not None
    assert task_executor is not None
