import uuid
from datetime import datetime
import requests

API_URL = "http://127.0.0.1:8000/events/ingest"


def create_event(visitor_id, event_type):

    event = {
        "event_id": str(uuid.uuid4()),
        "store_id": "store_001",
        "camera_id": "CAM_3",
        "visitor_id": visitor_id,
        "event_type": event_type,
        "timestamp": datetime.utcnow().isoformat(),

        "zone_id": None,
        "dwell_ms": 0,
        "is_staff": False,
        "confidence": 0.95,

        "metadata": {}
    }

    return event


def send_event(event):

    try:

        response = requests.post(
            API_URL,
            json=[event],
            timeout=5
        )

        print(
            f"Sent Event -> {response.status_code}"
        )

        return response.json()

    except Exception as e:

        print(
            f"API Error: {e}"
        )

        return None