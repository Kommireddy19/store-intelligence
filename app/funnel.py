from app.ingestion import events_db


def get_funnel(store_id: str):

    store_events = [
        e for e in events_db
        if e.store_id == store_id
    ]

    entry = len(set(
        e.visitor_id
        for e in store_events
        if e.event_type == "ENTRY"
    ))

    product_zone = len(set(
        e.visitor_id
        for e in store_events
        if e.event_type == "ZONE_ENTER"
        and e.zone_id == "PRODUCT_ZONE"
    ))

    billing_zone = len(set(
        e.visitor_id
        for e in store_events
        if e.event_type == "ZONE_ENTER"
        and e.zone_id == "BILLING_ZONE"
    ))

    purchase = len(set(
        e.visitor_id
        for e in store_events
        if e.event_type == "PURCHASE"
    ))

    return {
        "entry": entry,
        "product_zone": product_zone,
        "billing_zone": billing_zone,
        "purchase": purchase
    }