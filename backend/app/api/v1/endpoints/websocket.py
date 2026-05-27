"""WebSocket endpoints."""

from fastapi import APIRouter, WebSocketException, status, WebSocket, Query, Depends
import json
import logging

from app.websocket import manager
from app.services.gesture import GestureService
from app.database import SessionLocal
from app.models.db import Translation

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/ws", tags=["WebSocket"])

gesture_service = GestureService()


@router.websocket("/stream")
async def websocket_gesture_stream(
    websocket: WebSocket,
    session_id: str = Query(...),
    user_id: str = Query(None)
):
    """WebSocket endpoint for real-time gesture streaming."""
    await manager.connect(websocket, session_id, user_id)
    
    try:
        while True:
            # Receive message from client
            data = await websocket.receive_json()
            
            # Handle different message types
            if data.get("type") == "gesture":
                # Process gesture
                landmarks = data.get("landmarks")
                hand_side = data.get("hand_side")
                
                if landmarks:
                    # Predict gesture
                    gesture_name, confidence = gesture_service.predict_gesture(landmarks)
                    
                    # Prepare response
                    response = {
                        "type": "prediction",
                        "gesture": gesture_name,
                        "confidence": confidence,
                        "timestamp": data.get("timestamp")
                    }
                    
                    # Save to database if user_id provided
                    if user_id:
                        try:
                            db = SessionLocal()
                            translation = Translation(
                                user_id=user_id,
                                detected_gesture=gesture_name,
                                translated_text=gesture_name,
                                confidence_score=confidence,
                                landmarks=landmarks,
                                session_id=session_id
                            )
                            db.add(translation)
                            db.commit()
                            db.close()
                        except Exception as e:
                            logger.error(f"Error saving translation: {e}")
                    
                    # Broadcast to all clients in session
                    await manager.broadcast(session_id, response)
            
            elif data.get("type") == "ping":
                # Respond to ping
                await manager.send_personal(
                    websocket,
                    {"type": "pong", "timestamp": data.get("timestamp")}
                )
    
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
    
    finally:
        manager.disconnect(session_id, websocket)


@router.websocket("/chat")
async def websocket_chat(
    websocket: WebSocket,
    session_id: str = Query(...),
    user_id: str = Query(None)
):
    """WebSocket endpoint for real-time conversation mode."""
    await manager.connect(websocket, session_id, user_id)
    
    try:
        while True:
            data = await websocket.receive_json()
            
            # Handle different message types
            if data.get("type") == "gesture_batch":
                # Process batch of gestures
                predictions = []
                
                for gesture_data in data.get("gestures", []):
                    landmarks = gesture_data.get("landmarks")
                    if landmarks:
                        gesture_name, confidence = gesture_service.predict_gesture(landmarks)
                        predictions.append({
                            "gesture": gesture_name,
                            "confidence": confidence
                        })
                
                # Convert predictions to text
                text = gesture_service.combine_predictions_into_text(
                    [(p["gesture"], p["confidence"]) for p in predictions]
                )
                
                response = {
                    "type": "translation",
                    "text": text,
                    "predictions": predictions
                }
                
                await manager.broadcast(session_id, response)
    
    except Exception as e:
        logger.error(f"WebSocket chat error: {e}")
    
    finally:
        manager.disconnect(session_id, websocket)


@router.get("/status")
async def get_websocket_status():
    """Get WebSocket server status."""
    active_sessions = manager.get_active_sessions()
    
    return {
        "active_sessions": len(active_sessions),
        "total_connections": sum(
            manager.get_session_connection_count(session)
            for session in active_sessions
        ),
        "sessions": [
            {
                "id": session,
                "connections": manager.get_session_connection_count(session)
            }
            for session in active_sessions
        ]
    }
