import warnings


def test_deprecated_task_and_crew_warn():
    import pytest

    pytest.importorskip("crewai")
    from crewai import Agent, Task

    from fast_crewai.tasks import AcceleratedCrew, AcceleratedTask

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        agent = Agent(role="Test Agent", goal="Test goal", backstory="Test backstory")
        task = Task(description="test", expected_output="test", agent=agent)
        AcceleratedTask(description="test", expected_output="test")
        AcceleratedCrew(agents=[agent], tasks=[task])
    messages = [str(w.message) for w in caught if issubclass(w.category, DeprecationWarning)]
    assert any("AcceleratedTask" in m for m in messages)
    assert any("AcceleratedCrew" in m for m in messages)
