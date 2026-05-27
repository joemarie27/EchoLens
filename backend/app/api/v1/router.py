"""API v1 router."""

from fastapi import APIRouter

from app.api.v1.endpoints import health, auth, gestures

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(health.router)
api_router.include_router(auth.router)
api_router.include_router(gestures.router)

__all__ = ["api_router"]
