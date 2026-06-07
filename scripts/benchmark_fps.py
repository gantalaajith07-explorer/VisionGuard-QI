from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.detection.model_loader import load_yolo_model


def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark YOLO inference FPS on a video source.")
    parser.add_argument("--source", default="0")
    parser.add_argument("--model", required=True)
    parser.add_argument("--frames", type=int, default=200)
    args = parser.parse_args()

    try:
        import cv2
    except ImportError as exc:
        raise RuntimeError("OpenCV is not installed. Install dependencies with: pip install -r requirements.txt") from exc

    source = int(args.source) if args.source.isdigit() else args.source
    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        raise RuntimeError(f"Could not open source: {args.source}")

    model = load_yolo_model(args.model)
    count = 0
    start = time.perf_counter()
    while count < args.frames:
        ok, frame = cap.read()
        if not ok:
            break
        model.predict(frame, verbose=False)
        count += 1
    elapsed = time.perf_counter() - start
    cap.release()
    print(f"Frames: {count}")
    print(f"Elapsed: {elapsed:.2f}s")
    print(f"FPS: {count / elapsed:.2f}")


if __name__ == "__main__":
    main()
