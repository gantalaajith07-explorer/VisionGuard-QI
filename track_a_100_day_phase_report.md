# Track A 100-Day Phase-Wise Project Report

Project: VisionGuard QI - Production Line Quality Inspector  
Track: A only  
Core stack: YOLOv8, OpenCV, Streamlit, MQTT, Raspberry Pi 4, FastAPI, SQLite, Docker  
Source studied: `90_day_sprint_objectives.pdf`

## Executive Summary

Track A is a 90-day build-to-business sprint for an industrial computer vision product that detects production-line defects in real time. The product begins as a YOLOv8 proof of concept, grows into a Streamlit dashboard with alerts and reports, moves onto Raspberry Pi edge deployment with MQTT messaging, and then becomes a paid industrial pilot and contract business.

For a 100-day version, Days 91-100 should not add random new features. They should convert the 90-day sprint into a more mature product: production hardening, client handover, documentation, pricing cleanup, model governance, support process, and version 2 planning.

The expected final outcome by Day 100 is:

- A working industrial vision inspection system.
- 5-class defect detection model with target mAP around 85-88% or better.
- Raspberry Pi edge pipeline and optional server mode.
- Streamlit dashboard with live view, metrics, alerts, reports, and history.
- MQTT event flow from edge device to dashboard/control room.
- SQLite/FastAPI layer for data storage and external integration.
- Dockerized deployment package.
- Case studies, pricing tiers, pilot agreement, maintenance agreement, and support process.
- 3-5 industrial clients or pilots targeted, with recurring maintenance revenue as the long-term business base.

## Product Scope

VisionGuard QI is designed for factories that need automated visual quality inspection on conveyor or packaging lines.

Primary target industries:

- Pharma packaging
- Food processing
- Auto parts
- Electronics assembly

Initial defect classes:

- Scratch
- Crack
- Foreign object
- Misalignment

Added Phase 2 class:

- Surface contamination

## System Architecture

High-level flow:

```text
Industrial camera / USB camera
        |
        v
Raspberry Pi 4 edge device
        |
        v
YOLOv8 inference + OpenCV frame processing
        |
        +--> Local annotated video stream
        |
        +--> MQTT defect event publish
                  |
                  v
          Dashboard / control-room laptop
                  |
                  +--> Streamlit live UI
                  +--> SQLite detection log
                  +--> PDF shift reports
                  +--> Email / sound alerts
                  +--> FastAPI integration endpoints
```

Recommended runtime modes:

- Edge mode: YOLOv8n or ONNX-optimized model on Raspberry Pi 4.
- Server mode: YOLOv8m or YOLOv8l on laptop/GPU/server for higher accuracy.
- Demo mode: video file or webcam input for client demos.

## Phase 0: Pre-Start

Days: 0  
Theme: Goal lock, environment readiness, accountability

Objectives:

- Define the Rs 15L commercial goal clearly.
- Remove major distractions.
- Confirm YOLOv8 setup works.
- Confirm starting environment for code, dataset, and demos.

Technical checklist:

- Python environment available.
- Ultralytics YOLOv8 install verified.
- OpenCV import verified.
- GitHub repository planned.
- Sample conveyor footage available.

Deliverables:

- Personal goal note.
- Clean working environment.
- Confirmed YOLOv8 baseline setup.

## Phase 1: Core Build

Days: 1-25  
Theme: Build a working end-to-end demo

Phase objective:

Create the first complete system: custom YOLOv8 model, OpenCV inference pipeline, Streamlit dashboard, alerts, PDF reports, MQTT event flow, and Raspberry Pi edge demo.

Technical work:

- Download conveyor belt videos and run YOLOv8 pretrained inference.
- Build first dataset in Roboflow.
- Label 100, 200, 300, and 400 images across defect classes.
- Train YOLOv8 custom models using progressively larger datasets.
- Build Python inference script for images.
- Build live webcam detection with OpenCV.
- Expand pipeline to support webcam, video file, and image folder input.
- Build Streamlit dashboard v1.
- Add metrics: total detections, defects/min, top class, average confidence.
- Add threshold-based alerting.
- Add CSV alert logs.
- Add shift report PDF export.
- Add multi-camera or multi-source display.
- Add MQTT publisher/subscriber.
- Begin Raspberry Pi 4 deployment.
- Run end-to-end RPi pipeline: camera -> YOLOv8 -> MQTT -> dashboard alert.

