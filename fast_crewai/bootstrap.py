#!/usr/bin/env python3
"""
CrewAI Accelerate Bootstrap Script

Enables the fast-crewai shim and then runs a Python script in the same process.

Usage:
    fast-crewai-bootstrap your_app.py [args...]

With no arguments the usage is printed and the command exits with status 2.
"""

import os
import runpy
import sys

USAGE = "Usage: fast-crewai-bootstrap <script.py> [args...]"


def bootstrap_acceleration():
    """Enable acceleration in this process and print the shim summary."""
    os.environ["FAST_CREWAI_ACCELERATION"] = "1"
    try:
        from fast_crewai.shim import enable_acceleration, get_shim_status

        enable_acceleration()
        status = get_shim_status()
        print(f"fast-crewai shim: {status.get('summary', status)}")
        return status
    except Exception as e:
        print(f"Error during bootstrap: {e}")
        return None


def main():
    """Run the target script with the shim enabled."""
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(USAGE)
        if not args:
            sys.exit(2)
        return

    script = args[0]
    sys.argv = [script, *args[1:]]
    bootstrap_acceleration()
    runpy.run_path(script, run_name="__main__")


if __name__ == "__main__":
    main()
