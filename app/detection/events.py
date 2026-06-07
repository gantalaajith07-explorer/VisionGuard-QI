from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any


@dataclass
class DetectionEvent:
    timestamp: str
    defect_class: str
    confidence: float
    line_id: str
    camera_id: str
    bbox: list[float]
    image_path: str | None = None

    @classmethod
    def now(
        cls,
        defect_class: str,
        confidence: float,
        line_id: str,
        camera_id: str,
        bbox: list[float],
        image_path: str | None = None,
    ) -> "DetectionEvent":
        return cls(
            timestamp=datetime.now(timezone.utc).isoformat(),
            defect_class=defect_class,
            confidence=float(confidence),
            line_id=line_id,
            camera_id=camera_id,
            bbox=[float(v) for v in bbox],
            image_path=image_path,
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

