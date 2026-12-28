import pytest

from fast_crewai.serialization import AgentMessage


def test_from_json_bad_input_raises_value_error():
    for bad in ("not json", "[]", '{"id": "1"}'):
        with pytest.raises(ValueError):
            AgentMessage.from_json(bad, use_rust=False)
