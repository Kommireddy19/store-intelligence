import math


class CentroidTracker:

    def __init__(self):

        self.next_id = 1

        self.objects = {}

    def update(self, detections):

        tracked = []

        for det in detections:

            x1, y1, x2, y2 = det["bbox"]

            cx = (x1 + x2) / 2
            cy = (y1 + y2) / 2

            assigned_id = None

            for obj_id, (ox, oy) in self.objects.items():

                distance = math.sqrt(
                    (cx - ox) ** 2 +
                    (cy - oy) ** 2
                )

                if distance < 75:

                    assigned_id = obj_id

                    break

            if assigned_id is None:

                assigned_id = (
                    f"VIS_{self.next_id:04d}"
                )

                self.next_id += 1

            self.objects[assigned_id] = (
                cx,
                cy
            )

            det["visitor_id"] = assigned_id

            tracked.append(det)

        return tracked