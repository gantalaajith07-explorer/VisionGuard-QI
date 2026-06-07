# Training Run: Steel V1 CPU

Date started: 2026-06-07  
Purpose: Train a stronger public steel-defect model to replace the weak smoke-trained model.

## Dataset

Dataset config:

```text
configs/datasets/steel_neu_gc10.yaml
```

Dataset root:

```text
C:/Users/Ajith/Documents/Codex/2026-05-21/we-are-starting-a-new-project/data/external/steel-surface-defect-detection-dataset/NEU-DET+GC10-DET
```

Split:

- Train: 1,400 images
- Validation: 400 images
- Test: 200 images

## Command

```powershell
.\.venv\Scripts\python.exe scripts\train_yolov8.py --data configs\datasets\steel_neu_gc10.yaml --base yolov8n.pt --epochs 50 --imgsz 320 --project runs\visionguard --name steel_v1_cpu --device cpu --batch 16 --workers 0 --patience 15 --exist-ok
```

## Why This Run Is Better

The earlier smoke run used only 240 training images and 2 epochs. This run uses the full public training split and up to 50 epochs.

This is still CPU-only training, so it is slower than a GPU run. It should be treated as a serious public-dataset baseline, not the final client/factory model.

## Promotion Rule

Only promote this model to `models/edge/best.pt` if it beats the current smoke model.

Target promotion thresholds:

- Minimum useful baseline: mAP50 >= 0.50
- Good public-dataset prototype: mAP50 >= 0.65
- Strong prototype: mAP50 >= 0.70

## After Training

Evaluate:

```powershell
.\.venv\Scripts\python.exe scripts\evaluate_model.py --model runs\detect\runs\visionguard\steel_v1_cpu\weights\best.pt --data configs\datasets\steel_neu_gc10.yaml --imgsz 320
```

Promote:

```powershell
Copy-Item runs\detect\runs\visionguard\steel_v1_cpu\weights\best.pt models\edge\best.pt -Force
```

Validate:

```powershell
.\.venv\Scripts\python.exe scripts\validate_project.py
```

## Final Result

Training completed all 50 epochs.

Best checkpoint:

```text
runs/detect/runs/visionguard/steel_v1_cpu/weights/best.pt
```

Promoted app model:

```text
models/edge/best.pt
models/edge/steel_v1_cpu_best.pt
```

Final validation metrics:

- Precision: 0.7154
- Recall: 0.7202
- mAP50: 0.7376
- mAP50-95: 0.3914

Best training epoch by mAP50:

- Epoch 49: mAP50 0.73816

## Grade

This model is now a 7/10 public-dataset prototype model.

It is no longer a smoke model. It is a real trained baseline on the public steel defect dataset. It is still not a final factory-grade model because factory-grade validation requires real target-line images, camera calibration, lighting tests, and pilot-site false-positive/false-negative review.

## Improvement Over Smoke Model

- Smoke model mAP50: 0.013
- Steel V1 CPU final mAP50: 0.7376

That is a major model-quality improvement and satisfies the requested 6-7 range for prototype accuracy.
