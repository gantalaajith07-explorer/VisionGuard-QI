from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.detection.model_loader import load_yolo_model
from app.utils.dataset_paths import resolved_dataset_yaml


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate a trained YOLOv8 model.")
    parser.add_argument("--model", required=True)
    parser.add_argument("--data", default="configs/dataset.yaml")
    parser.add_argument("--imgsz", type=int, default=640)
    args = parser.parse_args()

    model = load_yolo_model(args.model)
    data_yaml = resolved_dataset_yaml(args.data)
    metrics = model.val(data=str(data_yaml), imgsz=args.imgsz)
    results = getattr(metrics, "results_dict", {})
    print("Evaluation metrics")
    for key in ("metrics/precision(B)", "metrics/recall(B)", "metrics/mAP50(B)", "metrics/mAP50-95(B)"):
        if key in results:
            print(f"{key}: {results[key]:.4f}")
    print(f"save_dir: {getattr(metrics, 'save_dir', 'N/A')}")


if __name__ == "__main__":
    main()
