from app.ingestion import events_db


def get_metrics(store_id: str):

    store_events = [
        e for e in events_db
        if e.store_id == store_id
    ]

    # =====================================
    # UNIQUE VISITORS
    # =====================================

    unique_visitors = len(
        set(
            e.visitor_id
            for e in store_events
        )
    )

    # =====================================
    # DWELL TIME
    # =====================================

    dwell_values = [
        e.dwell_ms
        for e in store_events
        if e.dwell_ms > 0
    ]

    avg_dwell = (
        sum(dwell_values) / len(dwell_values)
        if dwell_values
        else 0
    )

    # =====================================
    # ENTRY COUNT
    # =====================================

    entry_count = len([
        e for e in store_events
        if e.event_type == "ENTRY"
    ])

    # =====================================
    # PURCHASE COUNT
    # =====================================

    purchase_count = len([
        e for e in store_events
        if e.event_type == "PURCHASE"
    ])

    conversion_rate = (
        (purchase_count / entry_count) * 100
        if entry_count > 0
        else 0
    )

    # =====================================
    # ZONE VISITS
    # =====================================

    product_zone_visits = len([
        e for e in store_events
        if e.event_type == "ZONE_ENTER"
        and e.zone_id == "PRODUCT_ZONE"
    ])

    billing_zone_visits = len([
        e for e in store_events
        if e.event_type == "ZONE_ENTER"
        and e.zone_id == "BILLING_ZONE"
    ])

    entrance_zone_visits = len([
        e for e in store_events
        if e.event_type == "ZONE_ENTER"
        and e.zone_id == "ENTRANCE_ZONE"
    ])

    # =====================================
    # ZONE DWELL
    # =====================================

    product_dwell = [
        e.dwell_ms
        for e in store_events
        if e.zone_id == "PRODUCT_ZONE"
        and e.dwell_ms > 0
    ]

    billing_dwell = [
        e.dwell_ms
        for e in store_events
        if e.zone_id == "BILLING_ZONE"
        and e.dwell_ms > 0
    ]

    avg_product_dwell = (
        sum(product_dwell) / len(product_dwell)
        if product_dwell
        else 0
    )

    avg_billing_dwell = (
        sum(billing_dwell) / len(billing_dwell)
        if billing_dwell
        else 0
    )

    # =====================================
    # RESPONSE
    # =====================================

    return {
        "store_id": store_id,

        "unique_visitors": unique_visitors,

        "total_events": len(store_events),

        "entry_count": entry_count,

        "purchase_count": purchase_count,

        "conversion_rate": round(
            conversion_rate,
            2
        ),

        "avg_dwell_ms": round(
            avg_dwell,
            2
        ),

        "product_zone_visits": product_zone_visits,

        "billing_zone_visits": billing_zone_visits,

        "entrance_zone_visits": entrance_zone_visits,

        "avg_product_dwell_ms": round(
            avg_product_dwell,
            2
        ),

        "avg_billing_dwell_ms": round(
            avg_billing_dwell,
            2
        )
    }