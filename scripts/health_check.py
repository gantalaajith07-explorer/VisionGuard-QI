from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.storage.health import collect_health
from app.utils.config import load_config


def main() -> None:
    config = load_config()
    report = collect_health(config.database_path, model_path=config.model_path)
    print(json.dumps(report.to_dict(), indent=2))


if __name__ == "__main__":
    main()

