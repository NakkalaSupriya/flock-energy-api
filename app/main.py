from fastapi import FastAPI, HTTPException
from app.client import UrjaPortalClient
from app.models import MeterResponse
from app.config import BASE_URL

app = FastAPI(
    title="Flock Energy - Urja Meter Ops API",
    version="1.0.0",
    description="Clean REST API wrapper around the legacy Urja portal"
)

portal_client = UrjaPortalClient(BASE_URL)


@app.get("/")
def home():
    return {
        "message": "Welcome to Flock Energy API",
        "status": "Running"
    }


@app.get("/api/v1/meters/{meter_id}", response_model=MeterResponse)
def read_meter(meter_id: str):
    try:
        return portal_client.get_meter_details(meter_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
