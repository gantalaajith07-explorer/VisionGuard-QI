from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCAL_PYTHON = ROOT / ".venv" / "Scripts" / "python.exe"
PYTHON = LOCAL_PYTHON if LOCAL_PYTHON.exists() else Path(sys.executable)


def run(command: list[str]) -> None:
    print(f"\n> {' '.join(command)}")
    subprocess.run(command, cwd=ROOT, check=True)


def first_test_image() -> Path:
    image_dir = ROOT / "data" / "datasets" / "steel_neu_gc10_smoke" / "images" / "test"
    images = sorted(image_dir.glob("*.jpg"))
    if not images:
        raise FileNotFoundError(
            f"No smoke test images found in {image_dir}. Run scripts/create_yolo_subset.py first."
        )
    return images[0]


def main() -> None:
    parser = argparse.ArgumentParser(description="Run VisionGuard QI local validation checks.")
    parser.add_argument("--skip-inference", action="store_true")
    args = parser.parse_args()

    if not PYTHON.exists():
        raise FileNotFoundError(f"Python executable not found: {PYTHON}")

    run([str(PYTHON), "-m", "pytest", "-q", "-p", "no:cacheprovider"])
    run([str(PYTHON), "-m", "ruff", "check", "app", "scripts", "tests"])
    run([str(PYTHON), "scripts\\inspect_yolo_dataset.py", "--data", "configs\\datasets\\steel_neu_gc10.yaml"])
    run([str(PYTHON), "scripts\\health_check.py"])

    model = ROOT / "models" / "edge" / "best.pt"
    if not model.exists():
        raise FileNotFoundError(f"Model file missing: {model}")
    print(f"\nModel exists: {model} ({model.stat().st_size} bytes)")

    if not args.skip_inference:
        image = first_test_image()
        run([str(PYTHON), "-m", "app.detection.infer", str(image), "--model", "models\\edge\\best.pt", "--confidence", "0.01"])

    print("\nVisionGuard QI validation completed.")


if __name__ == "__main__":
    main()
