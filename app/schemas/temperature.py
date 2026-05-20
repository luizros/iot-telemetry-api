from pydantic import BaseModel

class TemperatureCreate(BaseModel):
    temperature: float
    

#Response Model
class TemperatureResponse(BaseModel):
    message: str
    temperature: float