"""Gesture/Translation endpoints."""

from typing import List
import time

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.schemas.translation import (
    GestureDetectionRequest,
    TranslationResponse,
    TranslationHistoryResponse,
    TranslationHistoryItem,
    TextToSpeechRequest,
    TextToSpeechResponse
)
from app.models.db import Translation
from app.services.gesture import GestureService
from app.services.tts import TTSService
from app.api.v1.endpoints.auth import get_current_user

router = APIRouter(prefix="/gestures", tags=["Gesture Recognition"])

# Initialize services
gesture_service = GestureService()
tts_service = TTSService()


@router.post("/detect", response_model=TranslationResponse)
async def detect_gesture(
    request: GestureDetectionRequest,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Detect and translate hand gesture."""
    start_time = time.time()
    
    try:
        # Predict gesture
        gesture_name, confidence = gesture_service.predict_gesture(request.landmarks)
        
        # Get suggestions if confidence is low
        suggestions = gesture_service.get_suggestions(gesture_name, confidence)
        
        # Calculate processing time
        processing_time_ms = int((time.time() - start_time) * 1000)
        
        # Save to history
        translation = Translation(
            user_id=current_user.id,
            detected_gesture=gesture_name,
            translated_text=gesture_name,
            confidence_score=confidence,
            landmarks=request.landmarks,
            duration_ms=processing_time_ms
        )
        
        db.add(translation)
        db.commit()
        
        return TranslationResponse(
            detected_gesture=gesture_name,
            translated_text=gesture_name,
            confidence_score=confidence,
            suggestions=suggestions,
            processing_time_ms=processing_time_ms
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error detecting gesture: {str(e)}"
        )


@router.get("/history", response_model=TranslationHistoryResponse)
async def get_translation_history(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get translation history for current user."""
    # Query translations
    translations = db.query(Translation).filter(
        Translation.user_id == current_user.id
    ).order_by(Translation.created_at.desc()).offset(skip).limit(limit).all()
    
    # Get total count
    total = db.query(Translation).filter(
        Translation.user_id == current_user.id
    ).count()
    
    # Build response
    items = [
        TranslationHistoryItem(
            id=str(t.id),
            detected_gesture=t.detected_gesture,
            translated_text=t.translated_text,
            confidence_score=t.confidence_score,
            created_at=t.created_at
        )
        for t in translations
    ]
    
    return TranslationHistoryResponse(
        items=items,
        total=total,
        page=skip // limit,
        page_size=limit
    )


@router.get("/history/{translation_id}")
async def get_translation_detail(
    translation_id: str,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get details of a specific translation."""
    translation = db.query(Translation).filter(
        Translation.id == translation_id,
        Translation.user_id == current_user.id
    ).first()
    
    if not translation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Translation not found"
        )
    
    return translation


@router.delete("/history/{translation_id}")
async def delete_translation(
    translation_id: str,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a translation from history."""
    translation = db.query(Translation).filter(
        Translation.id == translation_id,
        Translation.user_id == current_user.id
    ).first()
    
    if not translation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Translation not found"
        )
    
    db.delete(translation)
    db.commit()
    
    return {"message": "Translation deleted successfully"}


@router.post("/tts", response_model=TextToSpeechResponse)
async def generate_speech(
    request: TextToSpeechRequest,
    current_user = Depends(get_current_user)
):
    """Generate speech from text."""
    try:
        audio_url = await tts_service.generate_speech(
            text=request.text,
            language=request.language,
            speed=request.speed
        )
        
        if not audio_url:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to generate speech"
            )
        
        return TextToSpeechResponse(
            audio_url=audio_url,
            duration_ms=0  # Would be calculated from actual audio
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error generating speech: {str(e)}"
        )


@router.get("/tts/voices")
async def get_available_voices(language: str = "en"):
    """Get available TTS voices for a language."""
    return {
        "language": language,
        "voices": tts_service.get_available_voices(language)
    }
