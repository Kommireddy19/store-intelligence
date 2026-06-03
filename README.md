Store Intelligence is a computer vision–based retail analytics system that uses YOLOv8 to detect and track visitors from CCTV footage. The system generates events, analyzes visitor movement across store zones, computes dwell time and funnel metrics, and exposes analytics through FastAPI endpoints.
# Store Intelligence

AI-powered retail analytics system using CCTV footage.

Features:
- Person Detection
- Visitor Tracking
- Zone Analytics
- Dwell Time Analysis
- Funnel Analytics
- Anomaly Detection

Run Backend:

python -m uvicorn app.main:app --reload

Run Detector:

python pipeline/detect.py

API Endpoints:

GET /
GET /health
GET /stores/{store_id}/metrics
GET /stores/{store_id}/funnel
GET /stores/{store_id}/anomalies
POST /events/ingest