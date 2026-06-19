# VisionGuard QI Security Hardening

## API Key Protection

Local demos can run without authentication. For deployment, enable API-key protection before exposing the API outside the machine:

```powershell
$env:VISIONGUARD_API_KEY_ENABLED="true"
$env:VISIONGUARD_API_KEY="replace-with-a-long-random-key"
.\.venv\Scripts\python.exe -m uvicorn app.api.main:app --host 0.0.0.0 --port 8000
```

Protected endpoints expect this header:

```text
X-VisionGuard-API-Key: replace-with-a-long-random-key
```

`/health` stays public because uptime monitors normally need an unauthenticated probe.

## Secrets

- Do not commit `.env`.
- Keep email passwords, SMTP credentials, and remote API keys in environment variables.
- Rotate credentials before sharing demos publicly.
- Disable remote dashboard/API access when showing local screenshots.

## Deployment Safety

- Put the API behind a reverse proxy for TLS.
- Restrict dashboard and API access to the plant network or VPN.
- Keep model artifacts and production images private unless the client allows sharing.
- Review exported PDF reports before sending them outside the organization.

## Data Privacy

The repository tracks code, docs, screenshots, and the promoted model artifact. It intentionally ignores large datasets, runtime databases, local reports, and captured alert frames.
