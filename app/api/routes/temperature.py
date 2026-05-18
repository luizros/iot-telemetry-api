from fastapi import APIRouter

router = APIRouter()

@router.get("/temperature")
def getTemp():
    return {"temp": 10}