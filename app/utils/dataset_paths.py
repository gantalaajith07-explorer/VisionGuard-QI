from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from app.utils.config import ROOT_DIR


def resolve_dataset_root(data_yaml: str | Path) -> Path:
    data_path = Path(data_yaml)
    config = yaml.safe_load(data_path.read_text(encoding="utf-8"))
    raw_root = Path(config["path"])
    if raw_root.is_absolute():
        return raw_root

    candidates = [
        (ROOT_DIR / raw_root).resolve(),
        (data_path.parent / raw_root).resolve(),
    ]
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return candidates[0]


def resolved_dataset_yaml(data_yaml: str | Path) -> Path:
    data_path = Path(data_yaml)
    config: dict[str, Any] = yaml.safe_load(data_path.read_text(encoding="utf-8"))
    config["path"] = str(resolve_dataset_root(data_path)).replace("\\", "/")

    runtime_dir = ROOT_DIR / "data" / "runtime"
    runtime_dir.mkdir(parents=True, exist_ok=True)
    target = runtime_dir / f"{data_path.stem}.resolved.yaml"
    target.write_text(yaml.safe_dump(config, sort_keys=False), encoding="utf-8")
    return target
