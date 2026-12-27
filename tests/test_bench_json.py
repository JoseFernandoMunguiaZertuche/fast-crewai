"""fast-crewai bench --json writes the results payload."""

import json
import sys


def test_bench_json(tmp_path, monkeypatch):
    from fast_crewai import __main__ as cli

    monkeypatch.setattr(cli, "run_benchmarks", lambda: {"serialization": {"ms": 1}})
    monkeypatch.setattr(
        sys, "argv", ["fast-crewai", "bench", "--json", str(tmp_path / "out.json")]
    )
    cli.main()
    payload = json.loads((tmp_path / "out.json").read_text())
    assert payload["results"] == {"serialization": {"ms": 1}}
    assert "python" in payload and "timestamp" in payload and "rust_available" in payload
