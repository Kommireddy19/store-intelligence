from ultralytics import YOLO
from tracker import CentroidTracker
from emit import create_event, send_event

import cv2
import time

# =====================================
# CONFIG
# =====================================

VIDEO_PATH = "pipeline/input/CCTV Footage/CAM 3.mp4"

ENTRY_LINE_X = 1000

# =====================================
# ZONES
# =====================================

PRODUCT_ZONE = (100, 100, 850, 850)

BILLING_ZONE = (850, 100, 1400, 450)

ENTRANCE_ZONE = (850, 450, 1400, 900)

# =====================================
# MODEL
# =====================================

model = YOLO("yolov8n.pt")

tracker = CentroidTracker()

# =====================================
# MEMORY
# =====================================

previous_positions = {}

entry_detected = set()

visitor_zones = {}

zone_entry_time = {}

# =====================================
# HELPER FUNCTION
# =====================================

def get_zone(cx, cy):

    x1, y1, x2, y2 = PRODUCT_ZONE

    if x1 <= cx <= x2 and y1 <= cy <= y2:
        return "PRODUCT_ZONE"

    x1, y1, x2, y2 = BILLING_ZONE

    if x1 <= cx <= x2 and y1 <= cy <= y2:
        return "BILLING_ZONE"

    x1, y1, x2, y2 = ENTRANCE_ZONE

    if x1 <= cx <= x2 and y1 <= cy <= y2:
        return "ENTRANCE_ZONE"

    return None

# =====================================
# VIDEO
# =====================================

cap = cv2.VideoCapture(VIDEO_PATH)

print("Opened:", cap.isOpened())

frame_count = 0

while True:

    ret, frame = cap.read()

    if not ret:
        print("Video Finished")
        break

    frame_count += 1

    # Skip alternate frames
    if frame_count % 2 != 0:
        continue

    height, width = frame.shape[:2]

    results = model(frame, verbose=False)

    detections = []

    # =====================================
    # PERSON DETECTION
    # =====================================

    for box in results[0].boxes:

        cls = int(box.cls)

        if cls == 0:

            x1, y1, x2, y2 = map(
                int,
                box.xyxy[0]
            )

            detections.append(
                {
                    "bbox": [x1, y1, x2, y2]
                }
            )

    tracked = tracker.update(
        detections
    )

    # =====================================
    # ENTRY LINE
    # =====================================

    cv2.line(
        frame,
        (ENTRY_LINE_X, 0),
        (ENTRY_LINE_X, height),
        (0, 0, 255),
        3
    )

    cv2.putText(
        frame,
        "ENTRY LINE",
        (ENTRY_LINE_X - 150, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    # =====================================
    # DRAW ZONES
    # =====================================

    cv2.rectangle(
        frame,
        (PRODUCT_ZONE[0], PRODUCT_ZONE[1]),
        (PRODUCT_ZONE[2], PRODUCT_ZONE[3]),
        (255, 0, 0),
        2
    )

    cv2.putText(
        frame,
        "PRODUCT_ZONE",
        (120, 130),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 0, 0),
        2
    )

    cv2.rectangle(
        frame,
        (BILLING_ZONE[0], BILLING_ZONE[1]),
        (BILLING_ZONE[2], BILLING_ZONE[3]),
        (0, 255, 255),
        2
    )

    cv2.putText(
        frame,
        "BILLING_ZONE",
        (900, 130),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 255),
        2
    )

    cv2.rectangle(
        frame,
        (ENTRANCE_ZONE[0], ENTRANCE_ZONE[1]),
        (ENTRANCE_ZONE[2], ENTRANCE_ZONE[3]),
        (255, 0, 255),
        2
    )

    cv2.putText(
        frame,
        "ENTRANCE_ZONE",
        (900, 500),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 0, 255),
        2
    )

    # =====================================
    # TRACKED VISITORS
    # =====================================

    for det in tracked:

        x1, y1, x2, y2 = det["bbox"]

        visitor_id = det["visitor_id"]

        cx = int((x1 + x2) / 2)
        cy = int((y1 + y2) / 2)

        current_zone = get_zone(
            cx,
            cy
        )

        # Draw Person

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

        cv2.circle(
            frame,
            (cx, cy),
            5,
            (255, 0, 0),
            -1
        )

        cv2.putText(
            frame,
            visitor_id,
            (x1, max(30, y1)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

        # =====================================
        # ENTRY DETECTION
        # =====================================

        if visitor_id in previous_positions:

            prev_x = previous_positions[
                visitor_id
            ]

            crossed = (
                prev_x > ENTRY_LINE_X
                and
                cx < ENTRY_LINE_X
            )

            if crossed and visitor_id not in entry_detected:

                entry_detected.add(
                    visitor_id
                )

                event = create_event(
                    visitor_id,
                    "ENTRY"
                )

                print(
                    f"{visitor_id} ENTRY"
                )

                send_event(event)

        previous_positions[
            visitor_id
        ] = cx

        # =====================================
        # ZONE TRACKING + DWELL TIME
        # =====================================

        old_zone = visitor_zones.get(
            visitor_id
        )

        if old_zone != current_zone:

            current_time = int(
                time.time() * 1000
            )

            # EXIT EVENT

            if old_zone is not None:

                dwell_ms = 0

                if visitor_id in zone_entry_time:

                    dwell_ms = (
                        current_time
                        - zone_entry_time[visitor_id]
                    )

                exit_event = create_event(
                    visitor_id,
                    "ZONE_EXIT"
                )

                exit_event["zone_id"] = old_zone

                exit_event["dwell_ms"] = dwell_ms

                print(
                    f"{visitor_id} EXIT {old_zone}"
                )

                print(
                    f"Dwell Time: {dwell_ms} ms"
                )

                send_event(
                    exit_event
                )

            # ENTER EVENT

            if current_zone is not None:

                zone_entry_time[
                    visitor_id
                ] = current_time

                enter_event = create_event(
                    visitor_id,
                    "ZONE_ENTER"
                )

                enter_event["zone_id"] = current_zone

                print(
                    f"{visitor_id} ENTER {current_zone}"
                )

                send_event(
                    enter_event
                )

            visitor_zones[
                visitor_id
            ] = current_zone

    # =====================================
    # VISITOR COUNT
    # =====================================

    cv2.putText(
        frame,
        f"Visitors: {len(tracked)}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )

    # =====================================
    # DISPLAY
    # =====================================

    cv2.imshow(
        "Store Intelligence",
        frame
    )

    key = cv2.waitKey(1)

    if key == 27:
        break

cap.release()

cv2.destroyAllWindows()