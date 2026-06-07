from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

from app.detection.events import DetectionEvent


SCHEMA = """
CREATE TABLE IF NOT EXISTS detections (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    defect_class TEXT NOT NULL,
    confidence REAL NOT NULL,
    line_id TEXT NOT NULL,
    camera_id TEXT NOT NULL,
    bbox_json TEXT NOT NULL,
    image_path TEXT
);
CREATE INDEX IF NOT EXISTS idx_detections_timestamp ON detections(timestamp);
CREATE INDEX IF NOT EXISTS idx_detections_line_id ON detections(line_id);
CREATE INDEX IF NOT EXISTS idx_detections_class ON detections(defect_class);
"""


class DetectionStore:
    def __init__(self, database_path: str | Path) -> None:
        self.database_path = Path(database_path)
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    def connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.database_path)
        conn.row_factory = sqlite3.Row
        return conn

    def initialize(self) -> None:
        with self.connect() as conn:
            conn.executescript(SCHEMA)

    def insert_detection(self, event: DetectionEvent) -> int:
        with self.connect() as conn:
            cursor = conn.execute(
                """
                INSERT INTO detections(timestamp, defect_class, confidence, line_id, camera_id, bbox_json, image_path)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    event.timestamp,
                    event.defect_class,
                    event.confidence,
                    event.line_id,
                    event.camera_id,
                    json.dumps(event.bbox),
                    event.image_path,
                ),
            )
            return int(cursor.lastrowid)

    def list_detections(self, limit: int = 100, line_id: str | None = None) -> list[dict[str, Any]]:
        query = "SELECT * FROM detections"
        params: list[Any] = []
        if line_id:
            query += " WHERE line_id = ?"
            params.append(line_id)
        query += " ORDER BY timestamp DESC LIMIT ?"
        params.append(limit)
        with self.connect() as conn:
            rows = conn.execute(query, params).fetchall()
        return [self._row_to_dict(row) for row in rows]

    def counts_by_class(self) -> list[dict[str, Any]]:
        with self.connect() as conn:
            rows = conn.execute(
                "SELECT defect_class, COUNT(*) AS count, AVG(confidence) AS avg_confidence FROM detections GROUP BY defect_class ORDER BY count DESC"
            ).fetchall()
        return [dict(row) for row in rows]

    def summary(self) -> dict[str, Any]:
        with self.connect() as conn:
            total = conn.execute("SELECT COUNT(*) AS count FROM detections").fetchone()["count"]
            avg_conf = conn.execute("SELECT AVG(confidence) AS avg_confidence FROM detections").fetchone()["avg_confidence"]
            latest = conn.execute("SELECT MAX(timestamp) AS latest FROM detections").fetchone()["latest"]
        return {"total_detections": total, "avg_confidence": avg_conf or 0, "latest_detection": latest}

    @staticmethod
    def _row_to_dict(row: sqlite3.Row) -> dict[str, Any]:
        item = dict(row)
        item["bbox"] = json.loads(item.pop("bbox_json"))
        return item

