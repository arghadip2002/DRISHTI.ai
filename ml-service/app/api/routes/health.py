
from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def root():

    return {
        "message": "Welcome to NeuroGuard AI",
        "status": "running"
    }


@router.get("/health")
async def health_check():

    return {
        "status": "healthy",
        "service": "NeuroGuard ML API"
    }
