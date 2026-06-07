from __future__ import annotations

import argparse
import random
import shutil
from pathlib import Path

import yaml


def copy_pair(image_path: Path, source_root: Path, target_root: Path, split: str) -> None:
    label_path = source_root / "labels" / split / f"{image_path.stem}.txt"
    target_image = target_root / "images" / split / image_path.name
    target_label = target_root / "labels" / split / label_path.name
    target_image.parent.mkdir(parents=True, exist_ok=True)
    target_label.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(image_path, target_image)
    shutil.copy2(label_path, target_label)


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a smaller YOLO dataset subset for CPU smoke training.")
    parser.add_argument("--data", default="configs/datasets/steel_neu_gc10.yaml")
    parser.add_argument("--output", default="data/datasets/steel_neu_gc10_smoke")
    parser.add_argument("--train", type=int, default=240)
    parser.add_argument("--val", type=int, default=80)
    parser.add_argument("--test", type=int, default=40)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    data_path = Path(args.data)
    config = yaml.safe_load(data_path.read_text(encoding="utf-8"))
    source_root = (data_path.parent / config["path"]).resolve()
    target_root = Path(args.output)
    random.seed(args.seed)

    for split, limit in (("train", args.train), ("val", args.val), ("test", args.test)):
        image_dir = source_root / "images" / split
        images = sorted(image_dir.glob("*.jpg"))
        if not images:
            raise RuntimeError(f"No images found for {split}: {image_dir}")
        selected = random.sample(images, min(limit, len(images)))
        for image_path in selected:
            copy_pair(image_path, source_root, target_root, split)
        print(f"{split}: copied {len(selected)} image/label pairs")

    subset_yaml = target_root / "dataset.yaml"
    subset_config = {
        "path": str(target_root.resolve()),
        "train": "images/train",
        "val": "images/val",
        "test": "images/test",
        "names": config["names"],
    }
    subset_yaml.write_text(yaml.safe_dump(subset_config, sort_keys=False), encoding="utf-8")
    print(f"Wrote {subset_yaml}")


if __name__ == "__main__":
    main()