Business work:

- Create one-page pitch.
- Prepare demo video.
- Visit first factories in Patancheru or IDA Bollaram.
- Capture objections and improve the product based on real factory feedback.

Key technical concepts to study:

- Object detection vs classification.
- Bounding boxes and class labels.
- mAP, precision, recall, confidence threshold.
- Dataset balance and augmentation.
- OpenCV `VideoCapture`.
- Streamlit state and live UI refresh.
- MQTT publish/subscribe pattern.
- Edge inference limits on Raspberry Pi.

Phase 1 success criteria:

- Custom YOLOv8 model trained.
- Target mAP: 70%+ by Day 25.
- Streamlit dashboard working.
- Alerts and report export working.
- Raspberry Pi proof of concept working.
- Demo video recorded.
- GitHub repo has code and README.

Risks:

- Dataset quality may be weak.
- YouTube/Google images may not match real factory defects.
- Raspberry Pi FPS may be too low without ONNX or frame skipping.
- Dashboard may work in demo but fail during long runs.

## Phase 2: Accuracy And Stability

Days: 26-50  
Theme: Move from demo to commercially credible system

Phase objective:

Improve accuracy to commercial levels, reduce false alarms, add enterprise features, and prepare for paid pilots.

Technical work:

- Increase dataset to 500, 600, and 700 images.
- Add hard examples: partial defects, overlapping defects, low-light, edge cases.
- Add 5th class: surface contamination.
- Run YOLOv8m training for better accuracy.
- Calibrate confidence thresholds per class.
- Add low-light/night-mode testing.
- Optimize Raspberry Pi inference using ONNX export and frame skipping.
- Add SQLite detection logging.
- Add FastAPI endpoints:
  - `GET /status`
  - `GET /detections`
  - `POST /config`
- Add trend analytics dashboard.
- Add email alerts for critical spikes.
- Containerize system using Docker and docker-compose.
- Write architecture docs, install docs, API docs, and FAQ.
- Run 4-hour and 8-hour stress tests.

Business work:

- Conduct second and third factory visits.
- Prepare pilot proposal.
- Prepare simple pilot agreement.
- Brand product as VisionGuard QI or DefectSense Pro.
- Push for first paid pilot at Rs 50,000-75,000.

Key technical concepts to study:

- Confusion matrix interpretation.
- False positives vs false negatives in industrial environments.
- Per-class confidence thresholds.
- Data drift and hard-example mining.
- SQLite schema design.
- FastAPI route design.
- Docker service orchestration.
- Long-running process monitoring.
- Memory leaks in OpenCV loops.

Phase 2 success criteria:

- Target mAP: 85%+ by Day 49-50.
- 8-hour stability test passed.
- Dockerized deployment works.
- SQLite and API layer working.
- Professional docs complete.
- At least 1 active paid pilot discussion.

Risks:

- mAP may not reflect real factory performance if test data is too clean.
- Email/SMS alerts can become noisy if thresholds are poor.
- Dockerizing camera access and hardware dependencies may require extra work.
- Pilot promise should be framed carefully: "visible defect detection under agreed conditions", not magical 100% inspection.

## Phase 3: Industrial Deployment

Days: 51-75  
Theme: Run paid pilots and convert them into contracts

Phase objective:

Deploy the system at real client sites, collect baseline data, prove ROI, and close 3 industrial contracts.

Technical work:

- Install Raspberry Pi and camera at pilot site.
- Establish baseline manual defect rate.
- Run 4-hour sessions and send same-day pilot reports.
- Fine-tune model using defects missed during pilots.
- Train dual model setup:
  - YOLOv8n/ONNX for edge mode.
  - YOLOv8l for server/high-accuracy mode.
- Add mobile-friendly dashboard access.
- Add remote access using ngrok or Cloudflare Tunnel.
- Build 3 case studies from pilot deployments.
- Train final production model using 900+ images and pilot hard examples.
- Target mAP: 88%+.
- Harden all deployed systems.

Business work:

- Convert pilot 1 to full contract.
- Start pilot 2 and pilot 3.
- Publish industrial case studies.
- Define pricing tiers:
  - Starter: Rs 1.5L
  - Professional: Rs 3L
  - Enterprise: Rs 6L
- Offer maintenance contracts at Rs 15,000-25,000/month/client.
- Start Upwork profile for industrial vision niche.

Key technical concepts to study:

