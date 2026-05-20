from fastapi import APIRouter

from app.schemas.humidity import HumidityCreate, HumidityResponse

router = APIRouter(
    prefix="/telemetry",
    tags=["Telemetry"]
)


@router.get("/humidity")
def get_humity():
    """Get humity from a device"""
    return {"hum": 10}

@router.post(
    "/humidity",
    response_model=HumidityResponse,
    summary="Create humidity telemetry data",
    description="Receive humidity data from a device"
    )
def createHumity(data: HumidityCreate):
    """Receive humity data from an device
    """
    return {
        "message" : "received",
        "humidity" : data.humidity
    }

