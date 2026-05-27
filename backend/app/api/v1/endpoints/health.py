"""Health check endpoints."""

from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "SignaVision AI Backend"}


@router.get("/")
async def root():
    """Root endpoint."""
    return {
        "name": "SignaVision AI",
        "version": "1.0.0",
        "docs": "/docs",
        "api_v1": "/api/v1"
    }
