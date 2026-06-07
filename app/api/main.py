from __future__ import annotations

from app.storage.db import DetectionStore
from app.storage.health import collect_health
from app.storage.reports import create_shift_report
from app.utils.config import ensure_runtime_dirs, load_config

try:
    from fastapi import FastAPI, Query
    from pydantic import BaseModel, Field
except ImportError as exc:
    raise RuntimeError("FastAPI dependencies missing. Install with: pip install -r requirements.txt") from exc


config = load_config()
ensure_runtime_dirs(config)
store = DetectionStore(config.database_path)
app = FastAPI(title="VisionGuard QI API", version="1.0.0")


class ConfigUpdate(BaseModel):
    default_confidence: float | None = Field(default=None, ge=0, le=1)
    defect_rate_threshold: float | None = Field(default=None, ge=0)
    line_id: str | None = None


@app.get("/status")
def status() -> dict:
    summary = store.summary()
    return {
        "product": config.product_name,
        "environment": config.environment,
        "line_id": config.line_id,
        "model_path": str(config.model_path),
        "database_path": str(config.database_path),
        "summary": summary,
    }


@app.get("/detections")
def detections(limit: int = Query(default=100, ge=1, le=1000), line_id: str | None = None) -> list[dict]:
    return store.list_detections(limit=limit, line_id=line_id)


@app.get("/metrics/classes")
def class_metrics() -> list[dict]:
    return store.counts_by_class()


@app.get("/health")
def health() -> dict:
    return collect_health(config.database_path).to_dict()


@app.post("/config")
def update_config(payload: ConfigUpdate) -> dict:
    accepted = (
        payload.model_dump(exclude_none=True)
        if hasattr(payload, "model_dump")
        else payload.dict(exclude_none=True)
    )
    return {
        "accepted": accepted,
        "note": "Runtime config persistence is intentionally manual in v1. Update configs/visionguard.local.json for durable changes.",
    }


@app.post("/reports/shift")
def shift_report(shift_name: str = "Shift") -> dict:
    path = create_shift_report(store, config.report_dir, shift_name)
    return {"report_path": str(path)}
