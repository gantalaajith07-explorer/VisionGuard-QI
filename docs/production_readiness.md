# Production Readiness Checklist

Use this before deploying at a factory.

## Model

- mAP measured on a held-out real factory test set.
- Per-class precision and recall documented.
- Known failure cases documented.
- Confidence thresholds calibrated per class.
- False positives and false negatives reviewed with client.

## Camera And Line

- Camera mount is stable.
- Lighting is consistent.
- Region of interest is fixed.
- Motion blur is acceptable.
- Lens is protected from dust and vibration.

## Runtime

- 8-hour stability test passed.
- FPS measured on target hardware.
- CPU, memory, disk, and temperature monitored.
- Auto-restart strategy defined.
- Logs rotate or are cleaned periodically.

## Network

- MQTT broker reachable.
- Dashboard access path agreed.
- Remote access is authenticated.
- API is not publicly exposed without authentication.

## Client Handover

- User manual delivered.
- Support contact process shared.
- Maintenance agreement signed.
- Success criteria agreed in writing.

