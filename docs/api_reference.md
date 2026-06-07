# API Reference

Run locally:

```powershell
uvicorn app.api.main:app --reload --port 8000
```

Interactive docs:

```text
http://localhost:8000/docs
```

## Endpoints

`GET /status`

Returns product, environment, configured model path, database path, and detection summary.

`GET /detections?limit=100&line_id=line-1`

Returns recent detections.

`GET /metrics/classes`

Returns count and average confidence grouped by defect class.

`POST /config`

Accepts runtime configuration updates. In v1 this is intentionally non-persistent; edit `configs/visionguard.local.json` for durable changes.

`POST /reports/shift?shift_name=Morning`

Generates a PDF shift report and returns the local report path.

