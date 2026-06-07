from pathlib import Path
from uuid import uuid4

from app.detection.events import DetectionEvent
from app.detection.thresholds import ClassThresholds
from app.storage.db import DetectionStore
from app.storage.reports import create_shift_report


def _test_dir() -> Path:
    path = Path("data/test_runs") / uuid4().hex
    path.mkdir(parents=True, exist_ok=True)
    return path


def test_detection_store_roundtrip():
    work_dir = _test_dir()
    store = DetectionStore(work_dir / "visionguard.db")
    event = DetectionEvent.now("scratch", 0.91, "line-a", "cam-1", [1, 2, 3, 4])
    store.insert_detection(event)

    rows = store.list_detections()
    assert len(rows) == 1
    assert rows[0]["defect_class"] == "scratch"
    assert rows[0]["bbox"] == [1.0, 2.0, 3.0, 4.0]


def test_threshold_decision():
    thresholds = ClassThresholds(default_threshold=0.5, per_class={"crack": 0.7})
    assert thresholds.evaluate("scratch", 0.51).accepted
    assert not thresholds.evaluate("crack", 0.69).accepted


def test_report_generation():
    work_dir = _test_dir()
    store = DetectionStore(work_dir / "visionguard.db")
    store.insert_detection(DetectionEvent.now("foreign-object", 0.83, "line-a", "cam-1", [1, 2, 3, 4]))
    report = create_shift_report(store, work_dir, "Test Shift")
    assert report.exists()
    assert report.suffix == ".pdf"
