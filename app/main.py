from fastapi import FastAPI
from typing import List
from app.metrics import get_metrics
from app.models import Event
from app.ingestion import ingest_events
from app.funnel import get_funnel
from app.anomalies import get_anomalies

app = FastAPI(
    title="Store Intelligence API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Store Intelligence API Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/events/ingest")
def ingest(events: List[Event]):
    return ingest_events(events)

@app.get("/stores/{store_id}/metrics")
def metrics(store_id: str):
    return get_metrics(store_id)

@app.get("/stores/{store_id}/funnel")
def funnel(store_id: str):
    return get_funnel(store_id)

@app.get("/stores/{store_id}/anomalies")
def anomalies(store_id: str):
    return get_anomalies(store_id)