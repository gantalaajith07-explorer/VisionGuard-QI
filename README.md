# VisionGuard QI

VisionGuard QI is an industrial production-line quality inspection foundation built for Track A of the sprint: YOLOv8 defect detection, OpenCV live processing, Streamlit dashboard, MQTT edge events, SQLite logging, FastAPI integration, PDF shift reports, and Docker deployment.

This repository is intentionally structured like a product foundation, not a notebook demo.

## Builder's Note

I built this as part of my 100-day industrial AI sprint to understand how computer vision becomes a usable production-line system. AI tools helped accelerate scaffolding and documentation, but the important engineering work here is the system design, model training, validation flow, local testing, screenshots, and production-readiness review.

Current project grade: **7/10 public-dataset prototype**. It is ready to showcase as a serious pilot foundation, but factory-grade approval still requires real target-line images, camera calibration, long-run stability testing, and site-specific false-positive/false-negative review.

## What It Does

- Runs YOLOv8 inference on images, videos, webcams, or Raspberry Pi camera feeds.
- Logs defect detections into SQLite.
- Publishes edge detection events over MQTT.
- Displays production metrics in a Streamlit dashboard.
- Exposes detection history through FastAPI.
- Exports shift-level PDF quality reports.
- Supports demo data seeding when no trained model/camera is available yet.

## Screenshots

Project screenshots can be added under:

```text
screenshots/
```

Recommended screenshots:

- Streamlit dashboard at `http://127.0.0.1:8501`
- FastAPI Swagger docs at `http://127.0.0.1:8000/docs`
- API status response at `http://127.0.0.1:8000/status`
- Model validation or inference output

## Industry Readiness

- Model evidence: [docs/training_run_steel_v1_cpu.md](docs/training_run_steel_v1_cpu.md)
- Industry readiness report: [docs/industry_readiness_report.md](docs/industry_readiness_report.md)
- Security hardening: [docs/security_hardening.md](docs/security_hardening.md)
- Production checklist: [docs/production_readiness.md](docs/production_readiness.md)
- Study guide: [docs/study_guide.md](docs/study_guide.md)

Run the local production-readiness gate:

```powershell
.\.venv\Scripts\python.exe scripts\production_check.py
```

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python scripts/seed_demo_data.py --count 50
streamlit run app/dashboard/streamlit_app.py
```

Open the dashboard at `http://localhost:8501`.

## Validate The Project

PowerShell may block `Activate.ps1` on some Windows systems. That is okay; use the virtual environment Python directly:

```powershell
.\.venv\Scripts\python.exe scripts\validate_project.py
```

This runs tests, lint, dataset inspection, health check, model-file check, and inference using an existing smoke test image.

Run the API:

```powershell
uvicorn app.api.main:app --reload --port 8000
```

Open API docs at `http://localhost:8000/docs`.

For deployment, enable API-key protection before exposing the API:

```powershell
$env:VISIONGUARD_API_KEY_ENABLED="true"
$env:VISIONGUARD_API_KEY="replace-with-a-long-random-key"
.\.venv\Scripts\python.exe -m uvicorn app.api.main:app --host 0.0.0.0 --port 8000
```

## Using A Trained Model

Place your trained YOLOv8 model here:

```text
models/edge/best.pt
```

Then run image inference:

```powershell
python -m app.detection.infer data/test_images/sample.jpg --confidence 0.45
```

Run live detection:

```powershell
python -m app.detection.live_detect --source 0
```

## Dataset Training

The project includes a public steel-defect YOLO dataset profile and training workflow. See [docs/dataset_training.md](docs/dataset_training.md).

Inspect the dataset:

```powershell
.\.venv\Scripts\python.exe scripts\inspect_yolo_dataset.py --data configs/datasets/steel_neu_gc10.yaml
```

Run a short training smoke pass:

```powershell
.\.venv\Scripts\python.exe scripts\create_yolo_subset.py --data configs/datasets/steel_neu_gc10.yaml
.\.venv\Scripts\python.exe scripts\train_yolov8.py --data data/datasets/steel_neu_gc10_smoke/dataset.yaml --base yolov8n.pt --epochs 3 --imgsz 320 --project runs/visionguard --name steel_smoke
```

Run inference on the first existing smoke test image:

```powershell
$img = (Get-ChildItem data\datasets\steel_neu_gc10_smoke\images\test\*.jpg | Select-Object -First 1).FullName
.\.venv\Scripts\python.exe -m app.detection.infer $img --model models\edge\best.pt --confidence 0.01
```

Use a video file:

```powershell
python -m app.detection.live_detect --source data/samples/conveyor.mp4 --no-display
```

## Docker

```powershell
docker compose up --build
```

Services:

- API: `http://localhost:8000`
- Dashboard: `http://localhost:8501`
- MQTT broker: `localhost:1883`

## Defect Classes

The configured classes are:

- scratch
- crack
- foreign-object
- misalignment
- surface-contamination

Update `configs/visionguard.local.json` when your trained model classes change.

## Production Notes

Before calling this factory-ready, validate:

- Model performance on real client images.
- Camera angle, lighting, mounting, and focus.
- False positive and false negative rates per defect class.
- 8-hour runtime stability.
- Raspberry Pi FPS and thermal behavior.
- Network access and dashboard authentication.
- Client-specific success criteria.

See [docs/production_readiness.md](docs/production_readiness.md).
