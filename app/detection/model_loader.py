from __future__ import annotations

from pathlib import Path
from typing import Any


class MissingDependencyError(RuntimeError):
    pass


def load_yolo_model(model_path: str | Path) -> Any:
    try:
        from ultralytics import YOLO
    except ImportError as exc:
        raise MissingDependencyError(
            "Ultralytics is not installed. Install dependencies with: pip install -r requirements.txt"
        ) from exc

    path = Path(model_path)
    if not path.exists() and path.name != "yolov8n.pt":
        raise FileNotFoundError(
            f"Model not found at {path}. Add your trained best.pt or set VISIONGUARD_MODEL_PATH."
        )
    return YOLO(str(path))

