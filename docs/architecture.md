# Architecture

VisionGuard QI uses an edge-first architecture.

```text
Camera or video source
  -> OpenCV frame capture
  -> YOLOv8 inference
  -> DetectionEvent
  -> SQLite log
  -> MQTT publish
  -> Streamlit dashboard
  -> PDF report and FastAPI access
```

## Components

- `app/detection`: model loading, image inference, live detection.
- `app/edge`: MQTT publisher/subscriber for industrial event flow.
- `app/storage`: SQLite persistence and PDF report generation.
- `app/dashboard`: Streamlit control-room dashboard.
- `app/api`: FastAPI integration surface.
- `scripts`: operational utilities for demo data, ONNX export, and FPS benchmark.

## Deployment Modes

Edge mode:

- Raspberry Pi 4.
- USB camera or compatible camera stream.
- YOLOv8n or ONNX model.
- MQTT events to laptop/control-room dashboard.

Server mode:

- Laptop, workstation, or GPU server.
- YOLOv8m or YOLOv8l.
- Higher accuracy and lower latency where compute is available.

Demo mode:

- Seed synthetic detections.
- Use prerecorded conveyor video.
- Show dashboard, API, reports, and alerting without factory hardware.

