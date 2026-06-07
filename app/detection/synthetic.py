from __future__ import annotations

import random
from datetime import datetime, timedelta, timezone

from app.detection.events import DetectionEvent


def generate_demo_events(count: int = 40, line_id: str = "demo-line") -> list[DetectionEvent]:
    classes = ["scratch", "crack", "foreign-object", "misalignment", "surface-contamination"]
    now = datetime.now(timezone.utc)
    events: list[DetectionEvent] = []
    for idx in range(count):
        ts = now - timedelta(minutes=count - idx)
        event = DetectionEvent(
            timestamp=ts.isoformat(),
            defect_class=random.choice(classes),
            confidence=round(random.uniform(0.55, 0.96), 3),
            line_id=line_id,
            camera_id=f"cam-{random.randint(1, 2)}",
            bbox=[random.randint(10, 120), random.randint(10, 120), random.randint(140, 360), random.randint(140, 300)],
        )
        events.append(event)
    return events

