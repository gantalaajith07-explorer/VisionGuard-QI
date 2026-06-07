from __future__ import annotations

import argparse
import json
import logging
from pathlib import Path

from app.detection.events import DetectionEvent
from app.detection.model_loader import load_yolo_model
from app.utils.config import load_config
from app.utils.logging import configure_logging

LOGGER = logging.getLogger(__name__)


def run_image_inference(image_path: str | Path, model_path: str | Path | None = None, confidence: float | None = None) -> list[DetectionEvent]:
    config = load_config()
    image_path = Path(image_path)
    if not image_path.exists():
        raise FileNotFoundError(
            f"Image not found: {image_path}. Pick an existing image from data/datasets/steel_neu_gc10_smoke/images/test."
        )
    model = load_yolo_model(model_path or config.model_path)
    results = model.predict(source=str(image_path), conf=confidence or config.default_confidence, verbose=False)
    events: list[DetectionEvent] = []
    names = getattr(model, "names", {})

    for result in results:
        boxes = getattr(result, "boxes", None)
        if boxes is None:
            continue
        for box in boxes:
            cls_id = int(box.cls[0])
            defect_class = names.get(cls_id, str(cls_id)) if isinstance(names, dict) else str(cls_id)
            bbox = box.xyxy[0].tolist()
            events.append(
                DetectionEvent.now(
                    defect_class=defect_class,
                    confidence=float(box.conf[0]),
                    line_id=config.line_id,
                    camera_id="image",
                    bbox=bbox,
                    image_path=str(image_path),
                )
            )
    return events


def main() -> None:
    parser = argparse.ArgumentParser(description="Run VisionGuard QI image inference.")
    parser.add_argument("image", help="Path to image")
    parser.add_argument("--model", default=None, help="Path to YOLO model")
    parser.add_argument("--confidence", type=float, default=None)
    args = parser.parse_args()

    configure_logging()
    events = run_image_inference(args.image, args.model, args.confidence)
    print(json.dumps([event.to_dict() for event in events], indent=2))
    LOGGER.info("Detected %s events", len(events))


if __name__ == "__main__":
    main()
