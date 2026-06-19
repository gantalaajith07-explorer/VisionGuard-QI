from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path

import yaml

from app.utils.dataset_paths import resolve_dataset_root


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect a YOLO dataset split and label distribution.")
    parser.add_argument("--data", default="configs/datasets/steel_neu_gc10.yaml")
    args = parser.parse_args()

    data_path = Path(args.data)
    config = yaml.safe_load(data_path.read_text(encoding="utf-8"))
    root = resolve_dataset_root(data_path)
    names = {int(k): v for k, v in config["names"].items()}

    print(f"Dataset root: {root}")
    for split in ("train", "val", "test"):
        image_dir = root / config[split]
        label_dir = root / config[split].replace("images", "labels")
        images = list(image_dir.glob("*.jpg"))
        labels = list(label_dir.glob("*.txt"))
        counts: Counter[int] = Counter()
        boxes = 0
        for label in labels:
            for line in label.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                class_id = int(float(line.split()[0]))
                counts[class_id] += 1
                boxes += 1
        print(f"\n{split}: images={len(images)} labels={len(labels)} boxes={boxes}")
        for class_id, count in sorted(counts.items()):
            print(f"  {class_id:>2} {names.get(class_id, 'unknown'):<18} {count}")


if __name__ == "__main__":
    main()

