import json

import pytest

from fast_crewai import serialization
from fast_crewai.serialization import AgentMessage

BAD_INPUTS = ("not json", "[]", '{"id": "1"}')


def test_from_json_bad_input_raises_value_error():
    for bad in BAD_INPUTS:
        with pytest.raises(ValueError):
            AgentMessage.from_json(bad, use_rust=False)


@pytest.mark.skipif(not serialization._RUST_AVAILABLE, reason="Rust extension not built")
def test_from_json_bad_input_raises_value_error_on_rust_path():
    for bad in BAD_INPUTS:
        with pytest.raises(ValueError):
            AgentMessage.from_json(bad, use_rust=True)


@pytest.mark.skipif(not serialization._RUST_AVAILABLE, reason="Rust extension not built")
def test_from_json_malformed_input_is_not_parsed_twice(monkeypatch):
    calls = []
    real_loads = json.loads

    def loads(value, *args, **kwargs):
        calls.append(value)
        return real_loads(value, *args, **kwargs)

    monkeypatch.setattr(serialization.json, "loads", loads)
    with pytest.raises(ValueError):
        AgentMessage.from_json("not json", use_rust=True)
    assert calls == []
