import warnings

import pytest


@pytest.mark.integration
def test_deprecated_task_and_crew_warn():
    pytest.importorskip("crewai")
    from crewai import Agent, Task

    from fast_crewai.tasks import AcceleratedCrew, AcceleratedTask

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        agent = Agent(role="Test Agent", goal="Test goal", backstory="Test backstory")
        task = Task(description="test", expected_output="test", agent=agent)
        AcceleratedTask(description="test", expected_output="test")
        AcceleratedCrew(agents=[agent], tasks=[task])
    deprecations = [str(w.message) for w in caught if issubclass(w.category, DeprecationWarning)]
    assert len([m for m in deprecations if "AcceleratedTask" in m]) == 1
    assert len([m for m in deprecations if "AcceleratedCrew" in m]) == 1
