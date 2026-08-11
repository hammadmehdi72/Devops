# DevOps Session 4 - System Monitor API

FastAPI backend with Swagger documentation and Sentry error tracking.

## Features
- Swagger UI at `/docs`
- Real-time CPU, RAM, Disk metrics
- Sentry error monitoring
- Request logging

## Tech Stack
- Python 3.11
- FastAPI
- Sentry SDK
- psutil

## Run Locally
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

## Endpoints
| Endpoint | Method | Description |
|---|---|---|
| / | GET | Health check |
| /metrics | GET | System metrics |
| /logs | GET | API logs |
| /items/ | POST | Create item |
| /trigger-error | GET | Test Sentry |
## Screenshots

### Swagger UI
![Swagger](ss/swagger.png)

### Sentry Error Tracking
![Sentry](ss/sentry.png)

### Terminal
![Terminal](ss/terminal.png)