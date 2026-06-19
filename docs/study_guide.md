# VisionGuard QI Study Guide

## What This Project Proves

VisionGuard QI shows that a production-line quality inspection system is more than a model. A real system needs model inference, camera or image input, defect event logging, dashboards, APIs, reports, health checks, and deployment discipline.

## Main Flow

1. An image, video, webcam, or edge camera frame enters the detection pipeline.
2. YOLOv8 predicts defect boxes, classes, and confidence scores.
3. Accepted detections become structured `DetectionEvent` records.
4. Records are stored in SQLite for dashboard, API, and report use.
5. The dashboard shows counts, confidence, top defects, and alert state.
6. The API exposes system status, detections, class metrics, config updates, health, and shift reports.

## Files To Study First

- `app/detection/infer.py`: single-image inference.
- `app/detection/live_detect.py`: live/video detection loop.
- `app/detection/events.py`: detection event structure.
- `app/storage/db.py`: SQLite persistence.
- `app/api/main.py`: FastAPI service.
- `app/dashboard/streamlit_app.py`: operator dashboard.
- `app/utils/config.py`: runtime configuration.
- `scripts/validate_project.py`: local validation workflow.
- `scripts/production_check.py`: production-readiness gate.

## Model Understanding

The current promoted model is `models/edge/best.pt`.

It was trained as a public steel-defect baseline. The strongest headline metric is mAP50 `0.7376`, which means the model is useful as a prototype baseline. The mAP50-95 `0.3914` is lower because that metric is stricter about box quality across many IoU thresholds.

## How To Explain It In An Interview

Say this clearly:

VisionGuard QI is a public-dataset industrial inspection prototype. I trained and validated a YOLOv8 model, wrapped inference into a dashboard and API, logged detections, exported reports, and added validation/CI/security controls. It is not claimed as final factory deployment because that requires target-line images and site testing.

That answer sounds mature because it shows both capability and engineering honesty.
