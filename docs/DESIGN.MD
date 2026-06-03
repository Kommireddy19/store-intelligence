# Store Intelligence System Design

Components:

1. CCTV Video Input
2. YOLOv8 Person Detection
3. Visitor Tracking
4. Zone Detection
5. Event Generation
6. FastAPI Backend
7. Metrics API
8. Funnel Analytics
9. Anomaly Detection

Flow:

Camera -> YOLO -> Tracker -> Events -> FastAPI -> Analytics APIs

Zones:
- Entrance Zone
- Product Zone
- Billing Zone

Events:
- ENTRY
- ZONE_ENTER
- ZONE_EXIT
- PURCHASE