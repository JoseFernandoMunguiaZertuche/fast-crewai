import pytest


def test_python_deserialize_batch_normalizes_fields():
    from fast_crewai.serialization import RustSerializer

    serializer = RustSerializer(use_rust=False)
    data = {"id": "1", "sender": "a", "recipient": "b", "content": "hi", "timestamp": 1, "extra": 2}
    assert serializer.deserialize_batch([__import__("json").dumps(data)]) == [
        {"id": "1", "sender": "a", "recipient": "b", "content": "hi", "timestamp": 1}
    ]
    with pytest.raises(ValueError, match="Missing required field"):
        serializer.deserialize_batch(['{"id": "1"}'])
    with pytest.raises(ValueError):
        serializer.deserialize_batch(["[]"])
