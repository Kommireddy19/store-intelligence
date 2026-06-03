from app.ingestion import events_db


def get_anomalies(store_id: str):

    store_events = [
        e for e in events_db
        if e.store_id == store_id
    ]

    anomalies = []

    # High traffic

    unique_visitors = len(
        set(
            e.visitor_id
            for e in store_events
        )
    )

    if unique_visitors > 20:

        anomalies.append({
            "type": "HIGH_TRAFFIC",
            "message": f"{unique_visitors} visitors detected"
        })

    # Billing congestion

    billing_visitors = len(
        set(
            e.visitor_id
            for e in store_events
            if e.zone_id == "BILLING_ZONE"
        )
    )

    if billing_visitors > 5:

        anomalies.append({
            "type": "BILLING_CONGESTION",
            "message": f"{billing_visitors} visitors in billing zone"
        })

    # Long dwell

    long_dwell = [
        e
        for e in store_events
        if e.dwell_ms > 30000
    ]

    if len(long_dwell) > 0:

        anomalies.append({
            "type": "LONG_DWELL",
            "message": f"{len(long_dwell)} long dwell events detected"
        })

    return {
        "store_id": store_id,
        "anomalies": anomalies
    }