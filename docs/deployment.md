# Deployment

## Local

```powershell
pip install -r requirements.txt
python scripts/seed_demo_data.py --count 50
streamlit run app/dashboard/streamlit_app.py
uvicorn app.api.main:app --reload --port 8000
```

## Docker Compose

```powershell
docker compose up --build
```

## Raspberry Pi

Recommended:

- Raspberry Pi 4, 4GB or better.
- Ubuntu 22.04 or Raspberry Pi OS 64-bit.
- Python 3.11.
- YOLOv8n or ONNX export.
- Active cooling if running continuously.

Install:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/benchmark_fps.py --source 0 --model models/edge/best.pt
python -m app.detection.live_detect --source 0 --no-display
```

