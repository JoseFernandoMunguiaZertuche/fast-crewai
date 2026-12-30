"""Run the example scripts as subprocesses, with and without the Rust extension."""

import subprocess
import sys
from pathlib import Path

import pytest

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"
SCRIPTS = ["messages.py", "fts_search.py", "task_graph.py", "tool_cache.py"]

# Hide the extension module, so that every component uses its Python fallback.
RUN_WITHOUT_RUST = (
    "import runpy, sys; "
    "sys.modules['fast_crewai._core'] = None; "
    "runpy.run_path(sys.argv[1], run_name='__main__')"
)


@pytest.mark.parametrize("fallback", [False, True], ids=["default", "fallback"])
@pytest.mark.parametrize("script", SCRIPTS)
def test_example(script: str, fallback: bool) -> None:
    command = [sys.executable, "-c", RUN_WITHOUT_RUST] if fallback else [sys.executable]
    completed = subprocess.run(
        [*command, str(EXAMPLES / script)],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr
