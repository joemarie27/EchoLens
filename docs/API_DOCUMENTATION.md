"""Backend API Documentation."""

# SignaVision AI Backend API

Complete REST API documentation for SignaVision AI backend service.

## Overview

The backend provides RESTful endpoints and WebSocket connections for:
- User authentication and management
- Gesture detection and translation
- Translation history and search
- Text-to-speech conversion
- Real-time gesture streaming

## Base URL

```
http://localhost:8000/api/v1
```

## Authentication

All protected endpoints require JWT Bearer token in the Authorization header:

```
Authorization: Bearer <access_token>
```

## Response Format

### Success Response

```json
{
  "data": {},
  "message": "Success",
  "status": 200
}
```

### Error Response

```json
{
  "detail": "Error message",
  "error_type": "error_code",
  "status": 400
}
```

## API Endpoints

### Authentication Endpoints

#### Register User
```
POST /auth/register
```

**Request Body:**
```json
{
  "email": "user@example.com",
  "username": "username",
  "full_name": "Full Name",
  "password": "password123",
  "confirm_password": "password123"
}
```

**Response:** `200 OK`
```json
{
  "id": "user-id",
  "email": "user@example.com",
  "username": "username",
  "full_name": "Full Name",
  "is_active": true,
  "dark_mode": true,
  "language": "en"
}
```

#### Login
```
POST /auth/login
```

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJ...",
  "refresh_token": "eyJ...",
  "token_type": "bearer",
  "expires_in": 1800
}
```

#### Refresh Token
```
POST /auth/refresh
```

**Request Body:**
```json
{
  "token": "refresh_token_value"
}
```

**Response:** `200 OK` - Returns new tokens

#### Get Current User
```
GET /auth/me
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:** `200 OK` - User object

#### Update Preferences
```
PUT /auth/preferences
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
  "dark_mode": true,
  "language": "en",
  "tts_enabled": true,
  "tts_speed": 1.0,
  "ai_sensitivity": 0.7
}
```

**Response:** `200 OK` - Updated user object

#### Change Password
```
POST /auth/change-password
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
  "old_password": "old_password123",
  "new_password": "new_password123",
  "confirm_password": "new_password123"
}
```

**Response:** `200 OK`
```json
{
  "message": "Password changed successfully"
}
```

### Gesture Recognition Endpoints

#### Detect Gesture
```
POST /gestures/detect
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
  "landmarks": [
    [0.5, 0.5, 0.0],
    [0.51, 0.49, 0.0],
    ...
  ],
  "hand_side": "RIGHT",
  "confidence": 0.85
}
```

**Response:** `200 OK`
```json
{
  "detected_gesture": "A",
  "translated_text": "A",
  "confidence_score": 0.92,
  "suggestions": ["B", "D"],
  "processing_time_ms": 45
}
```

#### Get Translation History
```
GET /gestures/history?skip=0&limit=20
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Query Parameters:**
- `skip` (integer, default: 0) - Number of items to skip
- `limit` (integer, default: 20, max: 100) - Number of items to return

**Response:** `200 OK`
```json
{
  "items": [
    {
      "id": "translation-id",
      "detected_gesture": "HELLO",
      "translated_text": "HELLO",
      "confidence_score": 0.95,
      "created_at": "2024-01-01T12:00:00Z"
    }
  ],
  "total": 150,
  "page": 0,
  "page_size": 20
}
```

#### Get Translation Detail
```
GET /gestures/history/{translation_id}
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:** `200 OK` - Translation object with landmarks

#### Delete Translation
```
DELETE /gestures/history/{translation_id}
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:** `200 OK`
```json
{
  "message": "Translation deleted successfully"
}
```

#### Generate Speech
```
POST /gestures/tts
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
  "text": "Hello world",
  "language": "en",
  "speed": 1.0
}
```

**Response:** `200 OK`
```json
{
  "audio_url": "https://storage.googleapis.com/audio/...",
  "duration_ms": 2500
}
```

#### Get Available Voices
```
GET /gestures/tts/voices?language=en
```

**Query Parameters:**
- `language` (string, default: "en") - Language code

**Response:** `200 OK`
```json
{
  "language": "en",
  "voices": ["Male", "Female", "Neutral"]
}
```

### Health Check

#### Health Status
```
GET /health
```

**Response:** `200 OK`
```json
{
  "status": "healthy",
  "service": "SignaVision AI Backend"
}
```

#### Root
```
GET /
```

**Response:** `200 OK`
```json
{
  "name": "SignaVision AI",
  "version": "1.0.0",
  "docs": "/docs",
  "api_v1": "/api/v1"
}
```

## WebSocket Endpoints

### Real-time Gesture Stream
```
WS /ws/stream?session_id=<session_id>&user_id=<user_id>
```

**Message Format - Send Gesture:**
```json
{
  "type": "gesture",
  "landmarks": [[x, y, z], ...],
  "hand_side": "RIGHT",
  "timestamp": 1234567890
}
```

**Message Format - Receive Prediction:**
```json
{
  "type": "prediction",
  "gesture": "A",
  "confidence": 0.92,
  "timestamp": 1234567890
}
```

### Chat Mode
```
WS /ws/chat?session_id=<session_id>&user_id=<user_id>
```

**Message Format - Send Batch:**
```json
{
  "type": "gesture_batch",
  "gestures": [
    {"landmarks": [[...]]},
    {"landmarks": [[...]]},
  ]
}
```

**Message Format - Receive Translation:**
```json
{
  "type": "translation",
  "text": "HELLO WORLD",
  "predictions": [
    {"gesture": "HELLO", "confidence": 0.95},
    {"gesture": "WORLD", "confidence": 0.92}
  ]
}
```

### WebSocket Status
```
GET /ws/status
```

**Response:** `200 OK`
```json
{
  "active_sessions": 5,
  "total_connections": 12,
  "sessions": [
    {"id": "session-1", "connections": 2},
    {"id": "session-2", "connections": 1}
  ]
}
```

## Error Codes

| Code | Message | Cause |
|------|---------|-------|
| 400 | Bad Request | Invalid request data |
| 401 | Unauthorized | Missing or invalid token |
| 403 | Forbidden | User not authorized |
| 404 | Not Found | Resource not found |
| 422 | Unprocessable Entity | Validation error |
| 500 | Internal Server Error | Server error |

## Rate Limiting

- Rate limiting: 100 requests per 60 seconds
- Returns `429 Too Many Requests` when exceeded

## CORS

Allowed origins (configurable):
- http://localhost:3000
- http://localhost:8081
- http://127.0.0.1:3000

## Examples

### cURL

**Login:**
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \\
  -H "Content-Type: application/json" \\
  -d '{"email":"user@example.com","password":"password123"}'
```

**Detect Gesture:**
```bash
curl -X POST http://localhost:8000/api/v1/gestures/detect \\
  -H "Authorization: Bearer <token>" \\
  -H "Content-Type: application/json" \\
  -d '{"landmarks":[[...],...]}' 
```

### Python

```python
import requests

# Login
response = requests.post(
    'http://localhost:8000/api/v1/auth/login',
    json={'email': 'user@example.com', 'password': 'password123'}
)
token = response.json()['access_token']

# Detect gesture
headers = {'Authorization': f'Bearer {token}'}
response = requests.post(
    'http://localhost:8000/api/v1/gestures/detect',
    headers=headers,
    json={'landmarks': [...]}
)
print(response.json())
```

### JavaScript

```javascript
// Login
const loginResponse = await fetch('http://localhost:8000/api/v1/auth/login', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    email: 'user@example.com',
    password: 'password123'
  })
});
const token = (await loginResponse.json()).access_token;

// Detect gesture
const response = await fetch('http://localhost:8000/api/v1/gestures/detect', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer \${token}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({landmarks: [...]})
});
const result = await response.json();
console.log(result);
```

## Versioning

Current API version: `v1`

Future endpoints will use `/api/v2`, etc., maintaining backward compatibility.

## Last Updated

2024-01-15
