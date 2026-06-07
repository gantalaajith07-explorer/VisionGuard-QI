from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.detection.model_loader import load_yolo_model


def main() -> None:
    parser = argparse.ArgumentParser(description="Export YOLO model to ONNX for edge deployment.")
    parser.add_argument("--model", required=True)
    parser.add_argument("--imgsz", type=int, default=640)
    args = parser.parse_args()

    model = load_yolo_model(args.model)
    output = model.export(format="onnx", imgsz=args.imgsz)
    print(f"Exported ONNX model: {output}")


if __name__ == "__main__":
    main()
