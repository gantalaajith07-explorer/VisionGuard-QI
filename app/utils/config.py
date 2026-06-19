from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


ROOT_DIR = Path(__file__).resolve().parents[2]
DEFAULT_MODEL_PATH = ROOT_DIR / "models" / "edge" / "best.pt"
DEFAULT_DATABASE_PATH = ROOT_DIR / "data" / "visionguard.db"


@dataclass(frozen=True)
class MqttConfig:
    host: str = "localhost"
    port: int = 1883
    topic: str = "visionguard/detections"
    enabled: bool = False


@dataclass(frozen=True)
class EmailConfig:
    enabled: bool = False
    smtp_host: str = ""
    smtp_port: int = 587
    username: str = ""
    password: str = ""
    from_addr: str = ""
    to_addr: str = ""


@dataclass(frozen=True)
class ApiSecurityConfig:
    enabled: bool = False
    api_key: str = ""
    header_name: str = "X-VisionGuard-API-Key"


@dataclass(frozen=True)
class AppConfig:
    product_name: str = "VisionGuard QI"
    environment: str = "local"
    model_path: Path = DEFAULT_MODEL_PATH
    database_path: Path = DEFAULT_DATABASE_PATH
    report_dir: Path = ROOT_DIR / "reports" / "shift_reports"
    alert_image_dir: Path = ROOT_DIR / "reports" / "alert_frames"
    default_confidence: float = 0.45
    defect_rate_threshold: float = 8.0
    critical_defect_rate_threshold: float = 15.0
    frame_skip: int = 1
    line_id: str = "line-1"
    classes: list[str] = field(
        default_factory=lambda: [
            "scratch",
            "crack",
            "foreign-object",
            "misalignment",
            "surface-contamination",
        ]
    )
    mqtt: MqttConfig = field(default_factory=MqttConfig)
    email: EmailConfig = field(default_factory=EmailConfig)
    api_security: ApiSecurityConfig = field(default_factory=ApiSecurityConfig)


def _bool(value: Any, default: bool = False) -> bool:
    if value is None:
        return default
    return str(value).strip().lower() in {"1", "true", "yes", "on"}


def _load_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def load_config(config_path: str | Path | None = None) -> AppConfig:
    path = Path(config_path) if config_path else ROOT_DIR / "configs" / "visionguard.local.json"
    raw = _load_json(path)
    mqtt_raw = raw.get("mqtt", {})
    email_raw = raw.get("email", {})
    api_security_raw = raw.get("api_security", {})

    model_path = Path(os.getenv("VISIONGUARD_MODEL_PATH", raw.get("model_path", DEFAULT_MODEL_PATH)))
    database_path = Path(os.getenv("VISIONGUARD_DATABASE_PATH", raw.get("database_path", DEFAULT_DATABASE_PATH)))

    return AppConfig(
        product_name=os.getenv("VISIONGUARD_PRODUCT_NAME", raw.get("product_name", "VisionGuard QI")),
        environment=os.getenv("VISIONGUARD_ENVIRONMENT", raw.get("environment", "local")),
        model_path=model_path if model_path.is_absolute() else ROOT_DIR / model_path,
        database_path=database_path if database_path.is_absolute() else ROOT_DIR / database_path,
        report_dir=ROOT_DIR / raw.get("report_dir", "reports/shift_reports"),
        alert_image_dir=ROOT_DIR / raw.get("alert_image_dir", "reports/alert_frames"),
        default_confidence=float(os.getenv("VISIONGUARD_CONFIDENCE", raw.get("default_confidence", 0.45))),
        defect_rate_threshold=float(raw.get("defect_rate_threshold", 8.0)),
        critical_defect_rate_threshold=float(raw.get("critical_defect_rate_threshold", 15.0)),
        frame_skip=max(1, int(raw.get("frame_skip", 1))),
        line_id=raw.get("line_id", "line-1"),
        classes=list(raw.get("classes", AppConfig().classes)),
        mqtt=MqttConfig(
            host=os.getenv("VISIONGUARD_MQTT_HOST", mqtt_raw.get("host", "localhost")),
            port=int(os.getenv("VISIONGUARD_MQTT_PORT", mqtt_raw.get("port", 1883))),
            topic=os.getenv("VISIONGUARD_MQTT_TOPIC", mqtt_raw.get("topic", "visionguard/detections")),
            enabled=_bool(os.getenv("VISIONGUARD_MQTT_ENABLED", mqtt_raw.get("enabled")), False),
        ),
        email=EmailConfig(
            enabled=_bool(os.getenv("VISIONGUARD_EMAIL_ENABLED", email_raw.get("enabled")), False),
            smtp_host=os.getenv("VISIONGUARD_SMTP_HOST", email_raw.get("smtp_host", "")),
            smtp_port=int(os.getenv("VISIONGUARD_SMTP_PORT", email_raw.get("smtp_port", 587))),
            username=os.getenv("VISIONGUARD_SMTP_USERNAME", email_raw.get("username", "")),
            password=os.getenv("VISIONGUARD_SMTP_PASSWORD", email_raw.get("password", "")),
            from_addr=os.getenv("VISIONGUARD_EMAIL_FROM", email_raw.get("from_addr", "")),
            to_addr=os.getenv("VISIONGUARD_EMAIL_TO", email_raw.get("to_addr", "")),
        ),
        api_security=ApiSecurityConfig(
            enabled=_bool(os.getenv("VISIONGUARD_API_KEY_ENABLED", api_security_raw.get("enabled")), False),
            api_key=os.getenv("VISIONGUARD_API_KEY", api_security_raw.get("api_key", "")),
            header_name=os.getenv(
                "VISIONGUARD_API_KEY_HEADER",
                api_security_raw.get("header_name", "X-VisionGuard-API-Key"),
            ),
        ),
    )


def ensure_runtime_dirs(config: AppConfig) -> None:
    config.database_path.parent.mkdir(parents=True, exist_ok=True)
    config.report_dir.mkdir(parents=True, exist_ok=True)
    config.alert_image_dir.mkdir(parents=True, exist_ok=True)