- Edge vs server deployment tradeoffs.
- Pilot baseline measurement.
- ROI calculation for defect detection.
- Remote dashboard access and network security.
- Model retraining from production examples.
- Versioned model releases.
- Client-specific configuration.

Phase 3 success criteria:

- 3 pilots or contracts targeted.
- Target mAP: 88%+.
- Production deployments stable.
- Case studies published.
- Pricing tiers finalized.
- Maintenance offer prepared.

Risks:

- Factory lighting/camera angle may reduce accuracy.
- Client lines may have different defect types than your training data.
- Network access at factories may be restricted.
- Hardware mounting and camera positioning can become more important than model code.

## Phase 4: Scale And Close

Days: 76-90  
Theme: Convert pipeline into revenue and recurring business

Phase objective:

Scale from 3 clients to 5 clients, collect payments, secure maintenance revenue, and turn the project into a real product business.

Technical work:

- Support all active deployments.
- Ensure dashboards and remote monitoring remain stable.
- Finalize installation, configuration, user manual, and API docs.
- Collect logs from active systems.
- Prepare future pipeline for month 4.
- Freeze stable production release.

Business work:

- Close 4th and 5th industrial clients.
- Convert all active clients to maintenance contracts.
- Close Upwork industrial vision contract if possible.
- Audit revenue and identify gap to Rs 15L target.
- Collect outstanding payments.
- Ask each client for referrals.
- Publish comprehensive build story and final LinkedIn update.

Key technical concepts to study:

- Production support workflow.
- Client handover documentation.
- SLA-style maintenance expectations.
- Release management.
- Revenue tracking and collections.
- Productized consulting vs custom project delivery.

Phase 4 success criteria:

- 4-5 industrial clients targeted.
- Maintenance revenue: Rs 75,000-1,25,000/month if 5 clients convert.
- All docs finalized.
- Final revenue and project metrics documented.
- Version 2 product direction written.

Risks:

- Closing cycles may be longer than 90 days.
- Maintenance contracts require support discipline.
- Too many custom client requests can damage product focus.
- Revenue target depends heavily on sales execution, not only technical quality.

## Phase 5: Production Maturity Extension

Days: 91-100  
Theme: Convert sprint output into a maintainable business-grade product

Reason for adding this phase:

The PDF source ends at Day 90. For a 100-day project, the most valuable extra 10 days should be used for stabilization, handover, governance, and version 2 planning. This avoids the common mistake of adding features before the product is operationally mature.

Day 91: Production release freeze

- Tag release `v1.0.0`.
- Freeze model, dashboard, API, and deployment config used for clients.
- Create changelog from Day 1 to Day 90.
- Save model artifacts with clear names: `visionguard_yolov8n_edge_v1`, `visionguard_yolov8m_server_v1`.

Day 92: Model governance

- Create model card with dataset size, classes, mAP, precision, recall, limitations.
- Document known failure cases.
- Create retraining policy: when new class appears, when accuracy drops, when lighting changes.
- Store sample false positives and false negatives for future improvement.

Day 93: Client handover pack

- Create client folder template:
  - Installation guide
  - User manual
  - Support contact process
  - Dashboard guide
  - Report interpretation guide
  - Maintenance terms
- Prepare one handover pack per client.

Day 94: Monitoring and support workflow

- Define support severity levels:
  - P0: system down during production
  - P1: detection not running correctly
  - P2: dashboard/report issue
  - P3: feature request
- Create weekly health checklist: FPS, CPU, memory, disk, detection volume, MQTT status.
- Set maintenance calendar for each client.

Day 95: Security and deployment review

- Review remote access setup.
- Replace temporary ngrok links with a more controlled tunnel or VPN approach where possible.
- Protect dashboard with basic authentication.
- Ensure API endpoints are not public without auth.
- Back up SQLite database and configs.

Day 96: Sales asset cleanup

- Update pitch deck, one-page PDF, demo video, website/portfolio, pricing page.
- Remove weak claims.
- Use measured performance numbers only.
- Add anonymized case study results.

Day 97: Version 2 roadmap

- Define V2 features:
  - Better camera support: IP cameras, RTSP streams.
  - Role-based dashboard access.
  - PostgreSQL instead of SQLite for multi-site clients.
  - Cloud sync for central reporting.
  - Active learning workflow for new defects.
  - PLC integration if needed.
