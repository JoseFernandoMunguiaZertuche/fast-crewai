"""fast-crewai --version and status --json."""

import json
import sys


def test_version_flag(capsys):
    from fast_crewai import __main__ as cli

    old = sys.argv
    sys.argv = ["fast-crewai", "--version"]
    try:
        try:
            cli.main()
        except SystemExit as e:
            assert e.code == 0
    finally:
        sys.argv = old
    assert "fast-crewai" in capsys.readouterr().out


def test_status_json(capsys, monkeypatch):
    from fast_crewai import __main__ as cli

    monkeypatch.setattr(sys, "argv", ["fast-crewai", "status", "--json"])
    cli.main()
    payload = json.loads(capsys.readouterr().out)
    assert {"fast_crewai_version", "rust_extension", "components", "shim"} <= set(payload)
