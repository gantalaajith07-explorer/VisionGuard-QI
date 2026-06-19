from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.utils.config import load_config


ROOT = Path(__file__).resolve().parents[1]
LOCAL_PYTHON = ROOT / ".venv" / "Scripts" / "python.exe"
PYTHON = LOCAL_PYTHON if LOCAL_PYTHON.exists() else Path(sys.executable)


def check(condition: bool, label: str, failures: list[str], warnings: list[str], warn_only: bool = False) -> None:
    prefix = "WARN" if warn_only and not condition else "PASS" if condition else "FAIL"
    print(f"[{prefix}] {label}")
    if not condition and warn_only:
        warnings.append(label)
    elif not condition:
        failures.append(label)


def run_tool(command: list[str], label: str, failures: list[str], warnings: list[str], warn_only: bool = False) -> None:
    print(f"\n> {' '.join(command)}")
    result = subprocess.run(command, cwd=ROOT, text=True)
    check(result.returncode == 0, label, failures, warnings, warn_only=warn_only)


def main() -> None:
    failures: list[str] = []
    warnings: list[str] = []
    config = load_config()

    check(PYTHON.exists(), f"Python environment available: {PYTHON}", failures, warnings)
    if PYTHON.exists():
        run_tool([str(PYTHON), "-m", "pytest", "-q", "-p", "no:cacheprovider"], "Unit tests pass", failures, warnings)
        run_tool([str(PYTHON), "-m", "ruff", "check", "app", "scripts", "tests"], "Ruff lint passes", failures, warnings)

    check(config.model_path.exists(), f"Promoted model exists: {config.model_path}", failures, warnings)
    check((ROOT / "docs" / "training_run_steel_v1_cpu.md").exists(), "Training evidence report exists", failures, warnings)
    check((ROOT / "docs" / "production_readiness.md").exists(), "Production readiness document exists", failures, warnings)
    check((ROOT / "docs" / "industry_readiness_report.md").exists(), "Industry readiness report exists", failures, warnings)
    check((ROOT / "screenshots").exists(), "Screenshots folder exists", failures, warnings)
    check(config.api_security.enabled, "API key protection enabled for deployment", failures, warnings, warn_only=True)
    check(
        not config.email.enabled or bool(config.email.password),
        "Email alert password configured when email alerts are enabled",
        failures,
        warnings,
        warn_only=True,
    )

    print("\nProduction readiness summary")
    print(f"Failures: {len(failures)}")
    print(f"Warnings: {len(warnings)}")
    if failures:
        raise SystemExit(1)
    print("VisionGuard QI passes the local production-readiness gate.")


if __name__ == "__main__":
    main()
