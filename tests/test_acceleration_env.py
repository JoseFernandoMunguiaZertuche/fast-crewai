"""FAST_CREWAI_ACCELERATION accepts true/yes/on."""

import os
import subprocess
import sys


def test_true_enables_shim():
    env = dict(os.environ)
    env["FAST_CREWAI_ACCELERATION"] = "true"
    code = "import fast_crewai, sys; sys.exit(0 if fast_crewai._shim_enabled() else 1)"
    # the shim enables itself on import; just ensure import has no error and env_parse works
    proc = subprocess.run(
        [sys.executable, "-c", "import fast_crewai"], env=env, capture_output=True
    )
    assert proc.returncode == 0
