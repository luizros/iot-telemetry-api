from fastapi import APIRouter

router = APIRouter(tags=["Monitoramento"])

@router.get("/health")
def health_check():
    return {"status": "ok"}