- Rank V2 by revenue impact, not excitement.

Day 98: Financial and operations review

- Calculate revenue collected, revenue committed, outstanding invoices, recurring revenue.
- Calculate hardware cost, travel cost, cloud cost, and time cost.
- Decide which package is most profitable.
- Decide which client type to target next.

Day 99: Final technical audit

- Run complete system test:
  - Camera input
  - Inference
  - MQTT event
  - Dashboard display
  - SQLite log
  - PDF report export
  - Email alert
  - API query
  - Docker startup
- Fix only critical issues.

Day 100: Final report and next sprint plan

- Write final 100-day report.
- Record final demo walkthrough.
- Create next 30-day sprint plan.
- Decide whether next focus is:
  - More clients
  - Better product
  - Specific industry vertical
  - Fundraising/incubation
  - International freelancing

Phase 5 success criteria:

- V1 release tagged.
- Client handover pack complete.
- Support workflow defined.
- Security reviewed.
- Financial review complete.
- V2 roadmap ready.

## Suggested Repository Structure

```text
production-line-quality-inspector/
  README.md
  requirements.txt
  docker-compose.yml
  Dockerfile
  .env.example
  app/
    dashboard/
      streamlit_app.py
      components.py
    detection/
      infer.py
      live_detect.py
      model_loader.py
      thresholds.py
    edge/
      rpi_runner.py
      mqtt_publisher.py
      camera_config.py
    api/
      main.py
      routes.py
      schemas.py
    storage/
      db.py
      models.py
      reports.py
    alerts/
      email_alert.py
      sound_alert.py
    utils/
      config.py
      logging.py
  models/
    edge/
    server/
  data/
    samples/
    test_images/
  reports/
    shift_reports/
    benchmark_reports/
  docs/
    architecture.md
    installation.md
    api_reference.md
    user_manual.md
    troubleshooting.md
  case-studies/
  proposals/
  scripts/
    export_onnx.py
    benchmark_fps.py
    run_stress_test.py
```

## Minimum Viable Technical Build

If you need to reduce scope, do not remove the core industrial flow. The minimum viable system should include:

- YOLOv8 custom model with 4-5 defect classes.
- OpenCV video inference.
- Streamlit dashboard.
- Detection counts and confidence scores.
- Alert threshold.
- CSV or SQLite logging.
- PDF shift report.
- Raspberry Pi or laptop demo.
- One factory-ready demo video.

Optional but high-value additions:

- MQTT integration.
- FastAPI endpoints.
- Docker deployment.
- Remote mobile dashboard.
- Email alerts.

## Important Metrics To Track

Model metrics:

- mAP50
- Precision
- Recall
- False positive rate
- False negative rate
- Per-class accuracy

System metrics:

- FPS on laptop
- FPS on Raspberry Pi
- CPU usage
- Memory usage
- Runtime stability over 4-8 hours
- MQTT event latency
- Dashboard refresh delay

Business metrics:

- Factory visits completed
- Decision-maker contacts collected
- Pilot proposals sent
- Paid pilots signed
- Contracts signed
- Revenue collected
- Monthly recurring revenue
- Referrals received

## Main Technical Study Path

Study in this order:

1. Python basics for scripts, files, JSON, and config.
2. OpenCV video capture and frame processing.
3. YOLOv8 training, validation, and inference.
4. Dataset labeling and augmentation in Roboflow.
5. Metrics: mAP, precision, recall, confusion matrix.
6. Streamlit dashboard development.
7. SQLite logging and query basics.
8. MQTT messaging with Mosquitto.
9. FastAPI for integration endpoints.
10. Docker and docker-compose.
11. Raspberry Pi deployment and ONNX optimization.
12. Industrial pilot reporting and ROI calculation.

## Final Recommendation

The most important point: Track A is not only a coding project. It is a combined technical + sales execution sprint. The technical system must be good enough to earn trust, but the revenue target depends on factory visits, proposal follow-up, pilots, and collections.

For Day 1 execution, start with the smallest visible proof:

- Run YOLOv8 on conveyor footage.
- Save detection screenshots.
- Create GitHub repo.
- Begin dataset labeling.

From there, each phase should produce a stronger artifact:

- Phase 1: demo system.
- Phase 2: stable commercial system.
- Phase 3: deployed client pilots.
- Phase 4: paid contracts and maintenance revenue.
- Phase 5: production maturity and next sprint readiness.
