from pydantic import BaseModel

class HumidityCreate(BaseModel):
    humidity: float
    
# Response Model
class HumidityResponse(BaseModel):
    message: str
    humidity: float