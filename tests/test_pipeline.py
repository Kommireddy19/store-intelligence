from pipeline.emit import create_event


def test_create_event():

    event = create_event(
        "visitor_1",
        "ENTRY"
    )

    assert event["visitor_id"] == "visitor_1"
    assert event["event_type"] == "ENTRY"
    assert "event_id" in event