from typing import List
from app.models import Event

events_db = []


def ingest_events(events: List[Event]):
    inserted = 0
    duplicates = 0

    existing_ids = {e.event_id for e in events_db}

    for event in events:

        if event.event_id in existing_ids:
            duplicates += 1
            continue

        events_db.append(event)
        inserted += 1

    return {
        "inserted": inserted,
        "duplicates": duplicates,
        "total_events": len(events_db)
    }