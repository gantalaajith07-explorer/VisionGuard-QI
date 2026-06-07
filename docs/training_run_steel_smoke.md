# Training Run: Steel Smoke Model

Date: 2026-06-06  
Purpose: Validate the complete YOLOv8 training pipeline on this machine and produce a real model artifact that the VisionGuard app can load.

## Dataset

Source:

```text
data/external/steel-surface-defect-detection-dataset/NEU-DET+GC10-DET
```

Smoke subset:

```text
data/datasets/steel_neu_gc10_smoke
```

Subset size:

- Train: 240 images
- Validation: 80 images
- Test: 40 images

Classes:

- crazing
- patches
- inclusion
- crease
- water_spot
- rolled_pit
- silk_spot
- crescent_gap
- welding_line
- punching_hole
- oil_spot
- pitted_surface
- rolled-in_scale
- scratches
- waist_folding

## Training Command

```powershell
.\.venv\Scripts\python.exe scripts\train_yolov8.py --data data\datasets\steel_neu_gc10_smoke\dataset.yaml --base yolov8n.pt --epochs 2 --imgsz 320 --project runs\visionguard --name steel_smoke --device cpu
```

## Environment

- Device: CPU
- CUDA available: no
- Base model: YOLOv8n
- Image size: 320
- Epochs: 2

## Result

Output directory:

```text
runs/detect/runs/visionguard/steel_smoke
```

Model artifact:

```text
models/edge/best.pt
models/edge/steel_smoke_best.pt
```

Validation metrics from this short smoke run:

- Precision: 0.0667
- Recall: 0.0133
- mAP50: 0.0130
- mAP50-95: 0.0078

## Interpretation

This is not a production model. It is a pipeline validation model.

The low score is expected because the run used only 240 training images, 2 CPU epochs, and a small image size. The important achievement is that the full training path now works:

- Dataset was downloaded.
- YOLO dataset config was created.
- Subset generation works.
- YOLOv8 training runs.
- Model artifact is produced.
- VisionGuard app can load `models/edge/best.pt`.

## Next Training Step

For a meaningful public steel-defect model, run:

```powershell
.\.venv\Scripts\python.exe scripts\train_yolov8.py --data configs/datasets/steel_neu_gc10.yaml --base yolov8n.pt --epochs 50 --imgsz 640 --project runs/visionguard --name steel_v1 --device cpu
```

CPU training may take many hours. If GPU is available, use:

```powershell
.\.venv\Scripts\python.exe scripts\train_yolov8.py --data configs/datasets/steel_neu_gc10.yaml --base yolov8n.pt --epochs 50 --imgsz 640 --project runs/visionguard --name steel_v1 --device 0
```

## Production Step

For the actual Track A factory product, replace the public steel dataset with real images from the target production line. Public steel data proves the workflow; client data proves the product.

