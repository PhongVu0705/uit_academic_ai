# app/api/v1/health.py
from fastapi import APIRouter

router = APIRouter(prefix="/health")

@router.get("")
def health():
    return {"status": "ok"}
