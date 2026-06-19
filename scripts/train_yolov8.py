from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.utils.dataset_paths import resolved_dataset_yaml


def main() -> None:
    parser = argparse.ArgumentParser(description="Train a YOLOv8 defect detection model.")
    parser.add_argument("--data", default="configs/dataset.yaml", help="YOLO dataset YAML")
    parser.add_argument("--base", default="yolov8n.pt", help="Base model: yolov8n.pt, yolov8s.pt, yolov8m.pt, yolov8l.pt")
    parser.add_argument("--epochs", type=int, default=100)
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--project", default="runs/visionguard")
    parser.add_argument("--name", default="train")
    parser.add_argument("--device", default=None, help="Training device, for example cpu, 0, or 0,1")
    parser.add_argument("--batch", type=int, default=16)
    parser.add_argument("--workers", type=int, default=0)
    parser.add_argument("--patience", type=int, default=20)
    parser.add_argument("--exist-ok", action="store_true", help="Overwrite an existing run directory")
    args = parser.parse_args()

    try:
        from ultralytics import YOLO
    except ImportError as exc:
        raise RuntimeError("Ultralytics is not installed. Install dependencies with: pip install -r requirements.txt") from exc

    data_yaml = resolved_dataset_yaml(args.data)
    model = YOLO(args.base)
    result = model.train(
        data=str(data_yaml),
        epochs=args.epochs,
        imgsz=args.imgsz,
        project=args.project,
        name=args.name,
        device=args.device,
        batch=args.batch,
        workers=args.workers,
        patience=args.patience,
        exist_ok=args.exist_ok,
    )
    print(result)


if __name__ == "__main__":
    main()
