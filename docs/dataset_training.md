# Dataset And Training Workflow

## Current Public Dataset

For the first real training workflow, this project uses the public steel surface defect dataset repository:

```text
data/external/steel-surface-defect-detection-dataset/NEU-DET+GC10-DET
```

The dataset is already organized in YOLO format:

```text
images/train
images/val
images/test
labels/train
labels/val
labels/test
```

Dataset config:

```text
configs/datasets/steel_neu_gc10.yaml
```

This public model is a steel-surface inspection starter model. It is useful for validating training, reporting, inference, dashboard integration, and deployment mechanics. It is not a substitute for client-specific factory images.

## Inspect Dataset

```powershell
.\.venv\Scripts\python.exe scripts\inspect_yolo_dataset.py --data configs/datasets/steel_neu_gc10.yaml
```

## Short Smoke Training

```powershell
.\.venv\Scripts\python.exe scripts\create_yolo_subset.py --data configs/datasets/steel_neu_gc10.yaml
.\.venv\Scripts\python.exe scripts\train_yolov8.py --data data/datasets/steel_neu_gc10_smoke/dataset.yaml --base yolov8n.pt --epochs 3 --imgsz 320 --project runs/visionguard --name steel_smoke
```

## Longer Training

Use this when you have time and preferably GPU:

```powershell
.\.venv\Scripts\python.exe scripts\train_yolov8.py --data configs/datasets/steel_neu_gc10.yaml --base yolov8n.pt --epochs 50 --imgsz 640 --project runs/visionguard --name steel_v1
```

For this current CPU-only machine, the active stronger baseline run uses image size 320:

```powershell
.\.venv\Scripts\python.exe scripts\train_yolov8.py --data configs\datasets\steel_neu_gc10.yaml --base yolov8n.pt --epochs 50 --imgsz 320 --project runs\visionguard --name steel_v1_cpu --device cpu --batch 16 --workers 0 --patience 15 --exist-ok
```

The first completed CPU smoke run is documented in [training_run_steel_smoke.md](training_run_steel_smoke.md).
The stronger public-dataset CPU run is documented in [training_run_steel_v1_cpu.md](training_run_steel_v1_cpu.md).

## Evaluate

```powershell
.\.venv\Scripts\python.exe scripts\evaluate_model.py --model runs/visionguard/steel_v1/weights/best.pt --data configs/datasets/steel_neu_gc10.yaml
```

## Use In VisionGuard

Copy the trained model to:

```text
models/edge/best.pt
```

Then run:

```powershell
.\.venv\Scripts\python.exe -m app.detection.live_detect --source 0
```

For a no-camera inference check, use an image that actually exists in the smoke subset:

```powershell
$img = (Get-ChildItem data\datasets\steel_neu_gc10_smoke\images\test\*.jpg | Select-Object -First 1).FullName
.\.venv\Scripts\python.exe -m app.detection.infer $img --model models\edge\best.pt --confidence 0.01
```

## Production Dataset Requirement

For a real client deployment, collect images from the actual production line:

- Minimum 50-100 examples per defect class for first pilot.
- 300+ per class for stronger deployment.
- Include normal images, low-light images, blur, partial defects, and edge cases.
- Keep a held-out test set from different dates/shifts.
