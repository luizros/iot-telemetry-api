from fastapi import APIRouter

from app.schemas.temperature import TemperatureCreate, TemperatureResponse
'''Lembrar de usar snake_case ao criar os endpoints'''

router = APIRouter(
    prefix="/telemetry",
    tags=["Telemetry"]
)

@router.get("/temperature")
def get_temperature():
    """Get temperature from a device"""
    return {"temp": 10}


@router.post(
    "/temperature",
    response_model=TemperatureResponse,
    summary="Create temperature telemetry data",
    description="Receive temperature data from a device")
def create_temperature(data: TemperatureCreate):
    """Receive tempererature data from an device
    """
    return {
        "message" : "received",
        "temperature" : data.temperature
    }

