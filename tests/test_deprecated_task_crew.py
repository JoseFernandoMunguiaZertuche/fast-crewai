import warnings


def test_deprecated_task_and_crew_warn():
    import pytest

    crewai = pytest.importorskip("crewai")
    from fast_crewai.tasks import AcceleratedCrew, AcceleratedTask

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        AcceleratedTask(description="test", expected_output="test")
        AcceleratedCrew(agents=[], tasks=[])
    messages = [str(w.message) for w in caught if issubclass(w.category, DeprecationWarning)]
    assert any("AcceleratedTask" in m for m in messages)
    assert any("AcceleratedCrew" in m for m in messages)
