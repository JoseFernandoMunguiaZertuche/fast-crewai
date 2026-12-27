"""Package metadata reflects pyproject.toml."""

from importlib.metadata import version

import fast_crewai


def test_author_and_version():
    assert fast_crewai.__author__ == "Neul Labs"
    assert fast_crewai.__version__ == version("fast-crewai")
