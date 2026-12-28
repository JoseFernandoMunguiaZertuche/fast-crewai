"""AgentMessage to_dict/from_dict/equality."""

from fast_crewai.serialization import AgentMessage


def test_round_trip_and_equality():
    msg = AgentMessage(id="1", sender="a", recipient="b", content="hi", timestamp=123)
    assert AgentMessage.from_dict(msg.to_dict()) == msg
    assert msg.to_dict() == {
        "id": "1",
        "sender": "a",
        "recipient": "b",
        "content": "hi",
        "timestamp": 123,
    }
    rust_msg = AgentMessage(
        id="1", sender="a", recipient="b", content="hi", timestamp=123, use_rust=True
    )
    assert rust_msg == msg
