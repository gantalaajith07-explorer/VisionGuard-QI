# VisionGuard QI Industry Readiness Report

## Current Grade

VisionGuard QI is now a portfolio-grade industrial AI prototype, not just a demo script.

Project grade: 7/10 public-dataset prototype

This score is based on the trained YOLOv8 steel-defect model, API/dashboard/reporting workflow, local validation, documented deployment path, and reproducible project structure. It is not yet factory-grade because factory-grade approval needs client-line images, controlled camera calibration, site acceptance testing, and measured false-positive/false-negative review on the target production line.

## Validation Evidence

- Trained on the public `NEU-DET+GC10-DET` steel-defect dataset.
- Training split: 1,400 images.
- Validation split: 400 images.
- Test split: 200 images.
- Final validation precision: 0.7154.
- Final validation recall: 0.7202.
- Final validation mAP50: 0.7376.
- Final validation mAP50-95: 0.3914.
- Promoted model: `models/edge/best.pt`.
- Training evidence: `docs/training_run_steel_v1_cpu.md`.

## Production Controls Added

- FastAPI endpoints support optional API-key protection through `VISIONGUARD_API_KEY_ENABLED`.
- API responses include security headers for browser and proxy deployments.
- `/health` reports database, model artifact, and disk readiness.
- `scripts/production_check.py` gives a single local readiness gate for tests, lint, model evidence, docs, and deployment warnings.
- GitHub Actions CI runs lint and tests on every push or pull request.
- Dataset YAML no longer stores Ajith's old local machine path; training and evaluation scripts resolve paths at runtime.

## Remaining Factory-Grade Work

- Collect real target-line images from the actual camera position.
- Re-train or fine-tune with factory lighting, angle, material, and speed.
- Review false positives and false negatives class by class.
- Confirm minimum FPS on the intended edge device.
- Run an 8-hour stability test with database growth and report generation.
- Enable API key protection before remote access.
- Move secrets into environment variables or a secret manager.
- Add operator acceptance criteria with the production or quality team.

## Reviewer Summary

This repo demonstrates practical computer vision engineering: model training, inference, data logging, dashboarding, API integration, reports, validation scripts, CI, and deployment documentation. The honest position is: strong public-dataset prototype, ready for pilot adaptation, not yet certified for factory production without real-site validation.
