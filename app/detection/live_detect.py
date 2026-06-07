from __future__ import annotations

import argparse
import logging
import time
from typing import Iterator

from app.detection.events import DetectionEvent
from app.detection.model_loader import load_yolo_model
from app.edge.mqtt_publisher import MqttPublisher
from app.storage.db import DetectionStore
from app.utils.config import ensure_runtime_dirs, load_config
from app.utils.logging import configure_logging

LOGGER = logging.getLogger(__name__)


def _require_cv2():
    try:
        import cv2
    except ImportError as exc:
        raise RuntimeError("OpenCV is not installed. Install dependencies with: pip install -r requirements.txt") from exc
    return cv2


def _source(value: str):
    return int(value) if value.isdigit() else value


def run_live_detection(source: str = "0", show: bool = True, camera_id: str = "cam-1") -> Iterator[DetectionEvent]:
    config = load_config()
    ensure_runtime_dirs(config)
    cv2 = _require_cv2()
    model = load_yolo_model(config.model_path)
    store = DetectionStore(config.database_path)
    publisher = MqttPublisher(config.mqtt)

    cap = cv2.VideoCapture(_source(source))
    if not cap.isOpened():
        raise RuntimeError(f"Could not open video source: {source}")

    frame_index = 0
    last_fps_time = time.perf_counter()
    fps = 0.0

    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            frame_index += 1
            if frame_index % config.frame_skip != 0:
                continue

            results = model.predict(frame, conf=config.default_confidence, verbose=False)
            for result in results:
                names = getattr(model, "names", {})
                boxes = getattr(result, "boxes", None)
                if boxes is None:
                    continue
                for box in boxes:
                    cls_id = int(box.cls[0])
                    defect_class = names.get(cls_id, str(cls_id)) if isinstance(names, dict) else str(cls_id)
                    bbox = [float(v) for v in box.xyxy[0].tolist()]
                    event = DetectionEvent.now(
                        defect_class=defect_class,
                        confidence=float(box.conf[0]),
                        line_id=config.line_id,
                        camera_id=camera_id,
                        bbox=bbox,
                    )
                    store.insert_detection(event)
                    publisher.publish(event)
                    yield event

                    if show:
                        x1, y1, x2, y2 = [int(v) for v in bbox]
                        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
                        cv2.putText(
                            frame,
                            f"{defect_class} {event.confidence:.2f}",
                            (x1, max(20, y1 - 8)),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.55,
                            (0, 0, 255),
                            2,
                        )

            now = time.perf_counter()
            if now - last_fps_time >= 1:
                fps = config.frame_skip / max(now - last_fps_time, 0.001)
                last_fps_time = now
            if show:
                cv2.putText(frame, f"FPS {fps:.1f}", (12, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 180, 0), 2)
                cv2.imshow("VisionGuard QI", frame)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
    finally:
        cap.release()
        if show:
            cv2.destroyAllWindows()
        publisher.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Run live VisionGuard QI detection.")
    parser.add_argument("--source", default="0", help="Camera index, video file, or RTSP URL")
    parser.add_argument("--no-display", action="store_true")
    parser.add_argument("--camera-id", default="cam-1")
    args = parser.parse_args()

    configure_logging()
    count = 0
    for event in run_live_detection(args.source, show=not args.no_display, camera_id=args.camera_id):
        LOGGER.info("Detection: %s", event.to_dict())
        count += 1
    LOGGER.info("Stopped live detection after %s detections", count)


if __name__ == "__main__":
    main()
