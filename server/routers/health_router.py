
from fastapi import APIRouter, HTTPException, status
from typing import Dict, Any

from models.health import HealthResponse
from services.health_service import HealthService

router = APIRouter()

health_service = HealthService()


@router.get(
    "/health",
    response_model=HealthResponse,
    summary="Health Check",
    description="Check the health status of the API server",
    tags=["Health"]
)
async def health_check() -> HealthResponse:

    try:
        health_data = health_service.check_health()
        return health_data
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Health check failed: {str(e)}"
        )


@router.get(
    "/health/simple",
    response_model=Dict[str, Any],
    summary="Simple Health Check",
    description="Simple health check that returns basic status information",
    tags=["Health"]
)
async def simple_health_check() -> Dict[str, Any]:

    return {
        "status": "ok",
        "message": "Server is running",
        "service": "wordly-api"
    }
