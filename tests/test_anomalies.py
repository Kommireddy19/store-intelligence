from app.anomalies import get_anomalies
from app.ingestion import events_db
from app.models import Event
from datetime import datetime


def test_anomalies():

    events_db.clear()

    for i in range(25):

        events_db.append(
            Event(
                event_id=str(i),
                store_id="store_001",
                camera_id="cam1",
                visitor_id=f"v{i}",
                event_type="ENTRY",
                timestamp=datetime.now()
            )
        )

    result = get_anomalies("store_001")

    assert "anomalies" in result