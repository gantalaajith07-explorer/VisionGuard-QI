from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.detection.synthetic import generate_demo_events
from app.storage.db import DetectionStore
from app.utils.config import ensure_runtime_dirs, load_config


def main() -> None:
    parser = argparse.ArgumentParser(description="Seed demo detections for dashboard/API testing.")
    parser.add_argument("--count", type=int, default=50)
    parser.add_argument("--line-id", default="demo-line")
    args = parser.parse_args()

    config = load_config()
    ensure_runtime_dirs(config)
    store = DetectionStore(config.database_path)
    for event in generate_demo_events(args.count, args.line_id):
        store.insert_detection(event)
    print(f"Inserted {args.count} demo detections into {config.database_path}")


if __name__ == "__main__":
    main()
