from __future__ import annotations

import shutil
from dataclasses import asdict, dataclass
from pathlib import Path

from app.storage.db import DetectionStore


@dataclass
class HealthReport:
    database_exists: bool
    database_bytes: int
    model_exists: bool
    model_bytes: int
    free_disk_bytes: int
    total_detections: int
    latest_detection: str | None

    def to_dict(self) -> dict:
        return asdict(self)


def collect_health(database_path: str | Path, model_path: str | Path | None = None) -> HealthReport:
    path = Path(database_path)
    model = Path(model_path) if model_path else None
    store = DetectionStore(path)
    summary = store.summary()
    usage = shutil.disk_usage(path.parent)
    return HealthReport(
        database_exists=path.exists(),
        database_bytes=path.stat().st_size if path.exists() else 0,
        model_exists=model.exists() if model else False,
        model_bytes=model.stat().st_size if model and model.exists() else 0,
        free_disk_bytes=usage.free,
        total_detections=int(summary["total_detections"]),
        latest_detection=summary["latest_detection"],
    )

