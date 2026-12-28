"""fast-crewai-bootstrap runs a script with the shim enabled."""

import subprocess
import sys


def test_bootstrap_runs_script(tmp_path):
    script = tmp_path / "app.py"
    script.write_text(
        "import fast_crewai.shim as s\nprint('SHIM', getattr(s, '_shim_enabled', None))\n"
    )
    proc = subprocess.run(
        [sys.executable, "-m", "fast_crewai.bootstrap", str(script)],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0
    assert "SHIM True" in proc.stdout


def test_bootstrap_without_args_exits_2():
    proc = subprocess.run(
        [sys.executable, "-m", "fast_crewai.bootstrap"], capture_output=True, text=True
    )
    assert proc.returncode == 2
    assert "Usage:" in proc.stdout
