from app.metrics import get_metrics
from app.ingestion import events_db
from app.models import Event
from datetime import datetime


def test_metrics():

    events_db.clear()

    events_db.append(
        Event(
            event_id="1",
            store_id="store_001",
            camera_id="cam1",
            visitor_id="v1",
            event_type="ENTRY",
            timestamp=datetime.now()
        )
    )

    result = get_metrics("store_001")

    assert result["store_id"] == "store_001"
    assert result["unique_visitors"] == 1
    assert result["total_events"] == 1