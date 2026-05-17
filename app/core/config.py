import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME = "iot-telemetry-api"
    DEBUG = os.getenv("DEBUG", "True") == "True"

settings = Settings()