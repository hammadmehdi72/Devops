import psutil
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import sentry_sdk
from sentry_sdk.integrations.fastapi import FastApiIntegration
import logging
import datetime

# ─── Sentry Setup ───────────────────────────────────────────────────────────
sentry_sdk.init(
    dsn="https://ed0c542ba639e2b2a69ce431a8e686ad@o4511891463995392.ingest.us.sentry.io/4511891474743296",  # Replace with your Sentry DSN
    integrations=[FastApiIntegration()],
    traces_sample_rate=1.0,
)

# ─── App Setup ──────────────────────────────────────────────────────────────
app = FastAPI(
    title="DevOps Session 4 API",
    description="A system monitoring API with Swagger docs and Sentry error tracking.",
    version="1.0.0",
)

# ─── Logger ─────────────────────────────────────────────────────────────────
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
log_entries = []  # in-memory log store

# ─── Models ─────────────────────────────────────────────────────────────────
class Item(BaseModel):
    name: str
    price: float
    description: Optional[str] = None

# ─── Routes ─────────────────────────────────────────────────────────────────

@app.get("/", summary="Health Check", tags=["General"])
def root():
    """Returns API running status."""
    msg = f"Health check at {datetime.datetime.now()}"
    log_entries.append(msg)
    logger.info(msg)
    return {"status": "running", "message": "DevOps Session 4 API is live!"}


@app.get("/metrics", summary="System Metrics", tags=["Monitoring"])
def get_metrics():
    """
    Returns real-time system metrics:
    - CPU usage (%)
    - RAM usage (%)
    - Disk usage (%)
    """
    msg = f"Metrics fetched at {datetime.datetime.now()}"
    log_entries.append(msg)
    logger.info(msg)
    return {
        "cpu_percent": psutil.cpu_percent(interval=1),
        "ram": {
            "total_mb": round(psutil.virtual_memory().total / 1024 / 1024, 2),
            "used_mb": round(psutil.virtual_memory().used / 1024 / 1024, 2),
            "percent": psutil.virtual_memory().percent,
        },
        "disk": {
            "total_gb": round(psutil.disk_usage("/").total / 1024 / 1024 / 1024, 2),
            "used_gb": round(psutil.disk_usage("/").used / 1024 / 1024 / 1024, 2),
            "percent": psutil.disk_usage("/").percent,
        },
    }


@app.get("/logs", summary="View Recent Logs", tags=["Monitoring"])
def get_logs(limit: int = 10):
    """
    Returns the last N log entries recorded by the API.
    - **limit**: number of log entries to return (default: 10)
    """
    return {"logs": log_entries[-limit:]}


@app.post("/items/", summary="Create an Item", tags=["Items"])
def create_item(item: Item):
    """
    Creates a new item with:
    - **name**: item name (required)
    - **price**: item price in USD (required)
    - **description**: optional description
    """
    msg = f"Item created: {item.name} at {datetime.datetime.now()}"
    log_entries.append(msg)
    logger.info(msg)
    return {"message": "Item created successfully", "item": item}


@app.get("/items/{item_id}", summary="Get Item by ID", tags=["Items"])
def get_item(item_id: int):
    """
    Fetches an item by its ID.
    - Returns 404 if item not found.
    """
    if item_id != 1:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item_id": item_id, "name": "Sample Item", "price": 9.99}


@app.get("/trigger-error", summary="Trigger Sample Error", tags=["Debug"])
def trigger_error():
    """
    Intentionally raises a ZeroDivisionError to verify Sentry is working.
    Visit this endpoint once, then check your Sentry dashboard.
    """
    1 / 0
