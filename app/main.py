from fastapi import FastAPI
from api.routes import health, temperature

app = FastAPI(
    title="iot-telemetry-api",
    version="1.0.0"
)
app.include_router(health.router)
app.include_router(temperature.router)